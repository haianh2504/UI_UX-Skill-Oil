# Image-Based Design and Reconstruction Calibration

Return to the [main entry point](../SKILL.md). Use image generation first to explore or lock the interface composition, proportions, whitespace, and color relationships. Then treat the design image as a visual baseline when turning it into working, responsive code or integrating it into an existing project. Evaluate visual quality and business completeness separately; complete content and neat alignment do not prove that the design works.

## Contents

- [When to use image generation](#when-to-use-image-generation)
- [Reference-image strategy and component boundaries](#reference-image-strategy-and-component-boundaries)
- [Visual direction, viewport proportions, and prompt structure](#visual-direction-viewport-proportions-and-prompt-structure)
- [Full landing pages and segmented long images](#full-landing-pages-and-segmented-long-images)
- [Inspection, measurement, and responsive implementation](#inspection-measurement-and-responsive-implementation)

## When to use image generation

Image generation is optional. Do not inspect local preferences, account balances, login state, or credentials just to decide whether to generate an image. Prefer existing project assets and code unless image generation materially helps the requested result.

Before sending a prompt, screenshot, or reference image to a provider, name the provider and the data that will leave the project. If the provider charges credits or money, state the known cost; if it cannot be determined, do not submit the request until the user approves the uncertainty. A user choice authorizes only the named provider, data, and generation scope for the current task. Do not save a preference or assume the choice applies to later tasks.

When generation would help and the user has not authorized it, make one concise choice at the direction-confirmation point: **generate with [named provider] and continue implementation** or **skip generation and implement in code**. If no confirmation point is needed, use existing assets or code and avoid a separate interruption. If the user explicitly asks to generate with a named provider, follow that request within its stated scope. Do not run login, balance, preference, or update commands to make the image workflow proceed; if the selected tool needs credentials, tell the user what is needed and wait for their direction.

Inspect the image helper and its exact arguments before using the Oil CLI. Keep prompts free of secrets and unrelated source code. CLI usage and local output behavior are documented in [Media](media.md#reuse-generate-or-implement-in-code).

## Reference-image strategy and component boundaries

First distinguish style inspiration, a fixed framework to preserve, and faithful reconstruction. For style references, extract the product focus, type contrast, whitespace, proportions, and image usage, then reorganize the content for the current product. Do not copy unrelated marketing sections or portfolio framing.

| Reference use | Approach |
| --- | --- |
| Open exploration | A reference is optional; choose a visual direction from the task and its product domain. |
| Preserve only the navigation, sidebar, or existing page framework | Use `shoot.mjs` from [Tools](tools.md) to capture the current page and pass the image as a reference (`--ref`). State what must stay fixed and what may change. |
| Borrow a visual style | Supply the actual reference image and describe which design relationships to borrow and what may change. If the image was not actually supplied, call it a text-derived reference only. |
| Faithful reconstruction | Use the complete screenshot for measurement and overall comparison. Send an image to the generator only when a specific asset truly needs to be redrawn. |

Set component and asset boundaries before generating or implementing:

- **Code owns:** layout, text, controls, ordinary icons, and dynamic charts. Keep body copy, data labels, and actions editable.
- **Separate assets own:** photography, original illustration, and distinctive brand visuals. Put these in clearly defined containers. Prefer suitable source assets, project resources, and clean crops; generate or redraw only when existing assets are missing or unsuitable. Do not redraw a brand mark by default.

## Visual direction, viewport proportions, and prompt structure

Understand the user's browsing and interaction sequence first. Use the chosen product-domain entry point to select a visual approach, then organize the content:

| Interface | Design focus |
| --- | --- |
| Brand site or persuasive page | The relationship between hero visual and copy, rhythm across sections, and a consistent brand voice. |
| Admin or product workspace | Put key decisions and actions first. Give primary analysis, supporting metrics, tasks, and history distinct weight; express character through information organization and component details. |
| Mobile product | Balance content, navigation, and primary actions while preserving clear type and state hierarchy in a small space. |
| Game or play interface | Bring the world into the interface through illustration, color, and icons while keeping tasks, values, and controls legible and usable. |

Use tables or charts to present data, stable lists to browse many similar items, and side-by-side layouts only when comparison is needed. Do not treat “sidebar + metric cards + line chart + table” as the default, and do not ban useful components just to avoid templates. Purposeful scale contrast, asymmetry, offsets, overlap, and unusual crops are allowed. Explain how to build them with layout, masks, typography, or separate assets, and how they should behave on narrow screens.

### Separate the logical viewport from output pixels (the 50-word prompt rule for workspaces and quick sketches)

Record the logical viewport, document height, and generated pixel dimensions separately:

- A mobile logical viewport of `390×844` may use an image generated at `1024×1536`, but the generated image's 1024-pixel width is not the phone layout width. Likewise, a desktop long page several thousand pixels tall is not a desktop viewport that tall.
- For **admin workspaces, SaaS dashboards, standalone component modules, and low-cost single-image sketches**, keep image prompts concise (45–65 words) and use the `85 : 10 : 5` color allocation below. This does not apply to multi-screen brand landing pages that need strong art direction; do not compress four screens into 50 words. Generate those screen by screen in the next section.
  1. **Keep it short (45–65 words, 2–3 sentences).** Define only structural relationships, proportions and whitespace, color roles, and graphic elements. Do not write a long line-by-line wireframe specification; let the model make natural type and composition decisions.
  2. **Avoid quoted copy and named external brands.** Listing many Chinese headings or exact values can make the model enlarge type and containers by 1.5× to render each character. Naming a real external brand can also produce inaccurate logos. During image generation, specify the domain and interface language (`<interface language> interface for <product domain>`, such as `Simplified Chinese` for a Chinese-language product) and generic icon constraints (`clean abstract icons, no third-party brand logos`). Add exact product copy and real identity assets in code.
  3. **Use small-scale proportions and generous whitespace.** State `delicate small-scale desktop proportions, petite typography, and generous open whitespace`. Avoid `oversized`, `giant`, and `thick`, which can enlarge sidebars and buttons too. Do not mechanically require 50% whitespace in every card; that creates monotonous empty boxes.
  4. **Do not hard-code color values.** Dynamically choose either inherited project colors or an achromatic structure with one low-value color anchor and a single highlight:
     - **Why can generated dashboards look dated?** If the prompt does not distinguish interface-structure colors from data-focus colors, the model may color the navigation, primary button, every chart bar, and status bar with the same saturated bright color, producing a conventional report.
     - **Existing project with an interface, design system, or specified brand colors:** Reuse its actual background, primary color, and supporting colors (pass a current screenshot with `--ref`); use the proportions below only to organize new content.
     - **New project without specified brand colors (85 : 10 : 5):**
       - **80–85% achromatic canvas and interaction structure:** For light mode, use a bright, very low-chroma clean white or subtly cool/warm neutral. For dark mode, use a very low-value charcoal or dark rock tone. Use matte black/charcoal and soft neutral light gray or hatched gray for selected navigation, primary controls, and nonessential chart baselines such as historical bars, tracks, and secondary segments (`matte-black active controls and soft neutral-gray inactive elements`).
       - **10–15% one low-value, saturated color anchor:** Include just **one high-contrast focal point** in the image, such as a focused card, standalone tool/card panel, or bottom log drawer. Choose a hue that fits the product, but keep its value deep and restrained: matte obsidian, deep forest green, deep teal, indigo, dark burgundy, or deep slate, for example. Avoid a full-width banner in a saturated bright color.
       - **5% single-point signal highlight:** Among gray chart bars, segmented bars, or status pills, highlight **only the most important peak bar or a few focused pills**. Choose a modern accent that echoes the anchor or creates a restrained warm/cool or light/dark contrast. Return other peer data to light or hatched gray.
  5. **Use 2–3 concrete graphic micro-components instead of a dry table and thin line chart.** Choose and combine two or three elements that reflect the page's real data relationships; use the options below without forcing a Bento grid.

### General image-generation template and open-slot guide

Assemble image prompts with the following **five-slot template**. Keep the whole prompt to 45–65 words; fill each slot for the product instead of copying a fixed palette or component set:

```text
<1. Tone and page type> UI design (<output size, e.g. 1536x1024>) inside a clean rounded desktop window, <interface language> interface for <brief product domain>. Delicate small-scale desktop proportions, petite typography, and generous open whitespace. <2. Canvas range and achromatic control structure> with <3. Navigation and primary layout>, anchored by <4. One low-value color anchor and a single 5% highlight, chosen for the product or inherited from the existing brand>, featuring <5. Two or three business-relevant graphic micro-components, with secondary items in light or hatched gray>, clean abstract icons, no third-party brand logos.
```

| Slot | Scope and principle (avoid a fixed preset) | English phrasing and options |
| --- | --- | --- |
| **1. `<Tone and page type>`** | Match the real role of the page. For a full landing-page image, explicitly say “full-length desktop page from top navigation to footer” so it is not rendered as a phone screen or poster. | Workspace/dashboard: `Sleek, high-craft SaaS dashboard` / `Crisp modern analytics workspace`<br>Developer/diagnostic tool: `Minimal, precision developer workbench`<br>Brand-site hero: `High-taste modern landing page hero`<br>Full desktop landing page (`1024x1536`): `Full-length desktop landing page UI design (1024x1536 vertical scroll view from top navbar to footer)`<br>Standalone module: `Focused UI component module` |
| **2. `<Canvas range and achromatic structure>`** | **New project:** choose a low-chroma canvas such as clean white, warm archival paper, cool stone white, or deep charcoal/obsidian to match the product. Specify matte-black/charcoal controls and neutral light-gray supporting elements. **Existing project:** use its existing background and design tokens. | New light/editorial canvas: `Spacious <pure-white / warm archival paper / cool stone-white / soft sand-linen> canvas with matte-black active controls and soft neutral-gray secondary elements`<br>New dark/cinematic canvas: `Deep <obsidian / carbon-slate / matte-espresso> canvas with subtle hairline borders and muted gray secondary elements`<br>Existing project: `Existing <background description> canvas preserving the project's <existing primary/supporting colors and component traits> visual tokens` |
| **3. `<Navigation and primary layout>`** | Choose a workspace structure based on browsing order; do not default to a wall of Bento cards. For a landing page, choose a hero composition and cross-screen rhythm from [persuasive-page structures](direction-persuasion.md); do not default to an equal left/right split. | Workspace: `a slim icon rail and open analytical workspace` / `a compact left sidebar and asymmetric modules` / `a narrow left queue and continuous right inspection stage` / `an unboxed flow structured by 1px hairline dividers`<br>Varied landing-page heroes and cross-screen structures: `centered sculptural hero object with generous surrounding space` / `full-bleed editorial visual stage with overlaid display typography` / `oversized architectural typography spanning the grid` / `product interface or tactile instrument as the hero stage`, followed by `staggered editorial narrative flow, frameless spec list, and signature closing CTA carrier with footer` |
| **4. `<One color anchor and single highlight>`** | Use only **one** deep visual anchor (matte black or a deep low-value color block/hero carrier suited to the product) with a **5% single-peak accent**, or inherit the existing brand color. | Single focal card/hero: `a single <matte-obsidian / deep low-value tone fitting the domain> spotlight card (or hero showcase stage) and subtle <contrasting or tonal modern accent> pills`<br>Standalone right panel and one highlighted bar: `a sleek dark-charcoal <virtual card / inspector> panel and a single <modern accent hue> highlighted peak column`<br>Dark full-width focal section (long pages): `one deep <low-value domain hue> contrast section anchoring the vertical rhythm, with a single <accent hue> primary CTA pill`<br>Inherit brand color: `one <existing brand primary color description> focal card with restrained matching highlights` |
| **5. `<Two or three graphic micro-components>`** | Choose two or three elements based on the question the page needs to answer. For workspace charts, return nonessential items to light or hatched gray; for landing pages, choose evidence, diagrams, or carriers suited to the product category. | Workspace data: `one refined primary figure with muted gray decimals` / `vertical pill-shaped capsule charts where most bars are soft diagonal-hatched gray and only one peak bar is highlighted` / `a horizontal segmented capsule bar` / `a circular tick-marked radial dial` / `a clean visual node routing flow` / `compact aligned rows with subtle status pills`<br>Landing-page narrative/evidence: `staggered editorial photography and anatomical diagram callouts` / `frameless hairline specification ledger` / `tactile interactive product micro-cards or audio/hardware controls` / `a signature closing CTA block drawn from the product's own world, with a footer in the same visual language` |

- Describe a comparison by its experience or organization, not by piling up style labels. If “magazine” or “lifestyle” introduces unrelated still-life imagery, paper texture, or slogans, remove the ambiguity instead of adding more adjectives.
- Describe reference typography through letterforms, weight, proportions, and spacing; do not map an English font category directly to a Chinese Song-style or handwritten font. Without an existing standard, choose a few consistent rules rather than fixing one palette, material, or typeface for every product.
- **For a partial redesign or new page in an existing project:**
  - **No reference image (new page that continues the existing brand):** Fill slots 2 and 4 of the five-slot template with the project's real background and primary brand color.
  - **Existing screenshot passed with `--ref` (image-editing mode):** Start with an explicit change instruction, for example: `Keep the reference image's exact <sidebar/top navigation and small-scale proportions to preserve> and <existing primary/supporting color description> palette, but completely replace <target area> with a new <interface language> subpage for <new page domain>. Feature <slot 4 focal anchor> and <slot 5 graphic micro-components>, clean abstract icons, no third-party brand logos.`

Keep hidden interactions and other states in the design notes; do not require one image to show everything.

## Full landing pages and segmented long images

A full desktop landing page should keep desktop content proportions and continue down to the footer. Narrow the scope only when the user explicitly asks for a hero or standalone section. A **vertical long image (`1024x1536`) represents a full desktop webpage scrolling vertically; it is not a mobile app screen, a poster crammed with every module, or a generic SaaS card wall.**

1. **Set the product tone, hero structure, and four-section vertical rhythm first.**
   - Use [persuasive-page structures](direction-persuasion.md) to choose a **hero composition** suited to the product: a centered object/sample, edge-to-edge imagery with overlaid type, an interface/instrument/hardware as the scene, oversized cross-column typography, Swiss-grid collage, or a left-copy/right-image detail, for example. Do not repeat the same hero formula across different products.
   - Plan roughly **four vertical sections** from navigation to footer. Derive each section from the product's content and direction. Adjacent screens should not use the same composition, and the closing action area and footer should not fall back to a generic form.
2. **For a production multi-screen landing page, prefer separate `1536×1024` screens with the same `--ref` anchor; use one `1024×1536` image only as a low-cost sketch.**
   - **Production multi-screen page (recommended):** Generate each module as a horizontal `--size 1536x1024` image so small UI does not become blurry in one tall image. Generate and approve the first screen (`M1`), locking the brand mark, type roles, button radius, color range, and content width. For every later screen (`M2`, `M3`, `M4`, etc.), pass the same `M1` directly as `--ref` (a star reference). Do not chain `M1 → M2 → M3`, which can drift in typography and color temperature. Each prompt should state which sections are on this screen, whether it includes navigation or a footer, and that the top bar must not repeat. Adjacent screens should not repeat the same horizon composition.
   - **Low-cost full-page sketch (about 3 credits):** Use one vertical canvas (`--size 1024x1536`) only to validate overall structure quickly, under a very tight budget, or when only an overview sketch is needed. Begin the prompt with `Full-length desktop landing page UI design (1024x1536 vertical scroll view from top navbar to footer), wide desktop layout proportions, NOT a mobile screen` and specify `delicate small-scale desktop proportions, petite body typography contrasted with expressive display headlines, generous open whitespace`.

## Inspection, measurement, and responsive implementation

Open the generated image and inspect it at the target logical viewport size: scope and content, visual idea, hierarchy and readability, consistency, and implementation boundaries. For each iteration, name one primary problem, the distinctive quality to preserve, and the variable to change. Use texture, grain, and glow only when the visual direction calls for them; they are not generic design-quality patches.

When converting a generated design into HTML/CSS or integrating it into an existing frontend, treat the **image as a reference for style, color, and typographic structure, not a rigid pixel tracing.** Never use the complete bitmap as the page background or lock the compressed vertical spacing or distorted small type into place with arbitrary `position: absolute` values.

1. **Create a clean art plate and preserve proportions. Do not redraw from text alone or crop a blurred background.**
   - Do not crop a blurry patch from a design image filled with text/UI and use it as a background; do not ask for a new background from a text-only prompt either. Text-only redraws can shrink the subject or shift lighting and color temperature, making the result look unrelated. Instead, pass the approved screen as `--ref` and request: **“Preserve the reference image's subject, scale, camera position, lighting, and color science exactly. Remove all text, top navigation, buttons, miniature controls, and charts, then naturally fill in the clean background in their original locations.”** Produce a high-resolution, text-free clean art plate whose composition stays faithful to the original. Implement all text, buttons, forms, charts, and miniature controls as real interactive HTML/CSS/SVG.
   - **Lock five proportions so they do not erase the design:**
     - **Vertical image-to-type ratio:** If the upper art area occupies `50–56%` of the original first screen (for example, image above type in `H2`), preserve a similar height at `1440×900` (`450–504px`). Do not flatten it into a `320px` strip. Align the horizon percentage with the reference.
     - **Subject scale and edge bleed:** If the subject (plant, sculpture, hardware, or architecture) occupies `50–60%` of the original screen height and bleeds cleanly off the bottom or right edge, keep that scale in the code container and preserve the edge bleed. Do not shrink it into a small sticker surrounded by empty space.
     - **Match art-plate and container proportions:** Prepare a clean art plate at the actual card/container ratio (such as portrait `3:4`, landscape `4:3`, or `16:10`) so `object-fit: cover` does not crop away the subject's defining outline.
     - **Keep bright skies clean:** On a light or clear-sky hero, maintain top-navigation contrast with dark ink or a well-crafted pill control. Do not darken and muddy the image with a heavy full-width navy/gray gradient.
     - **Preserve foreground/background occlusion (three layers of depth):** If leaves, petals, clouds, mist, rock edges, or objects overlap the UI/window or large type in the reference, do not simply flatten the UI on top of the background. Generate a **true transparent foreground occlusion layer** from the reference (transparent at the top, with a natural irregular solid contour only at the bottom/edges). Layer it as distant background `z-index: 0` → real UI `z-index: 2` → transparent foreground `z-index: 3; pointer-events: none`, with multi-speed parallax, so the UI appears to grow into the scene.
   - Use `measure_reference.py` to sample primary/supporting colors (`--color`) and horizontal column proportions. Use `--extract` only for standalone objects with enough pixels and a completely clean background (optionally with `--white-to-alpha` or `--key-color`). Never copy the compressed vertical section spacing from a single tall sketch:
     ```bash
     python3 <skill>/scripts/measure_reference.py <design.png> \
       --color bg=20,20,100,40 --box main=40,120,960,640 --css-width 1440
     ```
2. **Expand vertical spacing and enforce contrast at real desktop UI scale.**
   - **Full landing/brand page:** Give the hero comfortable desktop viewport height (for example, `min-height: clamp(640px, 82vh, 880px)`). Deliberately expand vertical padding in every later section (`padding-block: clamp(88px, 9vw, 136px)`). Keep `40px–64px` between section headings and content so the full page naturally reaches `3200px–4800px` at a `1440px` viewport, instead of inheriting the cramped spacing of a generated image.
   - **Image/copy overlay guardrails:** When light text or micro-components overlay a light photograph/art plate, use a restrained fade (subtle bottom/top scrim) to keep small body text at WCAG AA contrast (`>= 4.5:1`). Keep modern gallery footers open and borderless rather than adding a harsh full-width divider. Match status dots to the page's accent color; do not insert an unrelated green dot by default.
   - **Admin and product workspaces:** Remove the generated window frame and canvas margins so the interface fills the viewport naturally. Keep `20px–28px` between the main canvas and cards, `22px–28px` inside cards, and real clickable row heights of `44px–56px` in tables and lists.
   - **Existing projects:** Implement within the existing routes, component tree, style system, and design tokens by default. If existing components can express the design, adjust layout and tokens instead of rebuilding the component library just because the reference is complex.
3. **Rewrite copy and remove pseudo-text and fake brands.**
   Generated images often contain malformed pseudo-text, incorrect letterforms, or awkward phrases, and may occasionally include real third-party brand names. In code, **preserve only the type-scale contrast and paragraph rhythm**; freely refine and complete the actual copy. Replace pseudo-text, stray symbols, and real third-party logos/brand names with natural product copy and fictional partner names.
4. **Compare the rendered result side by side with the original.**
   Use `shoot.mjs` from [Tools](tools.md) to inspect and operate the rendered page at desktop and narrow widths. **When there is a generated reference, also use `shoot.mjs --stitch <design.png> --label Original --stitch <recreated-hero.png> --label Recreated` to make and inspect a side-by-side comparison.** Check subject scale, vertical image/type ratio, edge bleed, scene brightness/color temperature, and miniature UI proportions against the original. Correct a shrunken subject or muddy sky before delivery.
