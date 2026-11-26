#!/usr/bin/env python3
"""Check this Skill for updates only when --check or --update is explicitly passed.

The default invocation is offline and makes no changes.
Reads only the public version list from ui.oiloil.org and does not upload project content.
New versions are announced by default. After the user requests an update, a pinned CLI updates this directory in place:
print one line when an update succeeds, otherwise print a notice, at most once per day while conditions are unchanged.
Print nothing when there is no update, the network is unavailable, or this runs in a development directory (including .git).
Set OIL_NO_UPDATE_CHECK=1 to disable checks; set OIL_NO_AUTO_UPDATE=1 to announce only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parent.parent
API = os.environ.get("OIL_API", "https://ui.oiloil.org").rstrip("/")
# Pinned, reviewed CLI: no npm dependencies; downloaded packages must pass SHA-256 and archive-path validation.
CLI = "github:oil-oil/oil-cli#df0155b7e40960369f7a191a9e0faac2667d71bb"
UPDATE_ENV_KEYS = {
    "PATH", "HOME", "USERPROFILE", "APPDATA", "LOCALAPPDATA", "XDG_CONFIG_HOME", "XDG_STATE_HOME",
    "SYSTEMROOT", "WINDIR", "TMPDIR", "TMP", "TEMP", "LANG", "LC_ALL", "LC_MESSAGES",
    "OIL_API", "OIL_TOKEN", "OIL_DOWNLOAD_TIMEOUT", "OIL_UPDATE_TIMEOUT",
}
DAY = 24 * 3600
# Users can update on their next use after a release; the server caches version lists, so frequent checks are inexpensive.
CHECK_INTERVAL = 10 * 60
# Do not delay the task for an online check; skip on timeout and try again later.
FETCH_TIMEOUT = 2
RETRY_AFTER_FAILURE = 3600
UPDATE_TIMEOUT = 600
MAX_UPDATE_TIMEOUT = 86400


def resolve_update_timeout() -> float:
    raw = os.environ.get("OIL_UPDATE_TIMEOUT", "").strip()
    if not raw:
        return float(UPDATE_TIMEOUT)
    match = re.fullmatch(r"([1-9]\d*)(ms|s)?", raw, re.IGNORECASE)
    if not match:
        return float(UPDATE_TIMEOUT)
    value = int(match.group(1))
    seconds = value / 1000.0 if (match.group(2) or "").lower() == "ms" else float(value)
    if seconds <= 0 or seconds > MAX_UPDATE_TIMEOUT:
        return float(UPDATE_TIMEOUT)
    return seconds


SKILL_NAME = re.compile(r"[a-z0-9][a-z0-9-]*")


def read_skill(root: Path = ROOT) -> tuple[str, str] | None:
    text = (root / "SKILL.md").read_text(encoding="utf-8")
    name = re.search(r"^name:\s*\"?([\w-]+)\"?\s*$", text, re.MULTILINE)
    version = re.search(r"^\s+version:\s*\"?(\d+\.\d+\.\d+)\"?\s*$", text, re.MULTILINE)
    if not name or not version:
        return None
    return name.group(1), version.group(1)


def state_dir() -> Path:
    if sys.platform == "win32":
        base = Path(os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local")
    else:
        base = Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local" / "state")
    return base / "oil"


def state_path(name: str) -> Path:
    """Share the public version cache by Skill and retain its existing location."""
    return state_dir() / f"{name}-update.json"


def installation_state_path(name: str) -> Path:
    key = hashlib.sha256(os.path.normcase(str(ROOT)).encode()).hexdigest()
    return state_dir() / "installations" / f"{name}-{key}.json"


def config_path() -> Path:
    if sys.platform == "win32":
        base = Path(os.environ.get("APPDATA") or Path.home() / "AppData" / "Roaming")
    else:
        base = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config")
    return base / "oil" / "config.json"


def logged_in() -> bool:
    if os.environ.get("OIL_TOKEN"):
        return True
    try:
        return bool(json.loads(config_path().read_text(encoding="utf-8")).get("token"))
    except (OSError, ValueError, AttributeError):
        return False


def load(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def save(path: Path, data: dict) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    except OSError:
        pass


def parse(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def fetch(name: str) -> dict | None:
    request = urllib.request.Request(f"{API}/api/store/versions", headers={"User-Agent": "oil-skill-update-check"})
    with urllib.request.urlopen(request, timeout=FETCH_TIMEOUT) as response:
        skills = json.load(response).get("skills", {})
    entry = skills.get(name)
    if not isinstance(entry, dict) or not re.fullmatch(r"\d+\.\d+\.\d+", str(entry.get("latest", ""))):
        return None
    # Free versions have a public download URL; paid versions do not. A paid version's included list names released companion Skills.
    free = bool(entry.get("download_url"))
    included = entry.get("included") if not free and isinstance(entry.get("included"), list) else []
    companions = [skill for skill in included
                  if isinstance(skill, str) and SKILL_NAME.fullmatch(skill) and skill != name and isinstance(skills.get(skill), dict)]
    return {"latest": entry["latest"], "free": free, "companions": companions}


def missing_companions(names: object) -> list[str]:
    """Companion Skills are installed beside this Skill; a missing directory or mismatched SKILL.md means it is not installed."""
    missing = []
    for skill in names if isinstance(names, list) else []:
        if not (isinstance(skill, str) and SKILL_NAME.fullmatch(skill)):
            continue
        try:
            found = read_skill(ROOT.parent / skill)
        except OSError:
            found = None
        if not found or found[0] != skill:
            missing.append(skill)
    return missing


def file_signature(path: str | Path | None) -> list:
    if not path:
        return []
    try:
        stat = Path(path).stat()
        return [str(path), stat.st_mtime_ns, stat.st_size]
    except OSError:
        return [str(path)]


def update_environment() -> dict[str, str]:
    """Pass only required paths, locale, and CLI authorization to the approved CLI; exclude unrelated secrets and injection options."""
    return {**{k: v for k, v in os.environ.items() if k.upper() in UPDATE_ENV_KEYS}, "CI": "1"}


def update_context(approved: bool = False) -> tuple[str, str | None, bool]:
    """Store only a fingerprint; do not reuse a cooldown after login configuration or dependencies change."""
    npx = shutil.which("npx")
    node = shutil.which("node")
    node_version = ""
    if node and approved:
        try:
            result = subprocess.run([node, "--version"], env=update_environment(), capture_output=True, text=True, timeout=3, encoding="utf-8")
            if result.returncode == 0:
                node_version = result.stdout.strip()
        except (OSError, subprocess.SubprocessError):
            pass
    version = re.fullmatch(r"v?(\d+)\.\d+\.\d+", node_version)
    ready = bool(npx and version and int(version.group(1)) >= 18)
    context = [API, file_signature(config_path()), os.environ.get("OIL_TOKEN", ""),
               os.environ.get("OIL_DOWNLOAD_TIMEOUT", ""), os.environ.get("OIL_UPDATE_TIMEOUT", ""),
               file_signature(npx), file_signature(node), node_version,
               bool(os.environ.get("OIL_NO_AUTO_UPDATE")), approved, CLI]
    fingerprint = hashlib.sha256(json.dumps(context).encode()).hexdigest()
    return fingerprint, npx, ready


class UpdateResult(NamedTuple):
    attempted: bool
    reason: str


def cli_error(stdout: str, stderr: str) -> str:
    # npx logs may precede JSON; do not repeat the CLI's raw message, which could expose information.
    for line in reversed((stdout + "\n" + stderr).splitlines()):
        try:
            data = json.loads(line)
        except ValueError:
            continue
        if isinstance(data, dict) and isinstance(data.get("error"), str):
            return data["error"]
    return ""


def auto_update(name: str, latest: str, free: bool, npx: str | None, ready: bool, approved: bool = False) -> UpdateResult:
    def updated() -> bool:
        skill = read_skill()
        return bool(skill and parse(skill[1]) >= parse(latest))
    return run_update(name, free, npx, ready, approved, updated)


def run_update(name: str, free: bool, npx: str | None, ready: bool, approved: bool, done) -> UpdateResult:
    """Update this directory using a pinned CLI; it also installs missing companion Skills. done() checks whether the requested result was achieved."""
    if not approved or os.environ.get("OIL_NO_AUTO_UPDATE"):
        return UpdateResult(False, "manual")
    if not (free or logged_in()):
        return UpdateResult(False, "unauthorized")
    if not ready:
        return UpdateResult(False, "dependencies")
    # CI=1 makes the CLI fail immediately when unauthenticated instead of waiting for browser confirmation.
    env = update_environment()
    try:
        result = subprocess.run([npx, "-y", CLI, "update", name, "--path", str(ROOT), "--json"], env=env,
                                stdin=subprocess.DEVNULL, capture_output=True, text=True,
                                timeout=resolve_update_timeout(), check=False, encoding="utf-8", errors="replace")
    except FileNotFoundError:
        return UpdateResult(False, "dependencies")
    except subprocess.TimeoutExpired:
        return UpdateResult(True, "download_timeout")
    except (OSError, subprocess.SubprocessError):
        return UpdateResult(True, "failed")
    error = cli_error(result.stdout, result.stderr)
    if error:
        return UpdateResult(True, error)
    # Network or missing-Node errors from npm before CLI startup are not JSON.
    if re.search(r"ENOTFOUND|EAI_AGAIN|ECONN\w+|ETIMEDOUT|ERR_SOCKET_TIMEOUT|fetch failed", result.stderr, re.I):
        return UpdateResult(True, "network")
    if re.search(r"node[^\n]*(?:not found|No such file)|EBADENGINE", result.stderr, re.I):
        return UpdateResult(False, "dependencies")
    if result.returncode == 0 and done():
        return UpdateResult(True, "updated")
    return UpdateResult(True, "failed")


def english() -> bool:
    """All command-line messages are English; the host may translate them for the conversation."""
    return True


def update_command(name: str, platform_name: str = os.name) -> str:
    # Use the same entry point and preserve the pinned CLI and environment allowlist; do not let the host construct an npx command.
    args = [sys.executable, str(ROOT / "scripts" / "check_update.py"), "--update"]
    return subprocess.list2cmdline(args) if platform_name == "nt" else shlex.join(args)


def product_name(name: str) -> str:
    if name == "oil-ui-pro":
        return "Oil UI Pro"
    if name == "oil-ui":
        return "Oil UI (open source)"
    return name


def notice(name: str, current: str, latest: str, detail: str, reason: str, platform_name: str = os.name) -> str:
    command = update_command(name, platform_name)
    label = product_name(name)
    intro = f"{label} {latest} is available (current: {current}){detail}. "
    if reason == "unauthorized":
        return intro + f"Authorization has expired or is missing. Run npx {CLI} login, then run {command}."
    if reason == "inactive":
        return intro + f"This Skill has no purchase record. Purchase it at https://ui.oiloil.org/en/pro/ to get updates, then run {command}."
    if reason == "dependencies":
        return intro + f"Automatic updates need Node.js 18 or later. Install it, then run {command}."
    if reason == "download_timeout":
        if platform_name == "nt":
            return intro + f"Package download timed out. Set OIL_UPDATE_TIMEOUT=900 and OIL_DOWNLOAD_TIMEOUT=600, then run {command}."
        return intro + f"Package download timed out. Run OIL_UPDATE_TIMEOUT=900 OIL_DOWNLOAD_TIMEOUT=600 {command}."
    return intro + f"To update, run {command}."


def skill_list(names: list[str]) -> str:
    return ", ".join(names)


def companion_detail(names: list[str]) -> str:
    if not names:
        return ""
    return f"; updating also installs the included {skill_list(names)}"


def companion_notice(name: str, names: list[str], reason: str, platform_name: str = os.name) -> str:
    command = update_command(name, platform_name)
    label, listed = product_name(name), skill_list(names)
    intro = f"Included with {label} but not installed yet: {listed}. "
    if reason == "unauthorized":
        return intro + f"Authorization has expired or is missing. Run npx {CLI} login, then run {command}."
    if reason == "dependencies":
        return intro + f"Installing it needs Node.js 18 or later. Install it, then run {command}."
    if reason == "download_timeout":
        return intro + f"The download timed out. Set OIL_UPDATE_TIMEOUT=900 and OIL_DOWNLOAD_TIMEOUT=600, then run {command}."
    if reason == "manual":
        return intro + f"To install it, run {command}."
    return intro + f"Automatic installation did not finish and will be retried later. To try again now, run {command}."


def companions_installed(name: str, names: list[str]) -> str:
    label, listed = product_name(name), skill_list(names)
    return f"Installed {listed}, included with {label}, in {ROOT.parent}. Start a new session to use it."


def companion_check(name: str, cache: dict, state: dict, install_path: Path, approved: bool, now: float) -> int:
    """When this Skill is current but included companions are missing, offer installation and install them with the same CLI after --update is authorized."""
    missing = missing_companions(cache.get("companions"))
    if not missing:
        if any(key.startswith("companion_") for key in state):
            save(install_path, {key: value for key, value in state.items() if not key.startswith("companion_")})
        return 0
    context, npx, ready = update_context(approved)
    target = ",".join(missing)
    reason = state.get("companion_failed_reason", "failed")
    cooldown = RETRY_AFTER_FAILURE if reason in {"network", "download_timeout"} else DAY
    if (state.get("companion_failed_for") != target or state.get("companion_failed_context") != context
            or now - float(state.get("companion_failed_at", 0)) >= cooldown):
        result = run_update(name, bool(cache.get("free")), npx, ready, approved, lambda: not missing_companions(missing))
        reason = result.reason
        if reason == "updated":
            save(install_path, {key: value for key, value in state.items() if not key.startswith("companion_")})
            print(companions_installed(name, missing))
            return 0
        for key in [key for key in state if key.startswith("companion_failed_")]:
            state.pop(key)
        if result.attempted:
            state.update(companion_failed_for=target, companion_failed_at=now,
                         companion_failed_reason=reason, companion_failed_context=context)
        save(install_path, state)
    if reason == "network":
        return 0
    language = "en" if english() else "zh"
    if (state.get("companion_notified_for") == target and state.get("companion_notified_reason") == reason
            and state.get("companion_notified_context") == context and state.get("companion_notified_language") == language
            and now - float(state.get("companion_notified_at", 0)) < DAY):
        return 0
    state.update(companion_notified_for=target, companion_notified_at=now, companion_notified_reason=reason,
                 companion_notified_context=context, companion_notified_language=language)
    save(install_path, state)
    print(companion_notice(name, missing, reason))
    return 0


def utf8_output() -> None:
    """The Agent on the other end of the pipe reads UTF-8; the console code page may not support it."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure") and not stream.isatty():
            stream.reconfigure(encoding="utf-8")


def main() -> int:
    utf8_output()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check for an available update")
    parser.add_argument("--update", action="store_true", help="Explicitly authorize updating this installation")
    args = parser.parse_args()
    approved = args.update
    if not (args.check or args.update):
        return 0
    if os.environ.get("OIL_NO_UPDATE_CHECK") or (ROOT / ".git").exists():
        return 0
    skill = read_skill()
    if not skill:
        return 0
    name, current = skill
    path = state_path(name)
    # The old shared file may contain failure and notification records; retain only public cache data during migration.
    previous_cache = load(path)
    cache = {key: value for key, value in previous_cache.items()
             if key in {"checked_at", "latest", "free", "companions", "fetch_failed_at"}}
    if cache != previous_cache:
        save(path, cache)
    install_path = installation_state_path(name)
    state = load(install_path)
    now = time.time()

    if now - float(cache.get("checked_at", 0)) >= CHECK_INTERVAL:
        if now - float(cache.get("fetch_failed_at", 0)) < RETRY_AFTER_FAILURE:
            return 0
        try:
            found = fetch(name)
        except Exception:
            found = None
        if found:
            cache.update(found)
            cache["checked_at"] = now
            cache.pop("fetch_failed_at", None)
        else:
            cache["fetch_failed_at"] = now
        save(path, cache)
        if not found:
            return 0

    latest = cache.get("latest")
    if not isinstance(latest, str) or not re.fullmatch(r"\d+\.\d+\.\d+", latest):
        return 0
    if parse(latest) <= parse(current):
        return companion_check(name, cache, state, install_path, approved, now)
    missing = missing_companions(cache.get("companions"))
    detail = companion_detail(missing)
    context, npx, ready = update_context(approved)

    reason = state.get("auto_failed_reason", "failed")
    cooldown = RETRY_AFTER_FAILURE if reason in {"network", "download_timeout"} else DAY
    if (state.get("auto_failed_version") != latest or state.get("auto_failed_context") != context
            or now - float(state.get("auto_failed_at", 0)) >= cooldown):
        result = auto_update(name, latest, bool(cache.get("free")), npx, ready, approved)
        reason = result.reason
        if reason == "updated":
            save(install_path, {})
            label = product_name(name)
            added = [skill for skill in missing if skill not in missing_companions(missing)]
            if english():
                extra = f", and installed the included {skill_list(added)} (start a new session to use it)" if added else ""
                print(f"{label} updated automatically to {latest} (previous: {current}){extra}. Read SKILL.md again before continuing.")
            else:
                extra = f", and installed the included {skill_list(added)} (start a new session to use it)" if added else ""
                print(f"{label} updated automatically to {latest} (previous: {current}){extra}. Read SKILL.md again before continuing.")
            return 0
        if result.attempted:
            state.update(auto_failed_version=latest, auto_failed_at=now,
                         auto_failed_reason=reason, auto_failed_context=context)
        else:
            for key in list(state):
                if key.startswith("auto_failed_"):
                    state.pop(key)
        save(install_path, state)

    if reason == "network":
        return 0

    language = "en" if english() else "zh"
    if (state.get("notified_version") == latest and state.get("notified_reason") == reason
            and state.get("notified_context") == context and state.get("notified_language") == language
            and now - float(state.get("notified_at", 0)) < DAY):
        return 0
    state["notified_version"], state["notified_at"] = latest, now
    state.update(notified_reason=reason, notified_context=context, notified_language=language)
    save(install_path, state)
    print(notice(name, current, latest, detail, reason))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
