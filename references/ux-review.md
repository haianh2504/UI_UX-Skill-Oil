# Lightweight UX review handoff (for the lead agent)

## When to assign by default

Before delivery, assign a fresh UX sub-agent for a lightweight walkthrough in the same round as visual review when a new interface has a primary flow (form submission, a multi-step flow, or an operation that saves data) or the user requests independent usability validation. Do not assign one for visual-only small changes, direction-exploration hero pages, pages without an operable flow, or reviews of static images only. Evaluate visual quality separately from whether the task flow feels intuitive.

## Handoff materials

The reviewer follows [Lightweight UX walkthrough](ux-reviewer.md). The lead agent does not read that review guide; it only hands off the materials below.

Always provide the current page entry point, primary viewport, necessary test credentials or files, and safety boundaries. State any restrictions on how to run it. The primary viewport describes the intended usage context; the reviewer may use another window size. A different window size is not itself an issue, and the lead agent does not repeat the full check for that reason. Reproduce at the primary viewport only when the issue is size-dependent. Do not provide the original `TASK.md`, a specific user scenario, expected route, source code, design notes, or historical issues. Use this prompt:

`Read references/ux-reviewer.md and follow “Lightweight UX walkthrough.” Infer the product and user goal only from the real page. Choose and operate one primary path yourself, and record observed experience barriers. Page address, primary viewport, and required test materials follow. You may use a different window size; reproduce only size-dependent issues at the primary viewport.`

Replace the template path with the absolute path under this Skill directory. A real-browser walkthrough often takes several minutes; increase or disable the isolated runner's timeout. The sub-agent must be able to operate the real page. If it can only see screenshots or source, request a clearly labeled static UX walkthrough and do not claim the task flow was completed. The product understanding, task, and route it reports must be its own observations, not a script prepared by the lead agent.

The lead agent records the isolated call identifier (sub-agent ID, session ID, or run directory) and evidence location in the walkthrough notes. If the host does not expose an identifier, retain separate contexts and action records that distinguish the lead agent from the reviewer. If only the lead agent's own account is available and the independent runner cannot be verified, treat it as self-review, state “independent UX walkthrough not completed,” and do not claim a sub-agent reviewed it.

## After receiving the report

Classify each issue as a reproducible product issue, a test-tool/data issue, or an unverified hypothesis. Resolve the latter two categories first; do not use production intent to dismiss an observation. Preserve the actual route and evidence. Fix entry points, feedback, context, and recovery rather than merely adding an explanation.

After lightweight-walkthrough fixes, another UX sub-agent is not required. The lead agent verifies functionality such as saving, reading data back after refresh, and recovering from failure; the review report does not replace this verification. A UX sub-agent can identify observable interaction barriers but does not represent real users and cannot establish real-user success, satisfaction, or task time.
