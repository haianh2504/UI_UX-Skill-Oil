# Visual language

## Contents

- [From whole to detail](#from-whole-to-detail)
- [Focus and space](#focus-and-space)
- [Typography and content](#typography-and-content) (including [Readability is a delivery requirement](#readability-is-a-delivery-requirement))
- [Color and surfaces](#color-and-surfaces)
- [Controls and icons](#controls-and-icons)

## From whole to detail

First inspect information focus, composition, and content density; then adjust spacing, typography, color, and details. If an earlier step already solved the problem, do not add more styling just to show effort.

Reuse existing visual tokens, components, and references where possible. If there are no standards, define only the type, color, and spacing values needed now instead of inventing a full design system.

For every change, state which visible element is wrong, which relationship causes the problem, how you plan to adjust it, and what should improve. Source code may prove styles are inconsistent, but it cannot prove the visual result improved.

## Focus and space

- Every area should make its most important information or action immediately recognizable. Push secondary information back with smaller type, lighter weight, lower contrast, or peripheral placement; do not let multiple emphases compete at once.
- Use consistent spacing for the same relationships: tighter within a group and looser between groups.
- Use whitespace to group content, highlight focus, and control rhythm. Do not remove necessary information from tools just to make them look empty, and do not feel obliged to fill a brand page's hero.
- Asymmetrical layouts, elements extending beyond bounds, and oversized type can express a chosen direction. Keep local alignments precise and reading order clear. Do not “fix” intentional asymmetry.
- Let parent layouts control spacing between regions; components control only their internal space. Do not apply the same gap in multiple nested style layers.
- Do not duplicate dividers or borders. Each line should serve one purpose: no double lines or a line plus a border at the same boundary; do not add lines where whitespace already separates groups or repeat lines at every hierarchy level. Keep line weight consistent with hierarchy (for example, heavy between page regions and light between columns). Preserve lines that are part of the style; remove only redundant ones.

## Typography and content

- Assign text roles such as heading, body, supporting information, label, and data. Keep each role's style consistent and make hierarchy clear. Base wrapping and space on the length of real content.
- Check glyphs, weight, and fallback fonts using the product's actual language. A good-looking English sample does not guarantee a good Chinese layout; in mixed text, check baseline alignment and perceived weight.
- Choose body line length and line height for comfortable reading. Dense tables are for scanning and comparison, not article typography. Use tabular numerals for values being compared or updated; choose standalone display numbers and centered amount inputs for their visual shape.
- Do not crop important names or descriptions with a fixed height. When truncation is necessary, provide a way to view the full text and keep similar names distinguishable after truncation.
- Write specific product content before adjusting layout. Buttons should say what happens when pressed. Describe real product uses instead of filling space with vague slogans, fabricated endorsements, or meaningless English.

### Readability is a delivery requirement

Judge type size and line height in a real viewport, with actual fonts, at 100% reading scale; thumbnails are only for composition. Chinese body copy on reading pages often starts at 16–18px; product-interface body text at 14–16px; dense tools used for long sessions may use 13–14px. Body line height is typically 1.6–1.75; action text is usually 14–16px. These are starting points, not universal rules. Do not use 9–12px labels, low-contrast thin text, or compressed line height to create a “refined” look. When there is too much information, remove redundancy, adjust hierarchy, or reorganize it.

For multiline Chinese headings, start with 1.2–1.35 line height and inspect real glyphs. Do not copy the extremely tight leading of English all-caps posters, force a heading into one line, or squeeze later content with negative margins. If display type needs tighter leading, inspect actual wrapping at every supported viewport and confirm that glyphs do not collide.

Control Chinese line breaks deliberately: `text-wrap: pretty` or `balance` can reduce orphans but cannot eliminate them. Keep inseparable number-unit pairs (such as 38 seconds and 47 minutes) and words together with nonbreaking wrappers. Manually break short hero descriptions and margin notes at semantic boundaries. A line ending with only one or two characters, or a word split between lines, is a defect.

**Condensed / compressed type**: Use only for display headings and very short numbered labels. It sacrifices horizontal legibility; use regular-width fonts for body copy and long reading.

During review, inspect long headings, two- to three-line body copy, mixed Chinese and English, number-unit pairs, and font fallback. On narrow screens and when zoomed, check line spacing, adjacent sections, and button text. Overlap, truncation of key information, or text covered by neighboring regions means the work is incomplete. First fix line height, content-driven sizing, and container flexibility; consider reducing type size only afterward.

### Make example data feel real

Example data can make a design feel templated even when the visuals are strong. Avoid round-number metrics (1,000 users, +10%), placeholder names and companies, timestamps that all say “2 hours ago,” placeholders like “Title” and “Description,” and repeated calls to action such as “Learn more” or “Get started.” Real data is uneven: 1,238 users, +1.83%, times such as “just now,” “yesterday at 16:12,” and “March 14.” Vary name lengths to test long-name layout. Buttons should name a concrete action, such as “Save draft” or “Send Tuesday.” When one page has many demos (component catalogs, template libraries, feature showcases), give them one coherent fictional setting with the same product, people, files, and numbers. This is more credible than unrelated “sample titles.” Do not use library names or the tech stack as demo content.

## Color and surfaces

Give each color a consistent role: text, background, action, selection, or state. Brand and state colors may coexist, but important states must not be distinguished by color alone.

Borders, shadows, materials, and gradients should fit the direction and serve a purpose: create hierarchy, establish mood, or make the brand recognizable. Purple, rounded corners, and gradients are not prohibited; the problem is repeating them everywhere without a reason, losing hierarchy, or using them when they do not fit the task.

Do not give every ordinary card a different accent color, thick border, and heavy shadow. Nested outlines should coordinate with the outer container.

Differentiate surface layers with shifts in color temperature and hue, not only lightness. See “Set the colors” in [Design direction](design-direction.md) for palette selection; this section covers how to use colors.

Match texture to the finish level of the tone; do not mix opposing treatments:
- Refined end: tight tolerances and subtle layers; derive specific techniques from the direction.
- Rough end: traces of handwork and printing; derive them from the direction instead of reusing a fixed prop set.

**Monochrome and two-color systems**: Besides neutral grays with one accent, the entire page can use one primary color and one background color. Derive secondary information, borders, and disabled states from the primary color using opacity or blends with the background.

**Alternate light and dark blocks**: Long-page sections may switch sharply between dark backgrounds with light text and light backgrounds with dark text. Avoid gradient transitions to create clear pauses between sections.

Check text, control boundaries, focus, and selection on the actual background, especially when it is an image, translucent, or moving. Follow existing accessibility requirements. Reading content and performing basic actions should never require guesswork.

## Controls and icons

For general-purpose icons, choose a mature icon library; in an existing project, prefer the installed library. Keep visual size, stroke width, and alignment with text consistent. Do not mix characters, emoji, and icons from different styles as navigation or action symbols. Punctuation and meaningful arrows in text do not need to be replaced with icons. Treat brand-specific assets as part of the real identity instead of forcing an icon beside every heading.

Clickable elements must look interactive and respond to clicks. Default, pressed, focused, selected, disabled, and processing are distinct states and should look different. An action available only on hover must also be reachable by touch and keyboard. State changes must not resize the click target or push nearby layout around.

Controls form a shared grammar: use consistent logic for corner radius, borders, type weight, shadows, press movement, selection, and state icons across buttons, inputs, tags, toggles, and empty states. A component library provides structure and interactions, but still adjust type size, spacing, color, and density to match the design system while preserving semantics and accessibility. A direction should carry through every control as well as the whole page; changing only the component library's primary color does not replace these decisions.

Pair unfamiliar icons with visible text; icon-only buttons still need accessible names. Arrow symbols have meaning: ↗ indicates a new page or external link, not an in-place action such as submit or check. Do not style static labels or decoration as buttons, and ensure inline buttons do not trigger an outer card's action.

### Icon libraries can also converge

The model defaults to Lucide or Heroicons: 24px icons, 2px strokes, and rounded endpoints. The libraries are fine; the problem is using the same set in the same way for every direction. Icons, like typography, are part of the direction. Specify the set, stroke weight, and endpoints while setting the direction—or choose not to use icons.

| Direction | Consider | Character |
| --- | --- | --- |
| Tone | Consider | Character |
| Refined, editorial, luxury | Phosphor Thin or Light, Iconoir | Fine strokes pair with light serif or sans-serif type. |
| Industrial, instrumentation, enterprise tools | Carbon, Material Symbols Sharp, Radix Icons | Square endpoints and strict grids; Radix suits compact 15px interfaces. |
| Friendly, rounded, consumer | Phosphor Fill or Duotone, MingCute | Rounded endpoints, solid or duotone. |
| Chinese products with many business icons | IconPark, Remix Icon | Broad coverage; IconPark allows tuning stroke weight, endpoints, and theme. |
| Continuously variable weight and fill | Material Symbols | Variable font with adjustable fill, weight, and optical size. |
| Pixel, game, retro | Pixelarticons | Pixel grid. |
| Brand marks | Simple Icons | Vector shapes for brand marks. |

Iconify can provide individual SVGs by name from most of these libraries.

- **One set per product.** When adding missing icons, match stroke, endpoints, and corners, and normalize canvas size and stroke width.
- **Match weight to typography.** Icon strokes should be close to the stroke weight of body text at the same size: 1–1.5px with light text and 2px or filled icons with heavy sans-serif. Icon size is about 1–1.25 times the type size. Align by visual center, not the bounding box.
- **Use fewer icons where possible.** Editorial directions often use characters such as → ↗ ※ §, numbering, or abbreviations. Add icons only when they speed up recognition.
- **Hand-draw icons for brand moments.** At a few points, such as the primary action or an empty state, draw custom line icons or small illustrations using the direction's visual language; keep general actions in the library. Do not hand-draw SVGs for visual leads such as characters, props, or scenes; see [Media](media.md).
- **Inline icons in mockups.** Self-contained mockups should inline only the SVGs they use and should not reference icon fonts or a CDN. Existing projects should retain their library; changing libraries is a redesign.
- **Check licenses.** Most libraries use MIT, Apache, or ISC licenses. SF Symbols may be used only in Apple-platform interfaces, not on the web. Attribute libraries that require it.
