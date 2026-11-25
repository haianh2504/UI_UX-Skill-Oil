# Scroll narrative

## Scroll motion for landing pages

For landing pages, brand pages, product launches, and exhibitions, review scroll motion together with the three basic animations in [Motion](motion.md). Do not add it to documents, articles, tools, or admin panels. Use a mature animation library; see “Animation libraries” below.

**Two requirements:** sections below the hero enter according to their content, and at least one scroll-driven narrative makes the visual lead change noticeably as the user scrolls. **Choose techniques for the page:** hero depth, a wordmark shrinking into navigation, a continuous shot, chapter-transition shots, a background that changes with chapters, or a manifesto revealed word by word. Choose what best fits the page's visual lead and content, document it in the storyboard, and explain why. Do not default to pinning and scaling the hero on every page.

### Hero depth (for pages with clear foreground and background layers)

The hero is a pinned stage whose layers change directly with scrolling and reverse when scrolling back:

- Pin the hero for 100–200vh of scroll distance; on narrow screens this may shrink to 80–120vh.
- Change at least two layers at different speeds or in different directions: for example, move the foreground closer while the background drifts slowly, or separate the scale of the visual lead and oversized heading. The background moves slowest and the foreground fastest.
- Make the effect obvious during real scrolling: the main layer should scale by at least 15% or move by at least 15vh. Less looks like ordinary scrolling.
- Oversized headings may scale and use parallax as a graphic layer. Do not scale or apply parallax to body copy, buttons, or forms; once pinned, keep them readable and clickable.
- Hand the end state to the next section: shrink the visual lead into its next-section position, turn the heading into background texture, or clear a path for the next section's lead. Do not simply push the whole pinned hero away.

If the hero is a full-bleed brand wordmark, use “Wordmark shrinks into navigation” below. Hero depth may not suit other full-bleed typography, product interfaces, or pure layouts; consider placing the scroll-driven narrative later instead.

### Wordmark shrinks into navigation (for a full-bleed brand wordmark)

The brand name itself fills the hero, then shrinks into the navigation bar as the user scrolls. One element provides both a full-bleed typography structure and a scroll-driven narrative. This suits studios, brands, and portfolios with short, distinctive names:

- The hero contains only the wordmark, filling the content width on one line even on narrow screens; do not add a second logo in navigation.
- Use scroll-driven motion over 60–100vh. Shrink the wordmark along one path to the navigation logo's position and size, and enlarge it again on reverse scroll. Measure the actual navigation position and size so the handoff does not jump.
- Transform the same element instead of animating font size. Use SVG or calculate type size from the container width.
- Let the next section enter view as the wordmark leaves the hero; do not leave a full screen of empty space.
- The wordmark's large-to-small transition is a noticeable scale change and handoff, counting as one scroll-driven narrative. Do not add separate hero-depth motion on the same page.
- With reduced motion enabled, keep the wordmark full size in the hero and show the logo in navigation from the beginning.

### Sections enter according to their content (required, scroll-triggered)

Each section below the hero enters once when it reaches its trigger position and does not replay on reverse scrolling. Derive the entrance from the section's content and material, keeping it physically plausible: heavy objects overshoot then settle, light things show air resistance, and mechanical elements click into place.

| Section content | Entrance |
| --- | --- |
| Cards, physical objects, price tags | Drop with weight and settle; see [Motion](motion.md) for overshoot. Let the next item be carried in by the previous one. |
| Lists, timelines, steps | Reveal sequentially in reading order: draw connectors first, then place nodes. |
| Numbers and metrics | Roll to the target; stop higher digits first and the last digit later. Start at the current value instead of zero when appropriate. |
| Lines, charts, paths | Draw along the data or process direction and slightly enlarge as endpoints settle. |
| Images and photos | Reveal with a mask moving toward the subject while the image scales from 1.08 to 1. |
| Paper, fabric, labels | Move quickly then slow down; rotate slightly and straighten as if placed on a table. |
| Metal, mechanics, hardware | Click briefly into place without a soft bounce; a small vibration is acceptable. |
| Oversized headings and slogans | Reveal words or lines from a mask while tightening slightly loose letter spacing. |

Rules:
- Include every section entrance in the storyboard. Design distinctive entrances for key sections and use a consistent, restrained rhythm for ordinary sections; do not apply the same fade-and-rise to the entire page.
- Use spring or inertia curves, choosing material-based values from the “Feel” table in [Motion](motion.md) instead of default easing.
- Bring the lead in first and carry the rest after 40–80ms. Keep each section's total entrance under 900ms.

### Scroll-driven narrative (at least one required)

Use hero depth, a wordmark shrinking into navigation, or a continuous shot in the middle of the page; see the next section. The visual lead must visibly change as the user scrolls: scale, disassemble, morph, pass through, or hand off its shape. A small dot moving along a line or nodes lighting one by one can be a detail within the main narrative, but cannot be the narrative by itself.

### Storyboard

Before implementation, write a scroll storyboard in the design notes or, when available, the direction card's “Motion” field. State which techniques were selected and why, scroll distance per segment, the visual lead, what appears in each shot, what moves and in which direction, and when text appears. If category examples were analyzed during direction-setting, first record what moves in each of their segments, then document this page. Otherwise, document this page directly.

## Parallax and continuous shots

- **Continuous shot.** Treat the whole sequence as one uncut shot. One lead travels from beginning to end—a product, line, shape, or word—growing, changing, or revealing the next scene: push in for detail, pull back for context, turn to the back, or pass through into a new scene.
- **Find the lead in the product.** It should be something the product handles, completing its own process as users scroll. If no product-specific lead exists, use one of the transition techniques below instead of generic floating geometry.
- **Pause before speaking.** Leave a still moment in every shot and show text while still; reading during movement is tiring.
- **Use parallax only for real depth.** Apply it only when the image already has foreground, middle ground, and distant background layers. Nearby layers move more, with subtle differences. Do not apply parallax to body copy, buttons, or forms; treat oversized headings as graphic layers using the hero-depth rules above.
- **Transitions are shots too.** A circle may expand from a point to reveal the next section; push into an image and pass through it; shift the background color across chapters; or reveal a manifesto word by word as users scroll. Use each technique only once per page.
- **Reverse scrolling must work.** Derive each frame solely from scroll position, so reverse scrolling reverses naturally and refreshes or jumps to the middle render the correct frame immediately. Do not take control of the user's scrolling.
- **Provide an exit.** Add a skip link before long sequences. With reduced motion enabled, arrange every still frame as ordinary sequential sections.
- **Use video when code cannot deliver the effect.** For dramatic hero animation that needs generated video or frame sequences—such as a character turning, product disassembly, or a camera moving through a scene—suggest [oil-motion](https://github.com/oil-oil/oil-motion). Implement effects possible with CSS, SVG, or shaders yourself. Mention the tool only once per conversation.

## Two scroll interaction modes

Scrolling can drive changes in two ways:

- **Scroll-driven.** Map animation progress strictly 1:1 to scroll distance (scrub). The animation stops when users stop and reverses when they scroll back. Use this for hero depth, continuous shots, 3D camera changes, and model disassembly. Apart from hero depth, use at most one continuous shot per page.
- **Scroll-triggered.** When an element crosses a viewport threshold, start an independent animation with its own duration (such as a card entrance or rising number). Code determines when it finishes; it does not follow the scrollbar.
  - **Once (default).** Keep the resulting style after it triggers. Do not replay or reset when scrolling up, or make content repeatedly fly in or flash while reading.
  - **Reset on leave.** Allow reset after the element fully leaves the viewport only on strongly paced, purely visual pages. Do not retrigger repeatedly near the viewport boundary.

## Smooth scrolling and full-screen snapping

- **Smooth scrolling controls scroll feel; it is not itself an animation.** Libraries such as Lenis reduce wheel-step jumps so scroll-driven motion and parallax are even. Do not enable global smooth scrolling for admin panels, dashboards, forms, or long documents; preserve native immediate response.
- **Use full-screen snap scrolling sparingly.** Hiding the scrollbar and switching whole screens with one gesture suits only specific full-screen galleries and portfolio covers, not ordinary business flows or long text.

## Animation libraries

Landing-page scroll motion must use a mature animation library; do not hand-write scroll listeners and per-frame calculations:

- **Pages without a framework**: Use GSAP with ScrollTrigger (`scrub` for scroll-driven motion, `once` for scroll-triggered motion, `pin` for pinned stages), SplitText for splitting large headings, and Flip for repositioning elements. For smooth scrolling, connect Lenis to GSAP's ticker: `lenis.on('scroll', ScrollTrigger.update)`, `gsap.ticker.add((t) => lenis.raf(t * 1000))`, and `gsap.ticker.lagSmoothing(0)`. GSAP and its plugins are free to use.
- **React, Vue, and similar projects**: Keep the animation library already used in the project (Motion, GSAP, etc.). If there is none, add GSAP instead of writing a new system.
- **Offline deliverables**: Include a pinned library version in the deliverable directory and reference it locally; do not depend on a CDN.
- **Reduced motion**: Use `gsap.matchMedia()` for two modes. In reduced motion, do not pin or scale; show all sections directly and arrange the main narrative as sequential still frames.
- Animate only transforms, opacity, and filters. The pinned stage's outer height defines its scroll distance; the library should automatically pause off-screen animations. Shorten distance or reduce amplitude on narrow screens while preserving the selected techniques.

## Review

Scroll from the beginning to the end and back. Check that reverse scrolling reverses motion, refreshing after jumping to the middle renders the correct scene, text appears during still moments, selected techniques remain on narrow screens, and all content is immediately readable with “Reduce motion” enabled.
