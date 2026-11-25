# Motion

## Contents

- [Start with three animations per interface](#start-with-three-animations-per-interface)
- [Feel](#feel)
- [Echoes: connect the motions](#echoes-connect-the-motions)
- [Interface transitions](#interface-transitions)
- [Duration and amplitude](#duration-and-amplitude)
- [Make invisible results visible](#make-invisible-results-visible)
- [Experience and performance](#experience-and-performance)
- [Review motion](#review-motion)
- [Web implementation notes](#web-implementation-notes)

## Start with three animations per interface

An entirely static interface feels like a screenshot: presses get no response, transitions have no origin, and users have to guess what happened. For a new interface or one with a changed flow, implement these three animations first:

1. **Primary-action feedback.** Respond immediately to a press and show an outcome on completion: a button depresses and springs back, a checkmark is drawn, or a number rolls to its new value.
2. **An origin for one state transition.** When selecting, expanding, changing views, or adding/removing list items, show where the content came from and where it goes; see “Interface transitions” below.
3. **One entrance on first visit.** Bring in the visual lead first, followed by other elements in reading order. Play it only on first entry.

Every additional animation must provide feedback, guidance, continuity, or brand expression. Scroll-triggered fades, parallax, cursor-following effects, and decorative loops can easily become distractions.

| Purpose | Suitable approach |
| --- | --- |
| Press, focus, expand, or ordinary state change | Use browser-native transitions or a small transition already built into the component. |
| Switching views or moving elements | Use a shared-element transition; see “Interface transitions.” |
| Dragging, gestures, position/size changes, or coordinated elements | Use a mature animation library already in the project. |
| Distinctive brand visuals, materials, or complex physics | Choose images, 3D, shaders, or pre-rendered video as appropriate. See [Media](media.md) for when to use real-time 3D. |
| A narrative controlled by pointer, touch, or scrolling | Tie animation progress directly to input, supporting reverse scrolling and rapid interaction; see [Scroll narrative](scroll-narrative.md). |

Use coded animation when interface states need precise control. Generated video can work when the visual changes are predetermined. Do not use video for real-time data or controls users need to operate.

## Feel

Derive motion feel from the direction's materials and tone. Name and tune it as “action + physical object” using spring stiffness/damping:

| Action | Physical reference | Stiffness / damping | Suitable for |
| --- | --- | --- | --- |
| Click | Magnet latch, clasp, toggle switch | 350–400 / 10–15 | Buttons, toggles, dropdowns |
| Glide in | Pneumatic door closer, damped drawer | 250–300 / 20–25 | Bottom sheets, drawers, folding |
| Flow | Pouring honey, spreading mist | 150–200 / 30–40 | Page transitions, visual-lead entrance |
| Drop | Hammer strike, heavy object on a table | 400–500 / 5–10 | Selection confirmation, completion feedback |
| Rebound | Rubber ball, trampoline | 300 / 8 | Celebration, children's experiences, games |
| Float | Helium balloon, drifting fluff | 100 / 25 | Meditation, dreamlike scenes, idle loops |

Heavy materials (stone, metal, ceramic) suit clicking and dropping; light materials (paper, cloth, mist) suit floating and flowing. Use short motions for frequent actions and longer ones only for rare brand moments. A lively, rough direction may use hard cuts, 80–150ms linear jumps, or stepped frames as intentional brand expression. The only thing to avoid is an unconsidered default easing.

Scale overshoot to area. Large elements such as pages and panels should overshoot no more than 1–2%, or the whole screen will wobble. Small items such as badges and checkmarks may overshoot by 10–20% for a springy feel. Use the low-damping values in the table only for small objects.

On the web, a spring can be expressed as an easing curve: numerically integrate displacement using stiffness and damping, write 20–30 samples into `linear()`, and set duration to the point where displacement stays within 0.5% of its final value. Fall back to a similar `cubic-bezier` in unsupported browsers.

## Echoes: connect the motions

Let a change caused by one action travel along a connected path; the end of one motion is the start of the next. Do not animate buttons, panels, and numbers independently.

- **Start where the user acts.** On “Add to bag,” shrink the item into a point that flies into the bag and bump the count. When deleting a row, collapse it toward the delete button and let the row below move up.
- **Move everything in one direction for one transition.** If a card slides left, its heading, number, and background should shift left too; if a number rolls up, progress should rise with it. Mixed directions look like unrelated animations.
- **Move the lead first and carry the rest along.** Let affected elements follow 40–80ms later with smaller movement, as if pulled by the lead. Starting everything at once with equal amplitude looks like a single flash.
- **Pass shapes between states.** Let an element in one state become an element in the next: a button expands into a panel, a search icon stretches into an input, or a play icon becomes pause. Users should recognize it as the same object.
- **Make the motion and visual share a material.** Derive weight, pauses, and rebound from the chosen direction. If there is a direction card, use its creative engine and control language.

### Find details in the product

An inventive detail uses one animation to express something unique to the product; it is not an excuse to add more effects. State it in one sentence: what object in this product changes in a unique way because of which user action?

If there is no such action, refine the three basic animations instead of inventing one. Use at most one or two inventive moments per page; keep other motion quiet and brief.

## Interface transitions

**Continuity.** The item users click becomes the lead on the next screen. When opening details from a list, expand the selected item into the detail view and fade out the others. On return, shrink it back into place and restore the original scroll position. If the origin is outside the viewport, scroll it into view before shrinking back.

**Consistent direction.** The next item enters from the right and the previous one from the left. Opening and closing reverse one another. A side panel enters and exits from its own side. Arbitrary animation directions are more confusing than no animation.

**Do not crossfade when only shape changes.** When changing a viewport, filter, expanding details, or zooming, the content is the same object with a different size or position. Morph the frame directly and show the new state immediately. Crossfading overlays differently scaled old and new views, creating ghosts. Fade only when the content itself changes.

**Handle leaving, entering, and remaining items separately.** Fade out removed items, fade in new ones, and move retained items to their new positions. Applying the same fade to all three makes the list flash.

**Use one moving indicator for selection.** For segmented controls, tabs, and selected list items, move one shared background to the new position instead of turning the old one off and the new one on. Transition width too when option widths differ. On first render, resize, and font load, place it directly without growing it from zero width.

**Prepare the destination first.** Preload or render destination content such as images or embedded pages, or the animation may pause on a blank screen. Keep views that users switch between rendered in the page; move them without reloading. Fade in content after it loads rather than flashing a white background first.

**Exit faster than entry.** Make exit duration about 60–70% of entry, using an accelerating curve; use a decelerating curve or spring for entry.

**Give feedback at the ends.** When already at the first or last item, nudge 10–15px and back instead of doing nothing.

### Tradeoffs for stable full-page transitions

Full-page navigation differs from component transitions: the old page must unmount and the new page must mount. Choose among three types based on stability and implementation effort:

- **Curtain / wipe.** Move a solid color, texture, or geometric shape across the whole screen or use it to cover the screen. Unmount the old page and mount the new one while covered. This is the simplest and most stable option, suitable for most pages whose structures are unrelated.
- **Overlap.** Keep both pages on screen, offset or push them against each other, or fade them in layers. It feels continuous, but both DOM trees must coexist, so manage layering and memory.
- **Shared element.** Morph one key element continuously between pages, such as a thumbnail expanding into the detail page's hero image. It looks smooth but is most fragile: rapid double clicks, interruptions, back navigation, or viewport changes can cause misalignment and flicker. Provide a fallback that immediately shows the correct state.

An initial splash screen may show a short narrative or progress while large files load. For in-site navigation, use the full-page transition durations below and do not block users from viewing content.

## Duration and amplitude

| Element | Duration | Guidance |
| --- | --- | --- |
| Press, toggle, selection indicator | 150–300ms | Press to 0.96–0.98 scale and apply the action immediately (about 80ms); spring back on release. |
| Dropdown, popover, notice | 180–250ms | Expand from the trigger's direction and start around 0.96 scale, not zero. |
| Panel, drawer, sidebar | 250–400ms | Scale duration with movement distance; farther means longer. |
| Full-page or view transition | 350–500ms | More than 500ms feels like waiting. |
| Staggered first-entry elements | 40–80ms between items | Keep total duration under 600ms. Play only on first entry; do not replay on rerender or state restoration. |

This table covers interface interactions. For games and raffles, see [Play](play.md) for performance duration.

On hover, lift by 2–4px and deepen the shadow. Hover movement beyond 20px feels frivolous.

## Make invisible results visible

When a click has an invisible side effect, such as copying to the clipboard, saving in the background, or sending, show a temporary notice that states the result, such as “Copied: …” rather than merely “Success.” A small pop can mark confirmation, selection, or completion, but play it only on the first state change; repeated clicks should not replay it.

## Experience and performance

Reuse the project's existing motion rhythm and component capabilities. Frequent actions need immediate feedback; animation must not slow down the task itself.

Animations must be interruptible. During rapid successive actions, the next animation continues from the current position instead of jumping back to the start. CSS transitions resume from the current value and suit frequent toggles; keyframe animations replay from the beginning and suit one-time entrances. Update business state immediately without waiting for animation completion.

For continuously playing web animations, prefer transforms and opacity and transition only the properties that change. Small indicators may transition width and height directly. Code executed each frame needs clear stop and cleanup conditions; do not alternate layout reads and writes. Stop when elements leave the viewport or have nothing to do. Pages are often not interactive during full-page transitions, so keep them short.

For significant movement, scaling, or scroll effects, support users who enable “Reduce motion”: show every state immediately without removing content. Essential information and primary actions must not wait for autoplay, sound, or animation to finish.

## Review motion

Operate once at normal speed, reverse the action, and repeat it rapidly several times. Check for ghosts, jumps, sudden appearances, elements coming from strange positions, or stuck intermediate states. With “Reduce motion” enabled, content must be readable immediately. Report frame rates or performance improvements only when measured.

## Web implementation notes

- Native browser view transitions suit a single object moving between positions: give its elements in the before and after states the same transition name, unique at that moment.
- For transitions that change shape only, hide the old snapshot and show the new state directly to avoid ghosts.
- Transition pseudo-elements support only a few pseudo-classes, such as `:only-child`; adding `:not(...)` can invalidate the whole rule. To vary rules by context, switch an attribute on the root element.
- Embedded pages and images are snapshotted during transitions. Starting before the destination loads can end on a blank screen.
- Do not layer CSS `transform` keyframes on SVG nodes positioned with the `transform` attribute (such as `<g transform="translate(...)">`), because CSS overrides the coordinates. Instead, wrap with another `<g>`, use independent CSS `translate`/`scale` properties, or transition opacity only.
