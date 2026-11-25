# Design direction

Read this file only when the main entry, current task, or domain workflow explicitly requires it. Once a direction is set, work only on affected parts. If the domain provides an alternative deliverable, follow that path instead of reintroducing prerequisites from this file.

## Contents

- [Identify the category and analyze exemplars](#identify-the-category-and-analyze-exemplars) (separate product references from interaction references)
- [Reduce and define the visual lead and primary action](#reduce-and-define-the-visual-lead-and-primary-action)
- [Set the tone before seeking differentiation](#set-the-tone-before-seeking-differentiation) (including [Translate vague terms](#translate-vague-terms))
- [Generate directions from a creative engine](#generate-directions-from-a-creative-engine) (including [Independent concept generation and review](#independent-concept-generation-and-review))
- [Set the colors](#set-the-colors)
- [Define the hero and workspace structure](#define-the-hero-and-workspace-structure) ([persuasive-page structures](direction-persuasion.md))
- [Direction card](#direction-card)
- [Test for differentiation](#test-for-differentiation)
- [North star and visual echoes](#north-star-and-visual-echoes)
- [Create a memorable moment](#create-a-memorable-moment)
- [Turn references into design decisions](#turn-references-into-design-decisions)
- [Mockups, choices, and taste](#mockups-choices-and-taste)

The goal is “what the best team in this category would make, with a distinct identity for this product.” Merely differing from the model's default is not enough. A premium feel comes from a complete and detailed visual language, not an unusual subject.

Derive each direction's subject, materials, setting, typography, and colors from the product's content, audience, and context of use. If an idea resembles a trendy, overused style, explain why it fits this product or choose another direction.

## Identify the category and analyze exemplars

First record the product facts: users, brand, tasks, real content and objects, context of use, devices, available assets, technical conditions, and delivery constraints. Specify the primary viewport and supported range; if the user did not specify one, choose it based on the main use case. Mark unknowns as unknown rather than treating reference-product content as facts about this product. Then identify the category and study how leading products establish the structure and quality users expect. Later tone and concepts may depart from this baseline only with a product-specific reason.

Choose and record product references and interaction references separately. They may come from the same product or different products, but do not combine their evidence into a vague impression such as “clean and easy to use.” Follow four steps:

1. **Name the category and product references.** State the category, then choose two or three products with distinctive styles; they need not be the most famous. Product references show what appears in the hero, how content is organized, and how visual identity is established.
2. **Get real screenshots and analyze the product references.** Use the host browser or search to capture the hero and key content. Save them in the task directory and analyze the images instead of relying on memory. If a page fails to load or returns 404, try another address once; if it still fails, choose another product. Real screenshots from two products are enough. List 6–10 visible traits, each explaining what it looks like and why it may be used: content hierarchy, hero structure, typography, color, icons/assets, copy tone, and the context they serve. “Clean, whitespace, one accent color” is not specific enough; analyze another product. If screenshots truly cannot be obtained, mark “not viewed; based on memory” in the direction card's “Product references and tradeoffs” and mark typography, color, and visual lead as unverified.
3. **Analyze interaction references separately.** Choose a product with a mature version of the key action. Capture real screens or a recording from entry to outcome, and record `trigger → object change → feedback → next state` and the relevant task states. Note control shape and feel only when they serve this path. Do not infer interactions absent from the product reference based on its visual style. If real evidence is unavailable, state that in “Interaction references and tradeoffs” and mark the core interaction as unverified.
4. **Decide separately what to keep and change.** Compare each reference element with this product's audience, content, task, and context. Keep elements supported by the same rationale; replace those that are not. Record product decisions under “Product references and tradeoffs” and interaction/state decisions under “Interaction references and tradeoffs”; neither replaces the other.

Distinguish three things during analysis:

- **Baseline**: A structure users already expect, such as artwork first with filters at the top in a gallery, or a cart at the upper right in a store. Keep it so users do not have to relearn it.
- **Convention**: A default layout used throughout the category. Break at least one convention in each direction round; see “Test for differentiation.”
- **Lookalike**: Typography, colors, visual lead, and icons all match an exemplar with only the name changed. No direction may do this.

## Reduce and define the visual lead and primary action

After analyzing references, write two statements for the hero and each key state: **what is the single visual lead, and what is the single primary action?** Remove or demote repeated explanations, secondary actions with equal weight, and decoration that does not support the task. Do not remove object names, decision criteria, current state, or the primary action as “extra content.” If other actions remain, explain how they are demoted, then write `primary action → visual lead or object changes → state feedback` to confirm the action has a visible outcome.

## Set the tone before seeking differentiation

Derive tone from the product's subject, audience, brand voice, and context of use. Describe it with five scales and state the evidence for each:

| Scale | Ends | What to inspect in the visual |
| --- | --- | --- |
| Energy | Quiet ↔ lively | Saturation, contrast, and whether elements collide |
| Finish | Rough ↔ refined | Edge treatment, grain/noise, and alignment precision |
| Density | Sparse ↔ dense | Whitespace, layering, and grid discipline |
| Weight | Light ↔ heavy | Font weight, color-block area, and shadow hardness |
| Seriousness | Playful ↔ formal | Corner radius, illustration style, and motion amplitude |

Write the choices as `what this product is → which end of each scale it uses`, supported by its audience, content, and context. Any combination of ends can work; the failure is an unsupported default:

- The evidence points to something lively and rough, but the result uses beige cards, soft shadows, and generous whitespace. This common failure smooths the design back into the model's default “quiet luxury.”
- Conversely, adding grain, torn-paper edges, and thick borders to a product that should be quiet just to make it seem interesting.

When evidence establishes the tone, keep every candidate within that tone and differentiate them through composition, color identity, and visual lead. Do not add a quiet, minimal fallback for “balance.” Distribute candidates across different tones only when the evidence is genuinely ambiguous.

### Translate vague terms

Words such as “premium,” “refined,” “restrained,” “epic,” “literary,” and “simple” are not design rationales. When the user or you uses one, translate it into an observable decision:

| Vague term | Translate into |
| --- | --- |
| Premium | Specify what kind of premium, then define type contrast, separators, spacing scale, and number of hues. Saying only “premium” decides nothing. |
| Refined | Define tolerances: letter spacing, pixel grid alignment, maximum shadow levels, and maximum number of hues. |
| Restrained | Set a saturation budget (for example, accent color covers at most 10% of the visual), maximum motion amplitude, and maximum number of hues. |
| Epic | Define scale: display type size, visual-lead area, and light/dark contrast. |
| Literary | Specify typeface character, line length, line height, and color. |
| Rough | State which techniques to use and to what degree, such as offset in pixels or rotation in degrees. |
| Simple | Define the density level and what to remove, with reasons. Simplicity is an outcome, not an instruction. |

Remove any term from the rationale if it cannot be translated into an observable decision.

Translate vague terms about motion and interaction into concrete patterns too:

| Vague motion term | Translate into |
| --- | --- |
| “Make it move while scrolling” | Decide whether scrolling triggers or drives the motion; see “Two scroll interaction modes” in [Scroll narrative](scroll-narrative.md). If unspecified, treat it as one-way and one-time. |
| “Make page transitions smoother” | Choose a transition: masking, overlap, or shared element. See “Tradeoffs for stable full-page transitions” in [Motion](motion.md) for tradeoffs and duration. |
| “Give the background depth” | Use **layered parallax**: specify relative speeds and which layers remain fixed. See “Parallax and continuous shots” in [Scroll narrative](scroll-narrative.md). |
| “Make the hero impactful” | Choose a single visual lead (large typography, a physical object, core 3D, or video) without piling on secondary decoration. See “Duration and amplitude” in [Motion](motion.md) for entrance timing. |

## Generate directions from a creative engine

When the main agent needs to create a new concept, use the independent concept workflow below. Do not restart when the user has already provided a complete concept. If the entry specifies a specialized concept task, use its deliverables instead of delegating another general-purpose concept agent; the main agent still selects and arranges an independent review.

### Independent concept generation and review

1. **The main agent prepares only a fact pack.** Include product facts, user and brand constraints, the visual lead and primary action, interaction baselines that must remain, and asset, technical, and device constraints. Do not include directions or stylistic preferences the main agent has already considered.
2. **A fresh sub-agent develops concepts.** Assign at least one sub-agent with no history on this task; when parallel work is available, assign multiple agents different fact angles. Provide only the fact pack, not exemplar screenshots, the main agent's ideas, or other agents' results. Collect at least three candidates. Each must return a one-sentence concept, how the core action works, the visual lead and key assets, one memorable moment, and asset/technical dependencies. At least one candidate must grow directly from an object or action unique to this product, not from an exemplar.
3. **The main agent selects.** Choose the number of external directions defined by task routing: one by default, multiple only for explicit exploration. The requirement for at least three internal candidates still applies. Do not predetermine an answer and ask agents to endorse it; do not accept repeated concepts with only wording changes. Choose a creative engine for each selected concept, create direction cards, then pass the fit and feasibility gates in “Test for differentiation.”
4. **A different fresh reviewer rejects or approves.** The reviewer cannot be a concept agent. Provide only the fact pack, user constraints, and selected direction cards, not the main agent's recommendation. For each card, record “approve / return + reason.” Check audience, brand and task fit, core interaction, asset and technical cost, device constraints, and all six differentiation criteria. Return the whole set if every direction merely re-skins the same exemplar or includes a token option. After revisions, ask the same reviewer to recheck; share with the user or build the hero only when every direction passes. Do not disregard returned feedback. This step reviews concepts, direction cards, and grayscale layouts only; it does not score visual polish or replace a review of real screens.

If the host cannot assign sub-agents, the main agent completes the same inputs and deliverables itself and marks “concepts not independently generated or reviewed” in the design notes. Apply the fit and feasibility gates, but do not claim an independent review.

### Turn a concept into a creative engine

Start each direction from a concrete creative engine rather than an adjective; different directions should preferably use different engines. Derive the engine from evidence about the product: its audience, content, context of use, and existing brand assets.

- **Material × setting**: Place one material in a specific setting. Derive lighting, depth, edge treatment, and motion damping from it.
- **A specific scene**: Set a scene with a time, place, and lighting. Derive texture and motion speed from its light, sound, materials, and rhythm. This suits mood-focused tools.
- **Character archetype**: Give the product a specific personality and let it shape typography and motion.
- **A design movement or cultural visual language**: Choose a movement or visual tradition genuinely connected to the product's subject, audience, or region. Borrow its visual grammar, not its motifs.
- **A complete expressive form from another field**: Borrow how another field's medium or object communicates. Use only one or two of its most recognizable techniques while keeping the page in its original genre; copying every part of the medium becomes prop clutter.
- **Break a specific convention**: Change proportions, reading order, or interaction structure while keeping the result readable, learnable, complete, and usable on the target device. Do not use glaring color or uncontrolled composition as the engine.

The engine determines structure, feel, texture, and motion. Choose color separately in the next section.

## Set the colors

The product's own brand assets, physical objects, and content are the first sources for color. If the visual lead is the product itself, take the main color directly from it. When there is no existing color, do not use the inherent color of a material or setting from the creative engine as the main color: metaphors such as brass, wood grain, or a darkroom can push different products into the same palette. Set colors in three steps:

1. Write two shared lines for all directions: the category's most familiar default palette (including background and accent colors), and the hues/lightness used by each analyzed exemplar.
2. Give each direction a distinct hue/lightness palette, or an intentional black-and-white scheme. State in one sentence which product evidence informed it: content, audience, or brand assets. Avoid the analyzed exemplars' palettes; at least one direction must depart from the category default.
3. Specify at least three layers: background, primary accent, and derived selected, outline, and disabled colors.

Black, white, and gray with one accent—or even no color—is a complete color identity. In that case, let content provide color: product screenshots, user photos, or an artwork. Do not distinguish directions only by lightness. A common failure is “one bright, one dark, one warm.” Each direction needs its own hue family or material character; lightness is only an outcome.

## Define the hero and workspace structure

Once the visual lead, primary action, concept, and key asset sources are set, sketch the grayscale structure before implementing a detailed hero. Sketch only the primary viewport for each direction, using grayscale blocks, necessary text, and action markers. Show content hierarchy, object placement, state feedback, and reading order. Give the visual lead the greatest weight; place the primary action next to or immediately after it, and demote other actions. If the key action changes state, include before-and-after sketches. Add a grayscale sketch for the other device only if its layout or input changes; otherwise verify it after implementation rather than creating two concept-stage solutions.

If the visual lead, primary action, or state change is unclear in grayscale, reconsider their hierarchy. If structures are identical, rewrite the structure instead of relying on typography, color, or imagery to distinguish them. Except for headings already defined by the concept, write copy after the structure and adapt it to the layout. Choose a structure by page type:

- **Pages that invite visitors to hear an idea, see artwork, or be persuaded** (landing pages, brand pages, product launches, exhibitions):
  Choose one of eight hero structures and move beyond the default two-column template. See [Hero structures for persuasive pages](direction-persuasion.md).
- **Pages for browsing, choosing, or managing objects** (galleries, stores, feeds, documents, portfolios, tools, and admin panels):
  Make the first row of content or the workspace itself the hero. Combine the heading, current scope, status, and global filters into a compact top bar. Show the first row of content completely in the hero; do not add a hero slogan or explanatory paragraph. On a desktop workbench with multiple modules, show the primary data, rationale, and next action together in the primary viewport. Keep the core module and first rows of the main table visible. Show each number only once, and keep summaries consistent with details. Reveal full details and logs when an object is selected; do not fill desktop with nested small cards and colored labels.
- **When both types appear** (for example, a promotional banner above a store homepage), prioritize what users visit to do most often. A banner may remain, but it must not push the first row of content below the fold.

## Direction card

Create a direction card for each option and fill it with concrete choices, not adjectives. When explicitly exploring and building multiple heroes, share tone, product references/tradeoffs, and interaction references/tradeoffs across the directions (fill tone separately if candidates span different tones). First fill in the north star, visual lead and primary action, creative engine, hero structure, typography, color, visual lead, icons, control language, core interaction, memorable moment, and assets/technology. Complete the remaining fields after selecting a direction and before building the full page. When deriving layout variants, rewrite only the hero structure, page structure, and visual lead:

| Field | Required detail |
| --- | --- |
| North star | One decision-guiding intent: the first impression and what the page revolves around. |
| Visual lead and primary action | The single visual lead and action in the hero, the visible result after the action, and how other actions are demoted. |
| Tone | Values for all five scales and the evidence for each. |
| Product references and tradeoffs | Category, reference sources, and path to real screenshots (write “not viewed; based on memory” if they were not seen). State what to keep or change in content, structure, and visual identity, and why. |
| Interaction references and tradeoffs | Core interaction reference and path to screenshots or recordings. Record what is borrowed as `trigger → object change → feedback → next state` and how key states are adapted. Mark missing real evidence. |
| Creative engine | Which engine, what it is specifically, and what product evidence it comes from. |
| Hero structure | First state what users come to see. For content pages, state how many objects appear and how many rows the header uses; for persuasive pages, choose a structure from the table. Attach a grayscale wireframe for the primary viewport showing each block, its area, reading order, primary action, and state feedback. |
| Page structure | How the page is organized below the hero, such as immersive single-column scrolling or three columns for navigation, content, and details. |
| Section treatments | What each major section below the hero (product example, features, pricing, privacy, ending, etc.) becomes in this direction. Derive its treatment from the creative engine instead of recoloring the same module. |
| Typography | Specific typefaces, weights, and scale relationships for display type, body copy, and numbers. |
| Color | Follow “Set the colors”: hex values and uses for at least three layers, plus a sentence on what product evidence informed them. |
| Visual lead | The image or graphic that carries emotion and recognition, and whether it is reused, generated, or built through layout. |
| Icons | Which set, stroke weight, and endpoints to use—or whether to replace icons with characters or numbering. |
| Control language | One shared shape and feel for buttons, inputs, selection, labels, states, and motion. For example, specify corner radius, border weight, and press behavior. |
| Core interaction | The entry point, primary action, object change, feedback, resulting state, and relevant key states. |
| Memorable moment | One or two concentrated moments: when and where they occur and which material, action, or illustration is used. See “Create a memorable moment.” |
| Assets and technology | Sources and quantities for key assets, production cost, technical needs for interaction/rendering, and existing dependencies. Change direction if anything exceeds available constraints; do not leave it as a future problem. |
| Motion | Describe feel as “one sound effect + one physical action” from the product's domain. Specify how three basic motions work and echo one another. For landing pages, also include the scroll storyboard (section entrances and scroll-driven narrative mode); see [Scroll narrative](scroll-narrative.md) and [Motion](motion.md). |
| Structural break | The one convention-breaking change to hero structure and how it amplifies the north star. Local details such as handwritten annotations, tactile buttons, or underlines do not count. |
| What to omit | A common approach this direction intentionally avoids. |

Write the north star, typography, palette, and defining traits directly into the comparison-page manifest so they appear with the visuals.

## Test for differentiation

After completing direction cards and before building heroes, apply the fit and feasibility gates, then compare differences. A single direction must pass the same gates. When multiple directions are presented, every one must pass; rewrite any that fail rather than turning them into a token option:

- **Audience, brand, and task fit**: Link each choice to product facts and user constraints. Return a direction when its fit cannot be explained; do not deliberately weaken one to make a recommended option look better.
- **Core interaction is complete**: There is a path from the single primary action through object change to result, and key states have transitions. Return a direction that describes only a style and cannot explain an operational outcome.
- **Asset and technical costs are feasible**: Key assets have sources; quantities and technology fit the task's authorization, project dependencies, and budget. Return a direction that depends on assets, capabilities, or dependencies not yet available.
- **Device and input are usable**: The primary viewport's grayscale layout, input, and feedback are clear. Include another-device solution if structure or input changes. Do not leave known device issues for “later adaptation”; omit separate responsive notes when device behavior does not differ.

When presenting multiple directions, compare six items side by side: hero structure, typography, color, visual lead, core interaction, and memorable moment. When deriving layout variants from a selected direction, compare only the layouts; rewriting the core interaction is not required. When the user provides brand rules, typography and colors may be shared; apply the remaining rules as usual:

- **Compare grayscale wireframes, not descriptions**: Put all primary-viewport hero wireframes side by side. If descriptions differ but the wireframes have the same structure, choose new structures. When page structure is specified, candidates must not organize the page identically and differ only in color and texture.
- **At most one shared item among four visual traits**: For any pair of directions, no more than one of these may be the same: hero structure, typography, color, and visual lead. Otherwise choose another creative engine and rewrite. Each direction needs its own hue family or black-and-white identity, not just a different lightness; see “Set the colors.”
- **Compare interaction and memorable moments too**: State how the action path, object changes, feedback, and key states differ, and what action or moment users will remember. If the task requires identical core interactions, explain why; button placement is not an interaction difference. If the structure and interaction are the same and the memorable moment is only a decorative swap, return the set as a re-skin; do not put it on a comparison page or recommend it.
- **At least one clearly different but feasible direction**: At least one direction must differ clearly in structure or core interaction, and every presented direction must pass the gates above. Differences should come from how the task is solved, not extreme colors or composition.
- **At least one direction breaks a category convention**: Within the same tone, at least one direction must avoid the category's default layout. Breaking a convention does not mean abandoning the baseline. Common conventions include:
  - E-commerce: large banner, product grid, and footer.
  - Social: bottom tab bar, feed, and floating action button.
  - Landing page: hero, features, testimonials, and a final call to action.
  - Chat: contacts on the left, messages on the right.
  - AI and developer tools: black background, glowing purple-blue blurred orb, floating particles, and identical pill buttons.
- **Avoid lookalikes**: Put each direction beside the exemplars analyzed for it. Redo any lookalike; see “Identify the category and analyze exemplars.” Keeping the baseline is not a lookalike.
- **Blind comparison**: Hide names and descriptions and inspect only the visuals. You should still be able to describe how each direction feels different.

When there are multiple heroes, compare the rendered results again after implementation. Put them side by side on the comparison page and squint to inspect only light and dark blocks. If the block distribution is similar—for example, a large block on the left and a small block on the right—return to the structure table and redo the layout, even if typography and colors differ. Do not try to fix this by changing decoration.

## North star and visual echoes

Once the north star is selected, express it through consistent relationships across the page: the lead on every screen, how secondary information recedes, which typographic or graphic patterns repeat to establish rhythm, and where contrast highlights the primary action.

The structural break must change the structure—such as the hero's composition, proportions, or reading order—not merely add decoration. It should either strengthen the theme or guide people toward the key action. Do not polish away distinctive choices. Do not add an element unless it reinforces the same intent.

## Create a memorable moment

Choose one or two moments per direction to emphasize and keep everything else quiet. A memorable moment is usually one action by one component, with its result, material, light, feel, and timing all carefully considered.

Where to look:

- **Actions users perform.** Taps, drags, toggles, and submissions are more memorable than scrolling.
- **Key moments.** Successful payment, completing a task for the first time, upgrading, deleting, uploading, or waiting for a result. These moments carry the most emotion, so a small animation can have a strong payoff.
- **Peripheral pages.** 404, empty, loading, and footer states are unexpected and low-risk opportunities to delight.
- **AI at work.** Make the process visible. Show the difference between in-progress and complete through changes in the visuals and content, not only a spinner.

How to approach them:

- **Make the result happen immediately.** A state change should alter the affected object, not just swap an icon. Users should see the result, not a control putting on a show.
- **Turn numbers into visible quantities.** For percentages, duration, and balances, ask whether they can be shown through area, length, or count. The number is a label; the quantity is the visual.
- **Use a real object from the product domain to show the result.** Consider what users handle and look at while doing the task: an audio track, canvas layer, package, or bill. Use its form and behavior to express the state. Avoid overused retro props such as receipts, printers, cassette tapes, and old game consoles unless they relate to the product.
- **Give controls physicality and personality.** A drag can feel elastic or heavy; a press can change light and shadow; an over-pull can spring back reluctantly.
- **Know where an illustration style comes from.** Use halftone, ASCII, pixels, particles, or realistic materials only when they relate to what the product does. If the source is unclear, do not use the style. If chosen, carry it from the visual lead through loading, icons, and empty states.

## Turn references into design decisions

First state what a reference is for: borrowing its visual relationships, using it as a quality bar, or recreating it accurately. Inspect the image before describing it. When borrowing, take relationships such as “the heading has the most weight, imagery carries emotion, and supporting information is subdued,” then reorganize them for the current content. Do not copy the reference's business modules, branding, or text. Translate borrowed metaphors into concrete interface decisions instead of a simulated shell that gets in the way.

The absence of an element in a reference is also a design decision. If its hero has no heading block or descriptive paragraph, do not add one. Do not restore decoration that the reference omits.

## Mockups, choices, and taste

Build only the hero for each direction; do not start by making several complete products. By default, develop one direction and request confirmation once; see [Light path](light-path.md). For explicit comparisons, follow [Explicit exploration](task-explore.md).

Choose a hero that reveals the direction's strengths and weaknesses. For a product with complex forms, do not build only a cover page.

Product-introduction pages must show what the product actually delivers: a generated report, exported contract, or processed real data—not just text promising what it can do. A real example is often more persuasive than a feature list and can lead a section below the hero.

Base recommendations on task fit, distinction, content support, readability, and implementation cost. To understand the user's taste, ask what feeling they want, what they want to avoid and why, and what should be preserved. If the user only says “make it more premium,” ask a follow-up using the translation table above or let them compare two mockups.

Record the selected direction and taste in the design notes as a baseline for later decisions. When a reviewer proposes a new style, first determine whether it solves the original goal. Explore again only if the current direction is unsuitable or the user changes the goal.
