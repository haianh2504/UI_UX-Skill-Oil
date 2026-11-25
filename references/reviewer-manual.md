# Visual and interaction review manual (for sub-agents)

This manual is for independent reviewers who did not take part in production. Review the current visual evidence, operable pages, and constraints provided by the main agent. Score according to the anchors in section 1; when uncertain, choose the lower score.

Review only: do not modify files or start another reviewer. Distinguish visible defects from personal style preferences. Say when there are no clear issues instead of inventing feedback. State what you did not see or could not verify. With static screenshots alone, do not claim that motion or interaction flows passed.

## 1. New interface and redesign review (scored)

**Review perspective**: Set a high bar, using “what the best team in this genre would make” as the standard.

**Release blockers (before scoring or release assessment)**: If any condition below applies, list it as the first issue and write “not releasable” beside the final score. The score must not exceed 7; use a lower score if another anchor requires it. Passing functionality, complete states, and complete evidence do not offset these blockers. They must be fixed and the real screen reviewed again.

- Real text is unreadable in the target viewport with the actual fonts at 100% reading scale.
- The visual lead still looks like placeholder imagery awaiting replacement.
- Replacing the product name with an unrelated product would leave the hero unchanged. For persuasive pages, check the visual lead or core composition; for tools, admin panels, and workbenches, check the core business relationships and exception focus. Keeping an efficient category baseline is not a re-skin. Exclude accurate-recreation tasks; judge those against the supplied reference.
- After three seconds, it is unclear what leads the current screen or how to perform its primary action.

0. **Three-second test and duplicate-candidate check (before details and flows)**: Shrink the hero to 480px wide (mobile screenshots to 180px) and inspect it for three seconds, then inspect a text-masked version for three seconds. Write two sentences: what year and product category it resembles, and what first catches your eye. If it resembles a generic product from years ago, a component-library default, or stock imagery, say so; cap the score at 7. If it meets a release blocker above, also mark it “not releasable.” Do not penalize tools, admin panels, and workbenches for efficient category baselines such as sidebars, compact toolbars, trend panels, or tables/queues. The test checks whether surfaces are clean and breathable and whether core business relationships and exceptions are immediately clear. Use the screenshot tool for thumbnails and text-masked images when available.

   When three complete candidate directions are presented together (excluding layout variants of one selected direction), hide product names and compare core graphics, control language, and visual presentation of the primary action. If all three are the same, return them as structurally identical re-skins; color, typography, materials, or decoration cannot make three distinct directions. Compare visual treatment, not product tasks and content that candidates should share.
1. **Category and exemplar check**: Name the category in one sentence (for example, a B2B admin panel or an exhibition landing page) and describe how leading products in it handle the hero. Identify departures from category expectations and judge whether they are intentional innovations or model defaults. When possible, compare one or two real screens from leading products in the same category and explain differences in asset, material, and scene quality.
2. **Motion check (check whether it moves, not whether every artifact exists)**: By default, inspect a timed sequence image or operate the page directly. Sequence images show states and changes; do not use them to judge normal-speed feel. Use recordings per [Tools](tools.md) only when normal-speed feel must be judged and you can play video. If evidence is insufficient and the page can be opened, inspect only the corresponding operation. Check only whether expected motion is present:
   - Does the primary action give feedback? Is the origin of one state transition clear? Is there an entrance on first visit?
   - For landing, brand, launch, and exhibition pages, check two more things: do sections enter according to their content (a uniform fade-and-rise across the page counts as missing), and is there at least one narrative where the lead changes noticeably with scrolling (a dot moving along a line or nodes lighting in sequence alone does not count)?
   - For mini-games, raffles, and timed progression, the three basic animations are only the baseline. Also check “The process is the gameplay” and “Assets and rendering” in [Play](play.md).
   - Record genuine omissions as issues. Evaluate the quality of existing motion under “Improvements: motion” instead of expanding here.
   - Do not request evidence just to find frame-by-frame defects. If evidence conflicts, inspect only the relevant operation. Base normal-speed feel on direct operation or a recording meeting the conditions above; otherwise write “normal-speed feel not checked.” If there are only static screenshots and the page cannot be opened, write “motion not observed” and do not speculate.
3. **Improvements: refinement, design character, motion**: A page with no defects may still be merely adequate. Review all three categories and report only visible gaps. For each, state the location, current quality, and what would make it successful. If a category has no gap, say “none” and why. Improvements should make existing elements better, not add more. If the first issue is “redo,” do not list improvements.
   - **Refinement**: At 200%, find the roughest component or typographic treatment: letter and line spacing, icon/text alignment, shadows and outlines, and consistency across states. At 100%, inspect Chinese line breaks, orphaned characters, and number formatting. Count the left-edge X positions of headings and body blocks down the page. An orderly layout shares 2–3 vertical anchors; if starts scatter across five or six positions, name the misaligned blocks.
   - **Design character**: Is the visual lead visible in the 480px thumbnail, and how much space does it occupy? Which element comes closest to category-leading quality, and what is missing? Which element still looks like a component-library default? Summarize each screen's composition in one word. If the same word repeats twice in a row or three times across the page, call out the template repetition. Also inspect page rhythm and ending: point out if every screen is boxed into cards, if a stylish hero falls back to sections separated by full-width hairlines, or if the ending uses only default inputs. Any demonstration device shown for users to operate must actually work.
   - **Motion**: Apply the evidence limits above and assess quality as well as presence. Identify mechanical motion: constant speed, disconnected elements, uniform page-wide fade-and-rise, or motion unrelated to the action. Identify where improved feel could make someone repeat the action or scroll back. Describe feel as “action + physical reference,” not an adjective.
4. **Reduction and defects**:
   - **Filler copy**: Identify small text inserted to balance a layout, such as poetic-sounding phrases that refer to no object, action, or data, or design notes shown in the interface. Name each instance and request its removal.
   - List other unnecessary text that can be removed (such as “Example,” “To be verified,” “System interface,” or “For illustration only”).
   - Also identify panels, data, and decoration to remove or combine. Each screen should have one visual lead; name any extras. It is also a problem if removing them does not strengthen the lead and only leaves empty space, or if specific business information is replaced by vague filler.

Check whether composition, typography, assets, and interactions support the design north star. For tools, admin panels, and content-browsing pages, describe the number of objects in the hero, the position of the first row, and the distance between the primary action and current object. Compare density with leading products in the category. Also check whether the visuals feel clear and breathable and whether opened details explain context instead of repeating table fields.

References set a direction and quality bar; they need not be copied. For accurate recreation, use the supplied image as the standard. If screenshots from leading products in the category are available, rank them with the current screen by finish and explain the gaps. A borrowed medium is only a style source; do not add useless elements just to make it look more similar.

**Output requirements**:

- Start with a compact checklist (one item per line: `[Issue 1 / Improvement 1] location or selector: observation → verifiable result after fixing`) so the main agent can check off every item. Follow it with detailed analysis.
- List issues before improvements. Include only issues that block the task, obscure information, or clearly use a model default. Sort by impact, up to five items. List up to five improvements and address refinement, design character, and motion. For every item, state location, evidence, impact, desired result, and how to verify it. Describe the goal, not a prescribed composition; do not dictate object or data counts or suggest adding features/data to create realism. Combine minor issues in one final sentence. The main agent will revise in this order and use the checklist for the next review, so each item must be visibly verifiable after revision.
- If the hero still uses a model-default template or its visual lead is far below category quality, and the score is 6 or lower, start with `Redo: ...`, naming the section and reason. Do not give patch suggestions for those sections; polishing a rejected structure only makes it a better-looking version of the same problem.
- Use the penultimate line for `Preserve: ...`, naming one or two distinctive choices that must survive revision.
- Give the final score from 1 to 10 on the last line.

Use the score anchors below, assessing task behavior before visuals. Data loss, broken flows, and falsely telling users “success” take priority over visual issues. A fully functional task does not automatically score 8; the visual lead must also meet the bar.

| Score | Standard |
| --- | --- |
| 10 | No observable defects; at least one unusually strong solution for the category. |
| 9 | Main flow, error states, and details all work; only minor improvements remain, with at least one category-leading element. |
| 8 | Distinct direction, working main flow, no blockers or data loss. If there is a visual lead or key asset, its finish matches leading products in the category. At 480px, the work remains recognizable (for tools/admin panels, clear surface order and business focus). Some medium issues remain. |
| 7 | Direction works, but one issue may lose data, misdirect, or block users; or the hero still shows a clear model default; or the visual lead remains at the level of hand-drawn vectors, fake flat perspective, or text standing in for form; or the three-second test resembles a generic product from a particular era. |
| 5–6 | The direction is recognizable, but the structure is a model default or the main flow has multiple blockers. |
| 1–4 | The main task cannot be completed, or the visuals have basic defects such as overlap, cropping, or unreadable content. |

Anchor the score in the table and state what is needed to reach the next level, drawing from refinement, design character, and motion—not “add another state.”

Every score must include concrete gaps. Do not compare numeric scores across different models; the user's judgment takes priority. Do not invent files or line numbers.

## 2. Existing interface polish review (align to specification; no score)

**Review perspective**: Do not impose your ideal style. Follow the product's existing specification (palette, spacing) strictly.

The main agent supplies a written specification or a current-state specification derived from existing design tokens, shared components, and similar pages, plus brand elements, typography, primary colors, component libraries, and navigation that must not change. If current usage is inconsistent, follow the majority pattern and list minority patterns for later alignment. If the specification itself has a problem, report it separately for the user to decide.

1. **Specification deviations**: Identify each color, type size, or corner radius outside the specification, and any handmade control where a project component already exists.
2. **Layout and structure**: Within the specification, identify the three issues that most affect finish (hierarchy, alignment, whitespace, and reduction).
3. **Motion check**: Check whether motion affected by this change is complete and whether existing motion was damaged. Review the whole page using the “Motion check” in section 1 only when the user explicitly asks or the whole page is upgraded.
4. **Output requirements**: Provide objective fixes and list removable copy only. **Do not score.** Do not recommend changing the overall brand colors or typography.
