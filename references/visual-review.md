# Visual review handoff protocol (for the main agent)

The main agent uses this file to request an independent review. Scoring criteria and checks are in the [Reviewer manual](reviewer-manual.md); the reviewer reads that file, not the main agent. Follow the handoff checklist below. If the caller specified domain criteria, include them with the task mode. Domain criteria override conflicting checks; whether to score or remain read-only is still determined by the task.

## 1. When to delegate and which mode to use

After completing a key page, design, or change, use the checklist below to select the reviewer mode:

| Change made | Reviewer prompt template |
| --- | --- |
| Explore a new interface or redesign the existing one (remodel) | `Read references/reviewer-manual.md. Review these screenshots using the “New interface and redesign review” criteria and give a score from 1 to 10.` |
| **Review an existing interface**: reorganize, upgrade, polish, or extend it | `Read references/reviewer-manual.md. Compare the supplied current-state specification against the “Existing interface polish review” criteria and identify deviations. Do not score.` |
| Small change, single spacing adjustment, or color tweak | **Do not delegate a reviewer**; the main agent can check it against the context. |

Replace paths in the template with absolute paths inside this Skill directory; the sub-agent's working directory is different. Append this instruction to every prompt: `First inspect the overall composition, text readability, and visibility of the primary action in the representative screenshots, then review against the applicable criteria. Do not request more evidence when the existing evidence is sufficient; do not require screenshots for every language, page, and state.` Independent blind image reviews often take 4–10 minutes, so raise or disable the host's command timeout to avoid interruption.

## 2. Main-agent handoff checklist

When using the host's isolated execution capability, provide:
- **Required**: Current-version screenshots selected within the default scope in [Tools](tools.md), plus motion evidence when needed (identify the device viewport); the user's original task; design boundaries and constraints; and the one-sentence direction statement (or the north star from the direction card). Summarize other hard constraints the reviewer needs, such as a brand requirement to show its wordmark on every screen. Do not provide the full direction card.
- **If available**: Existing project color and component rules (required for polishing an existing project); the direction card's color rationale—the sentence explaining what product element informed the colors; and any `DESIGN.md` or equivalent. For an existing-interface polish review, provide the full document and use it as the standard. For a new interface or redesign, include only brand assets and “do not” rules in the constraints.
- **Do not provide**: Source code, arguments defending your implementation, or scores from previous reviews; scoring must be independent.

Evidence must come from the current version and be accessible to the reviewer. Evidence from the previous round may be reused for states and motion untouched in this round; identify reused files in the handoff. For long pages, provide a full-page image that shows the overall rhythm. If text or key details cannot be judged, add only the relevant close-up; detail images cannot replace the overall composition.

Do not prepare separate evidence for every animation. Provide an existing sequence image or a page the reviewer can operate directly. Use recordings only under the conditions in [Tools](tools.md); do not record every state. Ask for an additional operation only when current evidence cannot support a conclusion; do not repeat a flow that is already clear.
If no isolated reviewer can inspect images, the main agent still does not read the manual. Self-review actual screenshots using the relevant domain entry and state “not independently reviewed” at delivery. Do not score visual design without actual imagery.

## 3. How the main agent handles reviewer feedback

After receiving the report, make changes using these principles:
- **If the first item says “redo”**: return to the direction notes (or the direction card) and reconsider the structure or visual lead of the affected section. Do not patch issues one by one.
- **Follow the issue list**: address findings in descending order of impact. Record the “preserve” item in the design notes and use it as a reference; do not polish it away.
- **Make concrete adjustments**: translate high-level feedback such as “too crowded” or “unclear hierarchy” into actual spacing, type-size, and shadow changes. If the reviewer proposes changing a user-locked brand color or overall structure, explain briefly and do not adopt it.
- **Avoid loops**: if aesthetic disagreements become deadlocked and repeated changes bring no visible benefit, keep the version you consider best and stop iterating.
