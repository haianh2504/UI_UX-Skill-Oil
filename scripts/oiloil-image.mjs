#!/usr/bin/env node
// Optional oiloil image CLI for hosts without image tools. Node 22+, no dependencies.
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { randomUUID } from 'node:crypto';
import { fileURLToPath } from 'node:url';

const ACCOUNT = 'https://ui.oiloil.org/account/?tab=images';
const LOGIN = 'npx github:oil-oil/oil-cli login';
const MIME_EXT = { 'image/png': '.png', 'image/jpeg': '.jpg', 'image/webp': '.webp' };
const EXT_MIME = { '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp' };
const MAX_REF = 2 * 1024 * 1024;
const HELP = `Usage: node <skill>/scripts/oiloil-image.mjs <image|balance|status|pref> [options]
Requires Node 22+; no third-party dependencies. image generates with oiloil credits; add --ref to edit an image.

Common commands:
  node <skill>/scripts/oiloil-image.mjs image "<image description>" --out assets/generated.png
  node <skill>/scripts/oiloil-image.mjs image --prompt "<image description>" --size 2k --out assets/generated.webp
  node <skill>/scripts/oiloil-image.mjs image "<edit instructions>" --ref assets/input.png --size 1024x1536
  node <skill>/scripts/oiloil-image.mjs image "<object description>" --background transparent --out assets/cutout.webp
  node <skill>/scripts/oiloil-image.mjs balance
  node <skill>/scripts/oiloil-image.mjs status <idempotency-key>
  node <skill>/scripts/oiloil-image.mjs pref
  node <skill>/scripts/oiloil-image.mjs pref set <oiloil|host>
  node <skill>/scripts/oiloil-image.mjs pref clear

image options:
  --prompt, -p <text>   May also be supplied as trailing positional text; unquoted segments are joined with spaces.
  --size, -s <size>     1K|2K|4K or width x height; default: 1K. Case, X, and × are accepted.
                        Custom dimensions must be multiples of 16, longest side ≤ 3840, aspect ratio ≤ 3:1,
                        and total pixels in 655360..8294400.
  --out, -o <file>      Output file; default: assets/generated.png. Parent directories are created automatically.
  --ref, -r <file>      One local PNG/JPEG/WebP image, up to 2 MiB; format is detected from file contents.
  --background, -b <value> transparent creates a cutout; opaque or auto uses the same API.

status options:
  Accepts only an idempotency key used by an image request; checks running, completed, or failed state.
  --out, -o <file>      Save the original image from a completed request. Without this option, only query status.
                        Successful results are kept for 24 hours; expired or older requests can only be queried.

pref:
  Reads or writes the local image-generation preference; no login or network request is needed.
  pref                  Show the current preference (unset if not configured).
  pref set oiloil|host  Save a preference (oiloil uses the built-in generator; host uses the host's native tool).
  pref clear            Clear the saved preference.
  Stored in preferences.json beside config.json; config.json is not read or modified.

General options:
  --timeout <ms>        Request timeout: 250000 for image, 10000 for balance/status; range 1..900000.
  --help, -h            Print help.
Options may appear before or after a subcommand. Use --name=value or --name value; after --, read positional arguments.
No quality option is provided; the service fixes quality to medium. Existing files are not overwritten; a numbered name is used.
If the --out extension differs from the returned format, save using the actual format. On success, print the actual absolute path,
credits charged, and remaining balance.
Keep responses that may have generated an image or whose result is uncertain so they can be recovered; if writing the output fails,
save it to a fallback directory.
Generation requests are not retried automatically. After a network interruption, use status to query the original request and avoid duplicates.

The token is read from OIL_TOKEN first, then from the oil CLI config.json token:
  macOS/Linux: $XDG_CONFIG_HOME/oil/config.json, or ~/.config/oil/config.json when unset.
  Windows: %APPDATA%\\oil\\config.json, or the user's AppData\\Roaming\\oil\\config.json when unset.
This script does not log in or read the config's api field. Login command: ${LOGIN}
Balance and top-up: ${ACCOUNT}
OIL_IMAGE_API may use the official https://api.oiloil.org host or a loopback address for local testing; other hosts are rejected so the Oil token cannot be sent to an arbitrary endpoint.
OIL_API remains for the gallery, oil CLI, and update checks; it does not change the image API address.
The token, prompt, and reference image are sent only to the image API. The script does not print the token or write request headers to recovery files.

Exit codes: 0 success; 1 local read/write failure; 2 invalid arguments; 3 not logged in; 4 insufficient balance;
5 expired login; 6 network error or timeout; 7 API or response error; 8 save failure (response retained).
Successful results go to standard output; notices and errors go to standard error. No stack trace is printed.`;

class CliError extends Error {
  constructor(code, message) { super(message); this.code = code; }
}
const usage = message => { throw new CliError(2, `${message}. Run node <skill>/scripts/oiloil-image.mjs --help for usage.`); };
const quoted = value => JSON.stringify(value);
export function shellQuote(value, platform = process.platform) {
  const text = String(value);
  return platform === 'win32' ? `'${text.replaceAll("'", "''")}'` : `'${text.replaceAll("'", "'\\''")}'`;
}

const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
const PREF_VALUES = ['oiloil', 'host'];

export function parseArgs(argv) {
  const flags = argv.slice(0, argv.includes('--') ? argv.indexOf('--') : argv.length);
  if (!argv.length || flags.includes('--help') || flags.includes('-h')) return { help: true };
  const aliases = { p: 'prompt', s: 'size', o: 'out', r: 'ref', b: 'background' };
  const opts = {}, words = [];
  let command, literal = false;
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (!literal && arg === '--') { literal = true; continue; }
    if (!literal && arg.startsWith('-')) {
      const match = arg.match(/^(?:--([a-z-]+)|-([psorb]))(?:=(.*))?$/s);
      const key = match && (match[1] ?? aliases[match[2]]);
      if (!['prompt', 'size', 'out', 'ref', 'background', 'timeout'].includes(key)) usage(`Unsupported option ${arg}`);
      if (key in opts) usage(`--${key} may be specified only once${key === 'ref' ? '; only one reference image is supported' : ''}`);
      const value = match[3] ?? argv[++i];
      if (!value?.trim() || (match[3] === undefined && value.startsWith('-'))) usage(`Missing value for --${key}`);
      opts[key] = value;
    } else if (!command) {
      if (!['image', 'balance', 'status', 'pref'].includes(arg)) usage(`Unknown command ${arg}`);
      command = arg;
    } else words.push(arg);
  }
  if (!command) usage('Missing image, balance, status, or pref subcommand');
  if (command === 'pref') {
    if (Object.keys(opts).length) usage('pref takes no options. Usage: pref | pref set <oiloil|host> | pref clear');
    if (words.length === 0) {
      opts.action = 'get';
    } else if (words.length === 1 && words[0] === 'clear') {
      opts.action = 'clear';
    } else if (words.length === 2 && words[0] === 'set') {
      if (!PREF_VALUES.includes(words[1])) usage('pref set accepts only oiloil or host');
      opts.action = 'set';
      opts.value = words[1];
    } else {
      usage('pref usage: pref | pref set <oiloil|host> | pref clear');
    }
    return { command, opts };
  }
  if (command === 'status') {
    if (Object.keys(opts).some(key => !['timeout', 'out'].includes(key))) usage('status accepts only an idempotency key, --out, and --timeout');
    if (words.length !== 1 || !UUID_RE.test(words[0])) usage('status requires a valid idempotency key from an image request');
    if (opts.out && /[\\/]$/.test(opts.out)) usage('--out must be a file path');
    if (opts.out) opts.out = path.resolve(opts.out);
    opts.key = words[0];
  } else if (command === 'balance') {
    if (words.length || Object.keys(opts).some(key => key !== 'timeout')) usage('balance accepts only --timeout');
  } else {
    if (opts.prompt && words.length) usage('Provide the prompt as either positional text or --prompt, not both');
    opts.prompt = (opts.prompt ?? words.join(' ')).trim();
    if (!opts.prompt) usage('image requires an image description');
    const size = (opts.size ?? '1K').trim().toUpperCase();
    const dimensions = size.match(/^([1-9]\d*)\s*[X×]\s*([1-9]\d*)$/);
    if (!['1K', '2K', '4K'].includes(size) && !dimensions) usage('--size must be 1K, 2K, 4K, or width x height');
    if (dimensions) {
      const width = Number(dimensions[1]), height = Number(dimensions[2]);
      const pixels = width * height;
      if (width % 16 !== 0 || height % 16 !== 0 || Math.max(width, height) > 3840
        || Math.max(width, height) / Math.min(width, height) > 3
        || pixels < 655360 || pixels > 8294400) {
        usage('Custom --size must use dimensions divisible by 16, longest side at most 3840, aspect ratio at most 3:1, and 655360..8294400 total pixels');
      }
    }
    opts.size = dimensions ? `${dimensions[1]}x${dimensions[2]}` : size;
    if (opts.background !== undefined) {
      const bg = opts.background.trim().toLowerCase();
      opts.background = bg.toLowerCase() === 'transparent' ? 'transparent' : bg;
      if (!['transparent', 'opaque', 'auto'].includes(opts.background)) usage('--background must be transparent, opaque, or auto');
    }
    if (opts.out && /[\\/]$/.test(opts.out)) usage('--out must be a file path');
    opts.out = path.resolve(opts.out ?? 'assets/generated.png');
  }
  opts.timeout = Number(opts.timeout ?? (command === 'image' ? 250000 : 10000));
  if (!Number.isInteger(opts.timeout) || opts.timeout < 1 || opts.timeout > 900000) usage('--timeout must be an integer from 1 to 900000');
  return { command, opts };
}

function oilConfigDir(env = process.env, platform = process.platform, home = os.homedir()) {
  const p = platform === 'win32' ? path.win32 : path.posix;
  const root = platform === 'win32'
    ? env.APPDATA || p.join(home, 'AppData', 'Roaming')
    : env.XDG_CONFIG_HOME || p.join(home, '.config');
  return p.join(root, 'oil');
}

export function tokenConfigPath(env = process.env, platform = process.platform, home = os.homedir()) {
  const p = platform === 'win32' ? path.win32 : path.posix;
  return p.join(oilConfigDir(env, platform, home), 'config.json');
}

export function preferencesPath(env = process.env, platform = process.platform, home = os.homedir()) {
  const p = platform === 'win32' ? path.win32 : path.posix;
  return p.join(oilConfigDir(env, platform, home), 'preferences.json');
}

async function readPreferencesObject(file) {
  let raw;
  try { raw = await fs.readFile(file, 'utf8'); }
  catch (error) {
    if (error.code === 'ENOENT') return { exists: false, data: {} };
    throw error;
  }
  try {
    const parsed = JSON.parse(raw);
    if (parsed && typeof parsed === 'object' && !Array.isArray(parsed)) {
      return { exists: true, data: Object.fromEntries(Object.entries(parsed)) };
    }
    return { exists: true, data: {} };
  } catch {
    return { exists: true, data: {} };
  }
}

async function writePreferencesAtomic(file, data) {
  const dir = path.dirname(file);
  await fs.mkdir(dir, { recursive: true });
  const tmp = path.join(dir, `.preferences.${process.pid}.${randomUUID()}.tmp`);
  let handle;
  try {
    handle = await fs.open(tmp, 'wx', 0o600);
    await handle.writeFile(`${JSON.stringify(data, null, 2)}\n`, 'utf8');
    await handle.sync();
    await handle.close();
    handle = undefined;
    await fs.chmod(tmp, 0o600).catch(() => {});
    await fs.rename(tmp, file);
  } catch (error) {
    await handle?.close().catch(() => {});
    await fs.rm(tmp, { force: true }).catch(() => {});
    throw error;
  }
}

async function handlePref(opts) {
  const file = preferencesPath();
  const { exists, data } = await readPreferencesObject(file);
  if (opts.action === 'get') {
    const value = Object.hasOwn(data, 'image_tool') && PREF_VALUES.includes(data.image_tool) ? data.image_tool : null;
    if (value === 'oiloil') console.log('Current image-generation preference: oiloil (prefer the built-in oiloil image tool).');
    else if (value === 'host') console.log('Current image-generation preference: host (prefer the host-native image tool).');
    else console.log('Current image-generation preference: unset.');
    return;
  }
  if (opts.action === 'set') {
    await writePreferencesAtomic(file, { ...data, image_tool: opts.value });
    if (opts.value === 'oiloil') console.log('Saved image-generation preference: oiloil (prefer the built-in oiloil image tool).');
    else console.log('Saved image-generation preference: host (prefer the host-native image tool).');
    return;
  }
  if (!exists) {
    console.log('Image-generation preference is already unset; nothing to clear.');
    return;
  }
  const rest = Object.fromEntries(Object.entries(data).filter(([key]) => key !== 'image_tool'));
  if (Object.keys(rest).length === 0) {
    await fs.rm(file, { force: true });
  } else {
    await writePreferencesAtomic(file, rest);
  }
  console.log('Cleared image-generation preference (now unset).');
}

export async function readOilToken(env = process.env, platform = process.platform, home = os.homedir()) {
  if (env.OIL_TOKEN?.trim()) return env.OIL_TOKEN.trim();
  try {
    const config = JSON.parse(await fs.readFile(tokenConfigPath(env, platform, home), 'utf8'));
    return typeof config?.token === 'string' ? config.token.trim() : '';
  } catch { return ''; }
}

function apiRoot() {
  try {
    const url = new URL(process.env.OIL_IMAGE_API?.trim() || 'https://api.oiloil.org');
    const loopback = ['localhost', '127.0.0.1', '[::1]'].includes(url.hostname.toLowerCase());
    if (!(url.protocol === 'https:' && url.hostname.toLowerCase() === 'api.oiloil.org')
      && !(url.protocol === 'http:' && loopback)) throw new Error();
    if (url.username || url.password || url.search || url.hash) throw new Error();
    return url.href.replace(/\/+$/, '');
  } catch { usage('OIL_IMAGE_API must use https://api.oiloil.org or a loopback HTTP URL for local testing, without credentials, query parameters, or fragments'); }
}

async function referenceImage(file) {
  try {
    const info = await fs.stat(file);
    if (!info.isFile()) usage('--ref must point to a local image file');
    if (info.size > MAX_REF) usage('oiloil reference images are limited to 2 MiB; resize the image or remove --ref');
    const bytes = await fs.readFile(file);
    if (bytes.length > MAX_REF) usage('oiloil reference images are limited to 2 MiB; resize the image or remove --ref');
    const mime = bytes.subarray(0, 8).equals(Buffer.from([137, 80, 78, 71, 13, 10, 26, 10])) ? 'image/png'
      : bytes[0] === 255 && bytes[1] === 216 && bytes[2] === 255 ? 'image/jpeg'
        : bytes.toString('ascii', 0, 4) === 'RIFF' && bytes.toString('ascii', 8, 12) === 'WEBP' ? 'image/webp' : null;
    if (!mime) usage('--ref supports PNG, JPEG, and WebP files only');
    return `data:${mime};base64,${bytes.toString('base64')}`;
  } catch (error) {
    if (error instanceof CliError) throw error;
    throw new CliError(1, 'Could not read the reference image. Check the --ref path and file permissions; no generation request was sent.');
  }
}

// Reserve writable recovery storage BEFORE sending a potentially charged request.
async function prepareOutput(out, idempotencyKey) {
  let dir, handle, requestHandle;
  try {
    await fs.mkdir(path.dirname(out), { recursive: true });
    const info = await fs.lstat(out).catch(error => { if (error.code !== 'ENOENT') throw error; });
    if (info?.isDirectory()) usage('--out must be a file path');
    dir = await fs.mkdtemp(path.join(os.tmpdir(), 'oiloil-image-'));
    const requestFile = path.join(dir, 'request.json');
    requestHandle = await fs.open(requestFile, 'wx', 0o600);
    await requestHandle.writeFile(JSON.stringify({ endpoint: 'images', idempotency_key: idempotencyKey }), 'utf8');
    await requestHandle.sync();
    await requestHandle.close();
    requestHandle = undefined;
    const file = path.join(dir, 'response.json');
    handle = await fs.open(file, 'wx', 0o600);
    return { dir, file, requestFile, handle, idempotencyKey, out };
  } catch (error) {
    await requestHandle?.close().catch(() => {});
    await handle?.close().catch(() => {});
    if (dir) await fs.rm(dir, { recursive: true, force: true }).catch(() => {});
    if (error instanceof CliError) throw error;
    throw new CliError(1, 'Could not prepare the output or recovery directory. Check --out, temporary-directory permissions, and available space; no generation request was sent.');
  }
}

const UNSAFE_DETAIL_RE = /(?:upstream|model service|vendor|channel|route)|(?:zenmux|openai|anthropic|gemini|aigocode|cloudflare)|(?:^|[^a-z])(?:yir|vertex)|(?:^|[^a-z])(?:google|replicate|midjourney|provider|traceback|stack|exception|syntaxerror|typeerror|referenceerror|econnreset|etimedout|enotfound|socket)(?:$|[^a-z])|(?:https?:|file:|at\s+\S+\s*\(|<\/?[a-z]|\\n)/i;

function apiErrorCode(raw) {
  try {
    const data = JSON.parse(raw);
    if (data && typeof data === 'object' && !Array.isArray(data)
      && typeof data.request_id === 'string' && /^req_[0-9a-f]+$/i.test(data.request_id)
      && typeof data.error?.code === 'string') {
      return data.error.code;
    }
    return '';
  } catch { return ''; }
}

function knownErrorCode(raw) {
  try {
    const code = JSON.parse(raw)?.error?.code;
    return typeof code === 'string' ? code : '';
  } catch { return ''; }
}

function errorDetail(raw) {
  try {
    const message = JSON.parse(raw)?.error?.message;
    if (typeof message !== 'string' || /[\r\n]/.test(message)) return '';
    const text = message.replace(/\s+/g, ' ').trim();
    if (!text || text.length > 160 || !/[\u4e00-\u9fff]/.test(text) || UNSAFE_DETAIL_RE.test(text)) return '';
    return text;
  } catch { return ''; }
}

async function request(command, opts, token, root, recovery) {
  let response, raw;
  const endpoint = command === 'image' ? 'images' : command === 'balance' ? 'credits' : `requests/${opts.key}?endpoint=images`;
  try {
    response = await fetch(`${root}/v1/${endpoint}`, {
      method: command === 'image' ? 'POST' : 'GET',
      headers: {
        Authorization: `Bearer ${token}`,
        ...(command === 'image' ? { 'Content-Type': 'application/json', 'Idempotency-Key': opts.idempotencyKey } : {}),
      },
      ...(command === 'image' ? { body: JSON.stringify(opts.body) } : {}),
      signal: AbortSignal.timeout(opts.timeout),
      redirect: 'error',
    });
    raw = await response.text();
  } catch {
    if (recovery && command === 'image') recovery.statusRequired = true;
    throw new CliError(6, command === 'image'
      ? `Could not connect to oiloil or the request timed out. No image was received, and the charge status is unknown. Use the status command shown next to query the original request, or check the record at ${ACCOUNT}; do not generate again directly.`
      : command === 'status'
        ? 'Could not connect to oiloil or the request timed out, so the original request status is temporarily unavailable. Check the network and retry the same command; do not generate again.'
        : `Could not connect to oiloil or the request timed out, so the balance is temporarily unavailable. Check the network and retry, or visit ${ACCOUNT}; continue with the task.`);
  }
  if (response.status === 401) throw new CliError(5, `The oiloil login has expired. Run ${LOGIN} to sign in again and visit ${ACCOUNT} to check or top up your balance; continue with the task and mention this once when appropriate.`);
  if (response.status === 402) throw new CliError(4, `The oiloil balance is insufficient; image generation did not start. Top up at ${ACCOUNT}; continue with the task and mention this once when appropriate.`);
  if (command === 'status' && response.status === 404) {
    throw new CliError(7, 'Image request not found. Verify the idempotency key; do not generate again, and check the account record if needed.');
  }
  if (response.status === 400) {
    const detail = errorDetail(raw);
    throw new CliError(2, `Invalid oiloil arguments${detail ? `: ${detail}` : ' (HTTP 400)'}. Correct them and retry.`);
  }
  if (response.status === 409 && command === 'image') {
    recovery.statusRequired = true;
    throw new CliError(7, 'oiloil detected a duplicate idempotency key. Use the status command shown next to query the original request; do not generate again directly.');
  }
  if (response.status === 429) {
    const retryAfter = response.headers.get('retry-after')?.trim();
    const retryHint = retryAfter && /^\d+$/.test(retryAfter) ? `(retry after ${retryAfter}s)` : '';
    if (command === 'status') {
      throw new CliError(7, `oiloil status queries are rate-limited (HTTP 429) ${retryHint}; retry the same command later and do not generate again.`);
    }
    if (command === 'balance') {
      throw new CliError(7, `oiloil balance queries are rate-limited (HTTP 429) ${retryHint}; retry later and continue with the task.`);
    }
    const code = apiErrorCode(raw) || knownErrorCode(raw);
    if (code === 'rate_limit_exceeded') {
      throw new CliError(7, `oiloil requests are rate-limited (HTTP 429) ${retryHint}; no image was received and no credits were charged. Retry later.`);
    }
    if (code === 'cost_budget_exceeded') {
      throw new CliError(7, `The current oiloil image-generation quota has been reached (HTTP 429) ${retryHint}; no image was received and no credits were charged. Retry later.`);
    }
    const detail = errorDetail(raw);
    throw new CliError(7, `oiloil request rate or quota limit reached (HTTP 429)${detail ? `: ${detail}` : ''} ${retryHint}; no image was received and no credits were charged. Retry later.`);
  }
  if (response.status >= 400 && response.status < 500) {
    throw new CliError(7, `oiloil rejected the request (HTTP ${response.status}); no image was received. Check the request and retry.`);
  }
  if (!response.ok) {
    if (command === 'image') {
      const code = response.status >= 500 ? apiErrorCode(raw) : '';
      if (response.status === 504 && code === 'timeout') {
        throw new CliError(7, 'oiloil image generation timed out (HTTP 504); no image was received and no credits were charged. Retry later.');
      }
      if (response.status === 502 && code === 'upstream_error') {
        throw new CliError(7, 'oiloil is temporarily busy or unavailable (HTTP 502); no image was received and no credits were charged. Retry later.');
      }
      if (recovery) recovery.statusRequired = true;
      throw new CliError(7, `Unexpected oiloil response (HTTP ${response.status}); the charge status is unknown. Use the status command shown next to query the original request, or check ${ACCOUNT}; do not generate again directly.`);
    }
    if (command === 'status') {
      throw new CliError(7, `Unexpected oiloil response (HTTP ${response.status}); the original request status is temporarily unavailable. Retry the same command later or check ${ACCOUNT}; do not generate again.`);
    }
    throw new CliError(7, `Unexpected oiloil response (HTTP ${response.status}); the balance is temporarily unavailable. Retry later or visit ${ACCOUNT}; continue with the task.`);
  }
  if (recovery) {
    // Persist only 2xx responses before validating image/usage, so a malformed paid result is recoverable.
    try {
      await recovery.handle.writeFile(raw, 'utf8');
      await recovery.handle.sync();
    } catch {
      // A second filesystem may still be writable; do not throw away the in-memory result.
      try { recovery.extra = await writeUnique(path.join(path.dirname(opts.out), `oiloil-response-${randomUUID()}.json`), Buffer.from(raw), 0o600); }
      catch { recovery.writeFailed = true; }
    }
    recovery.received = true;
  }
  try { return JSON.parse(raw); }
  catch { throw new CliError(7, 'oiloil returned an unreadable response and did not retry automatically; check the account record first.'); }
}

async function writeUnique(target, bytes, mode = 0o644) {
  const ext = path.extname(target), stem = target.slice(0, target.length - ext.length);
  for (let suffix = 0; ; suffix++) {
    const file = suffix ? `${stem}-${suffix}${ext}` : target;
    let handle;
    try { handle = await fs.open(file, 'wx', mode); }
    catch (error) { if (error.code === 'EEXIST') continue; throw error; }
    try {
      await handle.writeFile(bytes);
      await handle.sync();
      await handle.close();
      return file;
    } catch (error) {
      await handle.close().catch(() => {});
      await fs.rm(file, { force: true }).catch(() => {});
      throw error;
    }
  }
}

const validNumber = value => typeof value === 'number' && Number.isFinite(value) && value >= 0;

function decodeImage(result) {
  const mime = result?.image?.mime_type, data = result?.image?.data;
  const ext = Object.hasOwn(MIME_EXT, mime) ? MIME_EXT[mime] : null;
  if (!ext || typeof data !== 'string' || !data) {
    throw new CliError(7, 'oiloil returned an invalid image format or payload and did not retry automatically; retain the response and check the account record first.');
  }
  const bytes = Buffer.from(data, 'base64');
  // A repeated-group base64 regexp can overflow V8's stack on large images.
  if (!bytes.length || bytes.toString('base64') !== data) {
    throw new CliError(7, 'oiloil returned empty image data or invalid base64 and did not retry automatically; check the account record first.');
  }
  return { mime, ext, bytes };
}

async function saveImage(result, opts, recovery) {
  const { mime, ext, bytes } = decodeImage(result);
  const requestedExt = path.extname(opts.out);
  const target = EXT_MIME[requestedExt.toLowerCase()] === mime ? opts.out
    : `${opts.out.slice(0, opts.out.length - requestedExt.length)}${ext}`;
  let actual, fallback = false;
  try { actual = await writeUnique(target, bytes); }
  catch {
    fallback = true;
    try { actual = await writeUnique(path.join(recovery.dir, `generated${ext}`), bytes); }
    catch { throw new CliError(8, 'The image was returned, but neither the output nor fallback image could be written. Retain the response and check disk space and permissions; do not generate again.'); }
  }
  if (!validNumber(result?.usage?.credits) || !validNumber(result?.usage?.balance)) {
    throw new CliError(7, `Image saved to ${quoted(actual)}, but the API did not return valid credits charged or balance values. Check ${ACCOUNT}; do not generate again.`);
  }
  console.log(`Image saved to ${quoted(actual)}; charged ${result.usage.credits} credits, ${result.usage.balance} credits remaining.${fallback ? ' The requested output path could not be written; the image was saved to a fallback directory.' : ''}`);
  return fallback;
}

export async function main(argv = process.argv.slice(2)) {
  let recovery, keepRecovery = false;
  try {
    const parsed = parseArgs(argv);
    if (parsed.help) { console.log(HELP); return 0; }
    const { command, opts } = parsed;
    if (command === 'pref') {
      await handlePref(opts);
      return 0;
    }
    const token = await readOilToken();
    if (!token) throw new CliError(3, `Not logged in to oiloil; cannot ${command === 'image' ? 'generate an image with credits' : 'query account information'} yet. Run ${LOGIN} to sign in and visit ${ACCOUNT} to check or top up your balance; continue with the task and mention this once when appropriate.`);
    const root = apiRoot();
    if (command === 'image') {
      opts.body = { prompt: opts.prompt, size: opts.size };
      if (opts.background && opts.background !== 'auto') opts.body.background = opts.background;
      if (opts.ref) opts.body.reference_image = await referenceImage(opts.ref);
    }
    if (command === 'image' || (command === 'status' && opts.out)) {
      opts.idempotencyKey = command === 'image' ? randomUUID() : opts.key;
      recovery = await prepareOutput(opts.out, opts.idempotencyKey);
    }
    const result = await request(command, opts, token, root, recovery);
    if (command === 'balance') {
      if (!validNumber(result?.balance)) throw new CliError(7, 'oiloil did not return a valid balance; query again later or check the account page.');
      console.log(`oiloil balance: ${result.balance} credits.`);
    } else if (command === 'status') {
      if (typeof result?.request_id !== 'string' || !result.request_id
        || !['running', 'completed', 'failed'].includes(result?.state) || !validNumber(result?.credits)
        || (result.state !== 'completed' && (result.credits !== 0 || result.image !== undefined))) {
        throw new CliError(7, 'oiloil did not return a valid status for the original request; retry later or check the account page.');
      }
      const recoverable = result.state === 'completed' && result.image !== undefined;
      if (recoverable && result.usage && result.usage.credits !== result.credits) {
        throw new CliError(7, 'The original request credits returned by oiloil do not match; check the account page first and do not generate again.');
      }
      if (result.state === 'completed' && !recoverable && opts.out) {
        if (recovery) recovery.received = false;
        throw new CliError(7, 'The original request completed, but its image has expired or predates result recovery and cannot be retrieved with status. Check the account record first; do not generate again directly.');
      }
      if (recoverable && !opts.out) {
        if (!validNumber(result.usage?.credits) || !validNumber(result.usage?.balance)) throw new CliError(7, 'oiloil did not return valid credits for the original request; retry later or check the account page.');
        decodeImage(result);
      }
      const note = result.state === 'running' ? 'The request is still processing; do not generate again.'
        : result.state === 'failed' ? 'Use a new idempotency key if you need to retry.'
          : recoverable ? (opts.out ? '' : 'The image can be recovered; use the same command with --out <file> to save it.')
            : 'The image has expired or the request predates result recovery and cannot be retrieved with status.';
      if (!recoverable || !opts.out) console.log(`Original request status: ${result.state}; request ID: ${result.request_id}; ${result.credits} credits settled. ${note}`);
      if (recoverable && opts.out) keepRecovery = await saveImage(result, opts, recovery);
    } else keepRecovery = await saveImage(result, opts, recovery);
    return 0;
  } catch (error) {
    const failure = error instanceof CliError ? error : new CliError(1, 'Local operation failed; check file paths, permissions, and available space.');
    console.error(failure.message);
    keepRecovery = Boolean(recovery && (recovery.received || recovery.statusRequired));
    if (recovery?.received) console.error(`Generation response retained at ${quoted(recovery.extra ?? recovery.file)}${recovery.writeFailed ? ' (write incomplete; check disk space)' : ''}. Recover the returned result first; do not generate again.`);
    if (recovery?.statusRequired) console.error(`Original request idempotency key: ${recovery.idempotencyKey}. Run node <skill>/scripts/oiloil-image.mjs status ${recovery.idempotencyKey}${recovery.out ? ` --out ${shellQuote(recovery.out.replaceAll(path.sep, '/'))}` : ''} to query and recover the original image; request details are retained at ${quoted(recovery.requestFile)}.`);
    return failure.code;
  } finally {
    await recovery?.handle.close().catch(() => {});
    if (recovery && !recovery.received) await fs.rm(recovery.file, { force: true }).catch(() => {});
    if (recovery && !keepRecovery) {
      await fs.rm(recovery.dir, { recursive: true, force: true }).catch(() => {});
      if (recovery.extra) await fs.rm(recovery.extra, { force: true }).catch(() => {});
    }
  }
}

const real = file => fs.realpath(file).catch(() => path.resolve(file));
if (process.argv[1] && await real(process.argv[1]) === await real(fileURLToPath(import.meta.url))) {
  process.exitCode = await main();
}
