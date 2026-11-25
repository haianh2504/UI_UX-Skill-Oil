# Light path

Use this path for one page or flow: a new page or flow, continuation of an approved direction, or a page-level rebuild. Throughout, read only the entry file, this file, and the one or two references named by the entry for this page type. Read references in the entry's “Read as needed” table only when their conditions arise; do not pre-read them.

When the user wants to compare directions/layouts or push a concept and visual lead further, use the deeper workflow in the entry file. It changes only how step 1 sets the direction; steps 2–5 stay the same. If the task matches another row in the entry's scope table, follow that row.

## 1. Write six lines before starting

Write these in the reply or design note, not in a separate document. Each line must state a concrete choice; if one cannot, that is what remains unclear about the page.

1. **User and task:** who is doing what, and on which device. Choose one primary viewport.
2. **Visual lead and primary action:** choose one of each for the hero and every key state; explain how secondary actions are reduced.
3. **Baseline and deviation:** follow the structures users already expect in this category. State where this page deviates and why this product warrants it. If there is no reason, do not deviate.
4. **Direction:** one sentence describing the first impression and what the page revolves around. If the entry file requires another deliverable for this page type, add it below this line.
5. **Typography, color, and visual lead:** specify type families and weight relationships; the background, accent, and derived selected/outline colors, including what they reference in the product; and whether the lead image/graphic comes from the project, a public asset, generation, or code.
6. **Motion and states:** describe feedback for the primary action, one state transition, and first entry; list states in the primary flow, such as empty, loading, error, and success.

When the user or you use words such as “premium,” “simple,” or “refined,” translate them into a visible decision in one of the lines above. If they cannot be made concrete, do not use them as a reason.

When user confirmation is required, condense lines 2–5 into three or four lines, send them, and end the turn. If the user says “you decide” or “build it directly,” or the task is unattended, write the lines and continue. Ask for confirmation only once. If the user wants to see only the hero first, build only the hero for this direction.

## 2. Implement

- Complete the primary states of this page or flow before considering other pages. The primary flow must reach a result from its entry point; do not build only a polished default state.
- If a key asset is needed, choose or create it first and arrange copy/actions around it instead of filling the layout and adding imagery later.
- **Group with space first; use lines last.** Keep items in a group close and groups apart. If grouping is still unclear, adjust type size/weight, then background color if needed. Reserve borders for clickable cards, inputs, and raised panels. Do not nest bordered blocks inside bordered areas, add lines where whitespace already separates groups, or draw two dividers for the same boundary.
- Define a small set of color, type-size, spacing, and radius variables, then reuse them. In an existing project, use its variables, components, and libraries. Fix issues at their source; do not mix in unrelated refactoring.
- Write realistic product content: vary names, numbers, and times; make buttons state what happens when pressed. Describe mock data, unconnected actions, and generated images in delivery notes instead of presenting them as real. Do not fabricate conversions, reviews, or metrics.
- For a standalone mockup without engineering constraints, use one `index.html` containing the styles and scripts.

## 3. Capture, inspect, and revise

Capture after completing a batch of changes, not after every individual edit:

```text
node <skill>/scripts/shoot.mjs index.html --size desktop,mobile --out shots
```

When building for one device, capture only that device using `--size desktop` or `--size mobile`. To capture after an interaction, add `--steps "Name: click .open; fill #name value"`; each group produces one image. If the host provides a dedicated screenshot tool listed under “Host tools” in [Tools](tools.md), use it. A generic browser screenshot tool does not replace it because it lacks the checks below. Consult that file or `--help` for other options as needed.

- **Fix each tool finding.** It checks console errors, horizontal overflow, failed images, text contrast, tiny text, tight line height, content stuck transparent, mobile inputs that trigger page zoom, dialog actions requiring scrolling, and excessive border grouping. Criteria are documented in the tool; do not memorize them. Put API errors unrelated to the visual result in delivery notes instead of changing business code.
- **After clearing the findings, inspect the images yourself.** Can you identify the visual lead and primary action within three seconds? Do multiline headings, body copy, and narrow-screen wrapping overlap, clip, or leave an orphaned word? Is the primary action visible on mobile? Saving a screenshot is not the same as inspecting it.
- **For interfaces that save data, test save, refresh, read-back, and one failure path.** If the project has an interaction-check script, run it before delivery.
- Run only the project's type checks and lint. Run a production build and the full test suite only when the user asks.

## 4. One independent review round

For a new interface or full redesign, assign a sub-agent with no production history for one review round after checking the screenshots yourself, even for a single page. Follow the [Visual review handoff protocol](visual-review.md). If the page has a primary task flow (form submission, a multi-step flow, or an operation that saves data), assign another reviewer for the [Lightweight UX walkthrough](ux-review.md) in the same round.

Fix findings in descending order of impact. At this point, read the reference from the entry's “Read as needed” table that matches the issue, then make the change. Inspect the affected visuals again afterward.

If the host cannot assign sub-agents or no reviewer can inspect images, self-review the screenshots and state “not independently reviewed” at delivery. Do not assign review for small edits.

## 5. Deliver

Delivery notes cover five items: the chosen direction and reason; what changed and what was not done, with reasons; motion implemented; review results and how key issues were handled (or why no review was assigned); and evidence locations. If a process directory was created, verify final changes with [Task workspace](workdir.md). Do not include process files in the formal deliverable or write them to the Skill installation directory.

Finally, list next steps from the entry file's “Next steps” section.
