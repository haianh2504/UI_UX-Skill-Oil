# Layout and viewport

## Accurate recreation

Record the reference viewport or known pixel dimensions, the full extent of the image, and which areas remain fixed. Image pixel dimensions are not the same as viewport dimensions; for example, divide a 2x image by two. If the dimensions are unknown, state your assumptions.

Match the main regions' column proportions, alignment axes, palette, and type-size relationships. Establish the overall composition, tone, and typographic hierarchy before working on borders, shadows, and details. Do not invent a new visual direction during a recreation task.

Reference images, especially full-page images and design sketches, often compress vertical whitespace between sections. Small text may also contain garbled pseudo-text or placeholders. When implementing real code, **do not trace vertical pixel coordinates one-to-one**. Let long-page sections breathe with natural vertical padding (for example, desktop sections using `padding-block: clamp(88px, 9vw, 136px)`), remove decorative outer window frames from workbenches, and keep comfortable card padding. Rewrite copy in fluent, user-facing product language while preserving its type hierarchy and rhythm; remove garbled pseudo-text and awkward placeholders. After each revision, inspect a real viewport screenshot against the reference for composition and details. Do not use the screenshot tool's `--compare` pixel-grid diff; cover narrow screens and necessary interaction states.

## Responsive behavior and verification focus

Use the product's supported devices as the scope. If the task specifies one device or a fixed viewport, verify only that scope. Otherwise, operate the primary viewport through the main outcome, then inspect the key state at a representative viewport on the other device. Read the body copy and confirm that the primary action is visible and clickable. Run the same flow on both only when both devices must support it; do not repeat the full flow by default. Check text, overflow, and occlusion. Fix issues at the original viewport and recheck instead of adding screenshots in place of a fix.

Add one most complex or riskiest state: choose from the longest content, empty content, error and recovery, or states affected by this change. Select the one most likely to break reading or the primary action. If it is already covered by a representative state, do not gather duplicate evidence. Unless the task or a specialized specification requires it, do not expand into a full language × page × state matrix. If a language, page, or state can change layout or operation results, include only its highest-risk case in supplemental verification.

Check typical widths explicitly supported by the project. Add the corresponding viewport or sequence of operations below only when that risk exists; stop expanding after it passes:

- **Canvas / gestures**: Draw, drag, or touch once. Check that the canvas is not blank, coordinates track the pointer, and gestures do not accidentally lock page scrolling.
- **Complex multi-column layouts**: On a narrow screen, check the rearranged reading and action order and confirm each column remains readable and scrollable.
- **Dialogs / virtual keyboard**: On mobile, focus an input and open the keyboard. Check focus, dismissal, and whether the primary action stays visible and clickable. Also check viewport-height changes and safe areas; the keyboard or a fixed bar must not cover the primary action.
- **Multi-screen apps**: Follow the main navigation across at least two screens and back. Check the current location, restored state, and availability of the primary action.
- **Nested scrolling**: Scroll the page and the inner container separately. Confirm scrolling occurs in the intended area without duplicate scrollbars or lockups.
- **Special viewports**: Add a viewport only when a user-specified size, orientation change, safe area, zoom, or dynamic height affects the result. Reading and action order must remain clear after zooming or reflow.
