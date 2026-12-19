## Design Concept
This deck serves as a professional job application portfolio for a front-end developer student, treating the candidate's skills as a "client solution" to be proven. The anchor combines the clean, structured aesthetic of modern developer tools (like GitHub or Vercel) with Swiss International Style (strict grids, honest presentation). From developer tools, we borrow the high-contrast light mode UI, crisp borders, and technical precision; from Swiss design, we take the whitespace-driven layout and objective tone. The cliché for technical portfolios is the neon-on-dark "hacker" mode; we will avoid this entirely by executing a crisp, well-lit, academic-corporate hybrid that emphasizes verifiable evidence over flashy marketing. The color tendency is steady and cool, anchored by a deep blue primary, a teal secondary for completed status indicators, and an orange accent applied sparingly for core metrics. The typography uses the Modern sans font set for a clean, sans-serif-throughout, tech-native voice.

## Visual Language
*   **Imagery:** Concrete subjects relevant to development—laptop screens showing code, clean desk setups, UI components, and notebooks. Treatment must be bright, realistic, and unembellished (no abstract glowing tech nodes). Scenes should feature natural lighting with no exaggerated color grading.
*   **Containers:** Card-based mixed with open whitespace. All cards, panels, and framed images share a strict 8px corner radius. Cards and panels use a 1px solid stroke in the divider color; framed images take no stroke unless they are screenshots of web interfaces, which receive the same 1px border.
*   **Icons:** Solid style. Strictly limited to technical stack logos, contact identifiers, and section markers.
*   **Dataviz:** Flat, clean tables with 1px borders; deep blue for headers and teal for highlighted rows or completed progress bars.
*   **Motif:** A 4px wide vertical teal rule placed at the left edge of the primary text block or title on every page, mimicking a code editor's active line indicator.

## Layout Directives
*   **Global:** 60px margins on all sides. All text is strictly left-aligned to mirror code-reading flow and project structure. Page numbers at the bottom right; motif anchored to the left of the main title.
*   **Cover:** Title, subtitle (role/direction), and date line. No body text, cards, or source notes.
*   **Table of Contents:** Clean grid of section titles with numbers; no standard bullet points.
*   **Section Dividers:** Section number prominent, two-line title, one lead explanatory line.
*   **Closing:** Echoes the cover layout with a clear call to action and contact summary.

| id | pattern | image layout | cutouts | density |
|---|---|---|---|---|
| cover | personal portfolio introduction | cover-split-major@right | subject(laptop screen showing code snippet) | low |
| profile | professional identity and timeline | side@right(student studying at a neat desk) | none | medium |
| skills | technical capability modules | strip-side@left(close-up of code editor) | none | medium |
| project_dashboard | core project status and stack | inset@right(web application dashboard interface) | none | high |
| project_other | gallery of secondary projects | split-major@left(collection of mobile and web UI screens) | none | medium |
| evidence | verifiable learning metrics | cards-4 | none | medium |
| plan | milestone timeline | strip-top(open planner on a desk) | none | medium |
| closing | career objective summary | full-bleed-center(clean modern office space) | none | low |

## Design Tokens
| token | hex | usage |
|---|---|---|
| primary | #1E3A8A | Section titles, key icons, primary structural highlights. |
| accent | #EA580C | Emphasized numbers, action points, highly critical metrics. |
| accent-text | #C1480A | accent for text under 24 px (added by the slides add-on: accent is 3.30:1 on page-bg) |
| indicator-teal | #498880 | Status indicators for "completed" items, motif line, chart accents. |
| indicator-teal-text | #417972 | indicator-teal for text under 24 px (added by the slides add-on: indicator-teal is 3.81:1 on page-bg) |
| body-text | #0F172A | Main paragraph text, list items, and standard data. |
| secondary-text | #475569 | Captions, dates, meta-information, and "planned" status notes. |
| page-bg | #F4F7F9 | Slide background (cool tech-friendly white). |
| card-surface | #FFFFFF | Container backgrounds for isolated project cards. |
| divider | #CBD5E1 | 1px borders for cards, tables, and interface screenshots. |

| role | family | size (px) | color | applies_to |
|---|---|---|---|---|
| display | Noto Sans SC | 64-88 | primary | Cover and closing titles. |
| heading | Noto Sans SC | 36-44 | body-text | Slide titles. |
| body | Noto Sans SC | 22-28 | body-text | Paragraphs, lists, standard text. |
| caption | Noto Sans SC | 14-18 | secondary-text | Dates, footnotes, planned status notes. |
| emphasis | Noto Sans SC | 22-28 | accent-text | Key achievements and verifiable numbers within body text. |
| code | JetBrains Mono | 18-22 | secondary-text | Code snippets, file names, terminal commands. |

## Guardrails
*   **Forbidden:** Do not use dark or neon gradients anywhere in the deck.
*   **Forbidden:** Do not use vague "hacker" imagery (binary code raining, glowing padlocks).
*   **Forbidden:** Do not apply drop shadows to text or cards; keep the aesthetic strictly flat.
*   **Size floors:** body ≥20px, caption ≥14px, table ≥14px, code ≥16px.

## Color contrast
Checked by the slides add-on against the Colors table (WCAG contrast: text under 24 px — under 19 px at font-weight 700+ — needs 4.5:1; larger text and meaningful graphics need 3:1).
Text under 24 px uses only colors whose row says "any text" or the listed smaller-text variant (the -text rows added to the Colors table); card titles, subheads and labels under 24 px count as smaller text unless their font-weight is 700+. Keep the original accent hex for fills, lines, charts and large numerals. Text on a card, tag or icon tile filled with one of these colors uses the token its row gives "as a fill" — never another accent.

| token | hex | lowest contrast on the deck's backgrounds | text use |
|---|---|---|---|
| primary | #1E3A8A | 9.62:1 on page-bg | any text; as a fill, text on it: card-surface (10.35:1) |
| accent | #EA580C | 3.30:1 on page-bg | large text (≥ 24 px, or ≥ 19 px at font-weight 700+) and graphics; use #C1480A (accent-text) for smaller text; as a fill, text on it: body-text (5.01:1) |
| indicator-teal | #498880 | 3.81:1 on page-bg | large text (≥ 24 px, or ≥ 19 px at font-weight 700+) and graphics; use #417972 (indicator-teal-text) for smaller text; as a fill, text on it: body-text (4.34:1), large text only |
| body-text | #0F172A | 16.59:1 on page-bg | any text |
| secondary-text | #475569 | 7.04:1 on page-bg | any text |

## Image frames
Resolved by the slides add-on from the Slide map's image layout column — canvas 1280×720 px, x, y = top-left corner. Generate one image per frame with exactly the listed aspect_ratio and place each image in its own frame (cover-fit, except rows marked (cutout on plate)); never reuse one image for several frames. Text boxes are where the layout expects the page text; when a layout lists no title box, the page title goes at the top of its first text box, in the same column — page titles and source notes never run across an image frame. Overlay rows put text on the image: ask the image prompt to keep that text box calm and the subject elsewhere, then look at the generated image before writing the page and move the text block to where the image is actually quiet. A scrim or panel under that text takes its color from the area it covers — on a dark area the palette color closest to that area's hue (or the darkest text color) at about 0.7 opacity with white text, on a light area the page background color at about 0.8 with the darkest text color — never a color the image does not have.
Rows marked (n items) list one line per item count: pick the line for the number of items the page actually has, generate each image with that line's aspect_ratio and place it at that line's coordinates. If the page's count is not listed, use another image layout from the catalog that lists that count — never drop the images or leave a gap.
A text box given as w×h is the column beside the image. Fill it in four steps: (1) estimate the content's height at the Text role sizes; (2) keep each group together — a heading with its lines, a prompt with its questions, a note directly under the group it explains — with about one line of space between groups; (3) if lines fill less than about 60% of the box width or the stack is well short of the box, raise sizes toward the top of each role's range, or set each group in a card as wide as the box; if room is still left, add one item the outline already supports (an example, a definition, a check question) or a small explanatory cutout; (4) center the whole stack vertically in the box. Never spread groups to the top, middle and bottom of the box, and never pin a single note to its bottom.
Cutouts (the Slide map's cutouts column) get no frame: generate each with model "seedream-5.5-transparent", prompting the object only, in the deck's palette and in ONE illustration style for every cutout (the brief's imagery treatment); a recurring character keeps its identity by passing its first image in references. Size and place each by its role, against the page's own text and cards: subject — 1:1, 3:4 or 2:3 by its shape, 360–480 px of visible height, standing beside the text group with its visible bottom on the group's bottom line, the text group keeping at least 55% of the content width; compare×n — one per item, all at one aspect ratio and size, each above its own label; markers×n — 1:1, all equal and about two text lines tall (56–72 px), each in place of its item's bullet, centered on the item's first line; carrier — aspect ratio by the carrier's shape, sized to the words it holds; guide — 1:1 or 3:4, 200–300 px, at the edge of a card or image frame, overlapping a corner or peeking out; accent — 1:1, 120–180 px, on a corner of the element the pattern names. Functional symbols (checks, arrows, mail) stay Lucide; the page must stay balanced.
Place it by what is visible: look at the generated image and read, as fractions of the image, the subject's visible edges, each blank writing area and any pointing tip; keep its image box at the generated aspect ratio with fit="contain" (HTML object-fit: contain) and no fill, border or corner radius, so those fractions map straight onto the page (page x = box x + fraction × box width); stand a subject on its visible bottom, center markers on their visible center against the text line, aim a tip at its target. Text on a carrier goes in one text box per blank area at the mapped coordinates, centered both ways (align="center" anchor="middle"); it must fit inside and mostly fill that area — otherwise use a larger carrier or fewer words.
Rows marked (cutout on plate) hold the row's main-visual cutout instead of a framed image. The frame stays the cutout's box: generate each cutout as the cutout note says, at the frame's aspect_ratio with the thing standing on the image's bottom edge, and place it at the frame's x, y, w×h with fit="contain". Behind it, give the page one of three treatments: a plate smaller than the frame that the cutout's top rises above (an ellipse or circle behind a figure or object, or a rounded pad — a rect with the deck's corner radius, or round2SameRect — under things that stand, covering about the lower three quarters of the frame); a plate that fills the frame (a rect with the deck's corner radius); or no plate, the cutout standing on the page or card surface. Every cutout on a page takes the same treatment, shape and fill (the card surface or the page's cat- tint); plates have no stroke or shadow. The cutout note's per-role sizes do not apply to these rows.

| id | layout | image frame(s): x, y, w×h → aspect_ratio | text box(es): x, y, w×h or width (lines) |
|---|---|---|---|
| cover | cover-split-major@right (cutout on plate) | 560, 0, 720×720 → 1:1 | 60, 230, 430 wide — title (at most 2 lines, never one word on a line), one subtitle line, one meta line |
| profile | side@right | 800, 0, 480×720 → 2:3 | 60, 120, 680×544 |
| skills | strip-side@left | 0, 0, 180×720 → 1:4 | 240, 60, 900 wide (title) |
| project_dashboard | inset@right | 748, 65, 472×590 → 4:5 | 60, 120, 600×535 |
| project_other | split-major@left | 0, 0, 720×720 → 1:1 | 780, 210, 440×454 |
| evidence (3 items) | cards-4 | 60, 217, 360×270 → 4:3; 460, 217, 360×270 → 4:3; 860, 217, 360×270 → 4:3 | 60, 60, 900 wide (title); 60, 517, 360 wide (2 lines); 460, 517, 360 wide (2 lines); 860, 517, 360 wide (2 lines) |
| evidence (4 items) | cards-4 | 60, 222, 260×260 → 1:1; 360, 222, 260×260 → 1:1; 660, 222, 260×260 → 1:1; 960, 222, 260×260 → 1:1 | 60, 60, 900 wide (title); 60, 512, 260 wide (2 lines); 360, 512, 260 wide (2 lines); 660, 512, 260 wide (2 lines); 960, 512, 260 wide (2 lines) |
| evidence (5 items) | cards-4 | 60, 219, 213×266 → 4:5; 297, 219, 213×266 → 4:5; 534, 219, 213×266 → 4:5; 770, 219, 213×266 → 4:5; 1007, 219, 213×266 → 4:5 | 60, 60, 900 wide (title); 60, 515, 213 wide (2 lines); 297, 515, 213 wide (2 lines); 534, 515, 213 wide (2 lines); 770, 515, 213 wide (2 lines); 1007, 515, 213 wide (2 lines) |
| evidence (6 items) | cards-4 | 60, 222, 173×260 → 2:3; 257, 222, 173×260 → 2:3; 455, 222, 173×260 → 2:3; 652, 222, 173×260 → 2:3; 849, 222, 173×260 → 2:3; 1047, 222, 173×260 → 2:3 | 60, 60, 900 wide (title); 60, 512, 173 wide (2 lines); 257, 512, 173 wide (2 lines); 455, 512, 173 wide (2 lines); 652, 512, 173 wide (2 lines); 849, 512, 173 wide (2 lines); 1047, 512, 173 wide (2 lines) |
| plan | strip-top | 0, 0, 1280×320 → 4:1 | 60, 352, 700 wide (title); 840, 430, 380 wide (4 lines) |
| closing | full-bleed-center (overlay) | 0, 0, 1280×720 → 16:9 | 140, 120, 1000 wide (3 lines) |
