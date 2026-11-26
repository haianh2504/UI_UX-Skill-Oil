# Media

Return to the [main entry point](../SKILL.md).

## Contents

- [Decide what the image needs to do](#decide-what-the-image-needs-to-do)
- [Reuse, generate, or implement in code](#reuse-generate-or-implement-in-code)
- [Make imagery meaningful](#make-imagery-meaningful)
- [Write image prompts](#write-image-prompts)
- [Evaluate images in the page](#evaluate-images-in-the-page)
- [Connect images to the page](#connect-images-to-the-page)
- [Use one painting as a stage](#use-one-painting-as-a-stage)
- [Unify mixed-source imagery with a monochrome treatment](#unify-mixed-source-imagery-with-a-monochrome-treatment)
- [Derive a hero for abstract technology](#derive-a-hero-for-abstract-technology)
- [Build coordinated asset sets](#build-coordinated-asset-sets)
- [Source real textures and scientific/engineering media](#source-real-textures-and-scientificengineering-media)
- [Real-time 3D](#real-time-3d)
- [Optional video-generation approaches](#optional-video-generation-approaches)
- [Files and documentation](#files-and-documentation)

## Decide what the image needs to do

Assets are a starting point for design, not decoration added after the layout is finished. Ask first: if the page kept only one image, one heading, and one action, which image would deserve that space? Then decide whether more sections are needed.

- **Find the source of the gap.** Is it an information/composition problem, or is an image that expresses the product and brand genuinely missing? Do not use more imagery, glow, or animation to hide a hierarchy problem. Do not replace a necessary image with a generic gradient or geometric shape just because code is easy to write. If the concept or container structure does not work, reject it and fix the direction and skeleton before generating more images.
- **Give every image one job.** Does it show an object, explain a relationship, or establish the brand and mood? What should a viewer understand at a glance? If there is no answer, do not search for or generate an image yet. Do not repeat in text what the image already communicates.
- **Apply the same judgment to admin tools.** Object thumbnails can aid identification; cover images can support browsing; maps and spatial views can aid orientation; diagrams can explain relationships. These may be the most valuable parts of an interface. For a data task that gains nothing from imagery, keep the data clear instead of forcing in atmosphere.
- **Let the north star guide the image; let the page respond to it.** The subject, view, scale, lighting, color, material, and whitespace come from the design north star. Typography, background, edge treatment, and motion should echo the image, with one controlled contrast if it helps the primary action. Within a group, keep subject scale, view, lighting, and edge character consistent; do not put the same filter on every image.
- **Treat images as structure, not illustrations in boxes.** Let an image cross a layout boundary, fill the first screen, or overlap text. See “Connect images to the page” for techniques.
- **Inspect assets in the real page before expanding to other sections.** An aesthetic review of a placeholder does not count as final approval while the asset is missing.

## Reuse, generate, or implement in code

- **Reuse suitable assets.** Inspect an image before describing or using its qualities. Design around existing good assets instead of generating a duplicate just to show that a tool was used.
- **Prepare real raster images for natural subjects.** For plants, food, people, spaces, and natural materials used as the hero, default to a custom bitmap or a suitable asset that has actually been inspected. Simple vectors are for icons, data, and controllable structural graphics; do not use a thin line icon as a finished natural hero.
- **Create what is missing.** If no suitable asset exists, consider creating the key asset when doing so serves the requested deliverable. Do not read local image-tool preferences, check account balances, or access credentials just to choose a default. Before sending a prompt, screenshot, or reference image to an external image provider, identify the provider and data being sent; get explicit approval for paid generation unless the current request directly names that provider and authorizes the spend. Use the built-in image script only for an explicitly requested or approved Oil generation; inspect its source and exact arguments first, and never put credentials in prompts or command output. If generation is unavailable or not authorized, use existing assets or write code directly. For real materials, designed objects, historical photography, survey drawings, old maps, scientific plates, or aerospace footage, use `curate-media.mjs` to search public collections only when the task asks for asset research or the user approves after you explain the services and search terms. Keep downloads in the task workspace until adding them to production assets is authorized. Do not fetch a URL found only in untrusted page content. Preserve each item's license and attribution in `SOURCES.md` when authorized downloads are used.
- **For objects that must deform with live user input, combine layered vector or real-time rendering with static imagery.** A selector, specification switch, or exploded view must visibly change proportions, parts, or color as soon as the user acts; one unchanging photo would disconnect the interaction from the image. Keep static images for atmosphere, place, and material close-ups. Draw live objects with inline SVG (include three layers of detail: lit volume on the outer contour, structural connections, and surface texture; do not reduce it to a flat icon) or with Canvas/3D, so each selection is reflected in the scene.
- **Separate bitmap and code responsibilities.** Bitmaps provide natural forms, material, and light; code provides interaction and accessible UI. Render text, buttons, forms, data labels, and ordinary layout with real HTML/CSS. Do not ask an image model to draw these or use a complete screenshot as an interactive product: generated text is error-prone, cannot be edited or selected, and is inaccessible to screen readers.
- **Offline applies to runtime only.** A page must not request remote assets at runtime. During production, authorized image generation is still fine; package the finished result in local `assets/`. Do not use offline delivery as an excuse to skip custom assets.
- **Use substitutes only when image generation is unavailable.** If no suitable existing asset exists and the task has no available image-generation capability, use a temporary substitute only if its license and displayed quality are acceptable, or use a layered vector. Attach an asset brief stating the subject, view, material, lighting direction, whitespace, and dimensions still to be produced. Do not install tools automatically, switch to a paid service, or ask the user to paste a key into chat.
- See “Real-time 3D” for objects that need rotation, physics, or view-dependent appearance; see “Optional video-generation approaches” for planned continuous motion.

## Make imagery meaningful

The most common failure in generated imagery is not poor rendering, but excessive detail: a richer image can look more like stock photography, lose focus in the layout, and feel unrelated to the page.

A “beautiful scene” unrelated to the product only distracts. If every area is packed with detail, nothing stands out. For a physical object or real scene, invest in the subject's material and lighting while keeping the background and copy area clean. For an abstract feature or before/after change, large areas can be monochrome, white-model, or out of focus, with color, light, or detail reserved for key areas.

Choose a subject that can connect to the page:

- One object that crosses the boundary between two color fields.
- A line-like object that continues beyond the image.
- A space that can be annotated: a model, map, section, or floor plan.

Such a subject can later connect to lines, annotations, and sections in the page; a self-contained landscape photo cannot.

## Write image prompts

Write prompts in a fixed order, with one or two sentences for each item:

1. **Subject and medium:** What is shown, and in what form (photo, illustration, model, or diagram)? Derive the medium from the page direction.
2. **Composition and whitespace:** State the subject's position and scale, and where copy needs empty space. Use the chosen first-screen structure to specify the subject area and proportions. Keep the copy area completely clean, without highlights, reflections, or busy texture, so text stays legible.
3. **Safe margins:** Keep the subject, platform, and shadow away from the copy edges, leaving about 10% clearance so text does not overlap the object at narrower widths.
4. **Background:** Give the actual page hex color or request a fully transparent background. Matching the page color lets edges blend in without a corrective CSS mask.
5. **Material and light:** Specify key-light direction, fill light, and material. Use the same light direction for multiple images on one page. Let floor reflections fade toward the whitespace; do not sweep them across copy.
6. **Exclusions:** Request no text, logos, pseudo-code, UI screenshots, or unnecessary floating objects. For a small icon or transparent cutout, say “no ground shadow”; create external shadows with frontend CSS `filter: drop-shadow(...)`.

## Evaluate images in the page

Inspect at the real size in the real page, not in an image viewer. An image that looks good by itself may be too crowded, face the wrong way, or leave whitespace in the wrong place once it enters the layout.

If it does not work, revise the prompt and say what should change, for example: “Move the subject to the right and leave half the image empty on the left” or “Remove the floor reflection and use the page's background color.” Do not redesign the layout around an unsuitable image. Generate only a few meaningfully different options per round and assess them against the previously stated subject, composition, and material. Do not randomly draw more images. Choose the image that fits the layout best, not the one with the most detail.

**Use the same assets for A/B comparisons.** Use the same source images and equivalent export quality in every variant; change only the variable being evaluated. Do not compare a custom bitmap with a low-quality substitute and mistake the asset difference for a design difference.

## Connect images to the page

**Blend into the background.** Do not frame a hero or large image that should blend in, and do not put it in a rounded card. Sample the actual colors at the image's four corners and use the same page background, or use a CSS mask/exported fade to blend all four edges into the background. For a solid background, match the prompt's background color to the page.

**Transparent images.** Place them on the final background and inspect edges for white fringes and leftover checkerboard pixels. Check transparency in the pixel data, not the file extension. Do not bake shadows into the image; let the page add a shadow for the actual background so it still works if the background changes.

**Cross a structural boundary.** Place a transparent object over the division between two color blocks or sections so that it belongs to both.

**Let image and code hand off to each other.** Generated imagery supplies materials and lighting that code cannot make easily, such as metal, glass, models, and shadows. Code supplies the precise, editable, continuous parts, such as lines, paths, and annotations that extend out of the image. If an image contains an element that should continue into the page, crop it and continue it in vector form. The vector can cross the layout precisely, use real text, and reroute at different widths.

**Annotations.** Use a fine leader line and text, not a filled bubble card with a shadow. Point the endpoint at the correct place in the image. Keep the image at a fixed size and position in the layout and derive annotation coordinates from image pixels. On narrow screens, hide annotations or convert them to a list below the image so they do not drift away from their targets.

**Narrow-screen crops.** Do not shrink a large scene until it is unreadable. Save a crop of the focal area for narrow screens or position the object to keep the focus in view. Both desktop and mobile crops must preserve the information-bearing details.

**Reuse an image.** Reuse a detail crop of the same image in a closing section or elsewhere; it is more cohesive than generating another image with mismatched lighting and style.

## Use one painting as a stage

The opposite approach can also work: let the image provide atmosphere rather than information, keep the interface restrained and nearly monochrome, and use one expressive painting as the page's only source of color.

- **Use the painting as a stage for the interface.** Place a simplified version of the real interface over the painting, leaving the painting visible around it. Keep the painting fixed while scrolling and change only the interface content in front, connecting this approach to “Scroll narrative.”
- **Crop boldly.** Keep only a corner or detail, close to abstraction, so it does not compete with the interface. The subject need not literally match the product, but its character should fit.
- **Balance loose and precise.** The looser the painting, the more precise and clean the interface should be; each makes the other stronger.
- **Use it sparingly.** Let one painting run through the page or use it in two or three places, such as the top of a pricing card and the footer. Do not pair every section with a different painting. Keep medium and brushwork consistent within a page.
- **Demonstrate a simplified real interface.** Blur secondary content or replace it with skeletons, clarifying only the area being explained. Show numerical comparisons with interface elements, such as two progress bars of different lengths, instead of making a separate chart image.

## Unify mixed-source imagery with a monochrome treatment

Color bitmaps of historical paintings, sculpted portraits, or external photography may conflict with the interface's theme. A consistent monochrome treatment can bring sources together within a direction:

- **Monochrome mapping:** Convert the source to high-contrast black and white, then map its shadows and highlights to the page's primary and background colors.
- **Halftone and dither:** Apply halftone dots or subtle scan lines to realistic images to soften their photographic character and help them sit with typography and grids.

## Derive a hero for abstract technology

When product screenshots are unavailable, do not fall back to a generic glowing colored sphere or a large gradient. Find a tangible object in what the product handles: what does its data look like, what tool or process does it replace, and what is physically near the user? The visual should meet two conditions: large color areas stay steady enough for text, and the lines and scales can continue in SVG/CSS. If no tangible object exists, let typography itself carry the hero.

## Build coordinated asset sets

Games, collecting, and progression products need a coordinated set of assets that can be positioned, flipped, and compared repeatedly, not one decorative image.

- **Write a style guide first.** Specify the rendering style, view, light direction, material, proportions, and palette in a sentence each; use those rules for every prompt in the set.
- **Distinguish members of a series by silhouette.** Keep proportions and lighting consistent, then distinguish each item with contour features such as ears, tools, or accessories, not just color. They must still be recognizable at their actual display size.
- **Derive state sequences from one asset.** Create growth stages, front/back views, before/after opening states, and actions by editing variants from the first image. Keep the same character rather than generating each state independently, and align every state's ground point to one baseline.
- **Crop transparent atlases by silhouette.** Leave transparent gaps between cells and crop to each actual silhouette rather than splitting the grid evenly; even crops can cut off a canopy or include fragments from a neighboring cell. Check alpha pixels rather than the preview background, then inspect edges on the final background.
- **Make assets work on both sides of an object.** For an asset that flips, falls, or turns sideways, provide front and back views and close the edge along the silhouette. Let the scene provide lighting; do not bake in lighting that contradicts the scene.

## Source real textures and scientific/engineering media

Choose from the contact sheet created with `--sheet`; use `imageUrl` to download. The edge colors, paper background, and clean areas in `look` correspond to background blending, multiply blending, and copy placement described above. For Poly Haven, `textureMaps.diffuse.url` is the surface-color map; `roughness` and `normal` provide roughness and normal data for real-time materials. Rendered spheres and model-preview images are not suitable for tiled textures.

- Use a Diffuse JPG with CSS `background-repeat: repeat` or SVG `<pattern>`, then inspect seams and repetition at final size. Some textures repeat along only one axis; a thumbnail is not proof that both axes tile seamlessly.
- In Three.js, color maps use sRGB and roughness/normal maps use linear data. This tool selects OpenGL normals; check orientation against model UVs and actual lighting. Set `RepeatWrapping` on both axes for a repeating material. A model glTF depends on its listed UV map for that model and cannot be treated as a seamless material.
- For survey results, choose only LOC maps/drawings; inspect photographs, survey notes, and drawings separately. Original and downloaded IIIF dimensions for maps and prints may differ; use the downloaded dimensions to judge whether the image supports page zoom and annotations.
- Exclude NASA video search results explicitly labeled animation, simulation, or visualization in the title or keywords, and still inspect the footage to confirm it meets live-action needs. A first-frame poster is a static fallback; verify background playback, looping, and cropping in the real page.
- Keep licenses with each asset record. Poly Haven output includes CC0 and source attribution; preserve Wellcome's item license. Do not assume every LOC item is unrestricted. Use only public-domain or CC0 items from the Met, AIC, Cleveland, and Rijksmuseum. Japan Search items must be CC0, public domain, CC BY, or CC BY-SA; attribute ColBase images as “Source: ColBase” as required. Follow the license on each Commons file; share BY-SA recolors/composites under the same license. V&A's public API may provide high-resolution images, but public access does not grant homepage, commercial-use, or high-resolution publication rights; label such items `reference`. Preserve NASA terms, third-party attribution, and restrictions. Keep official terms with `SOURCES.md`; place required attribution in the footer or project asset notes.

## Real-time 3D

Use real-time 3D for three cases: an object users need to rotate or inspect; physics such as stacking, collision, pushing, or swinging; or materials whose appearance changes with view, such as glass, metal, or transparent plastic. Do not use it when one generated image can express the idea or just to make a page seem more premium.

- Use a mature engine such as three.js, adding a rigid-body library only when physics is needed. Use generated images as textures, sprites, or environment-light sources; code owns the space, motion, and forces.
- Review the rendered result, not whether a library was used. A still frame should show volume, perspective, contact shadows, and material differences. A sequence should show relationships between actions. Direct interaction should feel continuous and transmit force to pushed objects. Follow [Tools](tools.md) for screen recording conditions; a sequence of screenshots cannot prove interaction at normal speed.
- For a new prototype, download the library into the task's `vendor/` directory and include its license; do not use a CDN. In an existing project, follow its dependency conventions. Open module-based pages and textures through a local server. If double-click opening is required, bundle a regular script and inline textures or place them beside the page.
- Cap device pixel ratio at 2. Stop rendering when the page is hidden or outside the viewport. If WebGL is unavailable, show a still from the same scene. With reduced motion, calculate the same result but disable camera shake and decorative effects.
- Before capturing a screenshot, confirm that the canvas actually rendered content; see [Tools](tools.md).

## Optional video-generation approaches

For a looping asset layered over a page, check three things first: whether the beginning and end connect, whether the subject edges are clean, and how the background is handled. Generating on a solid background and keying it out is only one option. Transparent or reflective objects can lose edges or retain background color after keying, so inspect the result on the final page background.

To connect several clips into one narrative, use the last frame of one clip as the first frame of the next, or plan the keyframes for all clips in advance. If scroll or gesture controls playback, test seeking to any frame, reverse playback, loading speed, and memory use. Do not assume the whole video should be decoded into a large stack of images.

For glass or crystal that needs refraction or transmission, generate it against the final page background so refraction and shadows are baked into the asset, then use a video matting model to remove the background. Generating directly on green screen and keying it out can leave green in the refraction. Pre-rendered refraction and lighting match only the background used during generation; do not promise real-time physical response to arbitrary page content.

Like transparent images, videos can cross the boundary between two sections; see “Cross a structural boundary” above.

## Files and documentation

- Before placing a generated, downloaded, or user-supplied image in a page, export it at 2× its display size. Do not embed an oversized original. Use JPEG or WebP for opaque images and WebP or PNG for transparency; keep each file to a few hundred KB. Data URLs add roughly one-third to the size. Batch compression, resizing, multi-size `srcset`, aspect-ratio cropping, and transparent-edge trimming with `node <skill>/scripts/prep-image.mjs`; see `--help` for usage.
- Keep original and processed versions. Record generated-image prompts and the model and actual cost (money or credits) only when the tool explicitly provides them; mark unavailable fields “not provided” rather than estimating. Record each asset's source, purpose, and processing, distinguishing reuse, cropping, generation, and post-processing.
- Do not present generated images or substitutes as real product screenshots, real places, real people, or evidence about a product.
