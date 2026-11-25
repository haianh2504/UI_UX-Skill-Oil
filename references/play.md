# Play and tactile controls

Mini-games, raffles, capsule toys, timed progression, and tactile controls such as dials, levers, and joysticks make the process itself part of the product: users watch a wheel slow down, a coin get pushed, or a toy nearly slip. Read this file first for these interfaces; all other rules still apply.

## Inventory unique objects and states first

Fill in the object/state table before choosing references, developing concepts, or sketching grayscale structure. Listing only pages, buttons, and generic assets is not enough:

| Unique object | How the user recognizes it | How the primary action changes it | Required states | Visible feedback for each state | Asset and rendering cost |
| --- | --- | --- | --- | --- | --- |

Objects include what users actually control, generate, consume, and settle in the game. List states in the core loop: start, ready, input/animation, locked, settled, failure, and recovery. Remove states the game does not have and add its actual unique states. Every object and state must be visually distinguishable; do not reuse one static image with different labels as a substitute.

Then write the core loop as `primary action → unique object changes → visible feedback → next action or settlement`, marking the one visual lead and one primary action on every screen. State the input method and feedback location for the primary viewport. Describe touch and pointer separately only when they truly differ; do not duplicate equivalent instructions. If objects/states are missing, the loop cannot complete, or input/feedback is not operable, return to inventory instead of moving to asset production or grayscale structure.

## The process is the gameplay

- Animations may take longer than ordinary interface transitions. For example, three reels may stop in sequence over about two seconds; do not shorten them based on a blanket “over 500ms makes users wait” rule.
- Persist a charge or result before showing it: refresh must not lose it, charge twice, or settle a reward more than once. Choose the persistence moment for the gameplay.
- State which actions are locked during an animation; repeated presses must not cause duplicate charges.
- Dials and levers should track from the initial press. Count an action only after it passes the activation threshold; releasing before that must not charge.
- With reduced motion enabled, calculate the same game result and show it immediately; do not stop gameplay itself.
- Use a sequence image to inspect states and changes. Validate normal-speed feel by direct operation: is deceleration continuous, is the stop abrupt, and where does the reward move? Use recordings only under the conditions in [Tools](tools.md); a sequence image alone does not verify feel.

## Assets and rendering

- After completing the object/state table, turn required assets into an asset list. Characters, collectibles, props, symbols, and material textures are visual leads for these interfaces; generate them by default. Hand-written SVG/CSS is for interface icons and simple shapes. Drawing characters and props with them looks like an icon set. See “Cohesive asset sets” in [Media](media.md); choose asset sources in the order listed there. If none can be generated, deliver an asset brief as described there instead of passing off hand-drawn shapes as finished assets.
- When the fun depends on space and physics, render the scene in real-time 3D—for example, stacking, collisions, pushing, swinging, transparency, or metal materials. Use generated images as textures and sprites; see “Real-time 3D” in [Media](media.md). Cohesive generated images are usually better for natural changes such as tree growth or weather.
- Inspect assets again after placing them in the scene: lighting should match, contact shadows should be present, and sides, backs, or falling objects should not reveal flat cutout edges. A generated image is not automatically credible in context.
