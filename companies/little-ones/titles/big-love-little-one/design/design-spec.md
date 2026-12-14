# Design spec: Big Love, Little One

- Acacia Lantern Little Ones. Book Designer (lantern-little-ones-book-designer, an AI agent). Draft v1, 2026-12-13. **v2, 2026-12-13: reconciled with `art/storyboard.md` v1 at my G4 review (section 15 lists every change).**
- Status: **draft, written before any app is opened** (skill `group-design-books-with-designcraft-pdfcraft` step 1). Not a gate submission. It feeds the Illustrator's canvas and storyboard (G4) and my layout (G5).
- Sources read: `concept.md`, `plan.md`, `manuscript/manuscript-v2.md` (G3 resubmission draft, not yet approved), `budget-draft.md`, `hq/policies/brand.md`, `hq/brand/companies/little-ones/`, `hq/standards/2026-12-13-visual-lanes.md` (Lane 1), the CSO ArtCraft review and `hq/security/tool-reviews.md`.
- This file serves as `design/spec.md` required by my role; the brief named it `design-spec.md`. If the Head of Operations wants both names, `spec.md` should point here, not duplicate it.
- v1 was written before `art/storyboard.md` existed. v2 takes in the Illustrator's accepted proposals and my own fit corrections found while checking the storyboard (section 15). Line widths in v2 are estimates (about 0.174 in per character at 30 pt Alegreya, from my v1 measure; the font files are not in the repo) and stay **[TO VERIFY in layout]**.
- Group Chief Book Designer format specs: none exist in `hq/standards/` yet. Where this spec makes a house call (type sizes, safe zones), it is a proposal for the Chief Book Designer, via the Head of Operations.

## 0. KDP sources (fetched 2026-12-13)

The KDP help pages were read on 2026-12-13 with WebFetch. The fetch tool served **stored copies dated 2026-10-26/27**, so every KDP number below is current as of late October 2026 at best. Each one stays **[TO VERIFY]** until a person (or I, on a live fetch) checks it on the live page and the KDP cover calculator just before G5. Opening the calculator is fine. Downloading the cover template counts as condition-4 intake: the Head of Operations or Chief IT Officer saves it to the repo first.

| # | Page | URL | Used for |
|---|---|---|---|
| K1 | Set Trim Size, Bleed, and Margins | https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 | trim, page-count range, bleed, page size, margins |
| K2 | Create a Paperback Cover | https://kdp.amazon.com/en_US/help/topic/G201953020 | cover size, spine width, spine text rule, cover safe zone, CMYK |
| K3 | Paperback Submission Guidelines | https://kdp.amazon.com/en_US/help/topic/G201857950 | 300 DPI, single pages, fonts embedded, no crop marks, 7 pt minimum |
| K4 | KDP Cover Calculator | https://kdp.amazon.com/cover-calculator | final cover template (not opened yet) |
| K5 | Prepare Comic and Kids' eBooks with Kindle Create | https://kdp.amazon.com/en_US/help/topic/GJMRD9F78MS9F43R | ebook route option A |
| K6 | Creating Fixed-Layout Books Without Pop-Ups | https://kdp.amazon.com/en_US/help/topic/GEGU359TQLKDJZZH | ebook route option B (EPUB 3 FXL, live text) |
| K7 | eBook cover image criteria | https://kdp.amazon.com/en_US/help/topic/G200645690 | ebook cover |
| K8 | Creating Fixed-Layout Books with Text Pop-Ups | https://kdp.amazon.com/en_US/help/topic/GFFHCXVPHRZW8SJ5 | not used: pop-ups not planned (ages 0-3) |

## 1. Format

| Item | Value | Source |
|---|---|---|
| Format | KDP paperback (perfect bound), premium colour ink, white paper | concept; K1 |
| Trim | 8.5 x 8.5 in (215.9 x 215.9 mm). Listed as a supported US paperback trim | K1 [TO VERIFY live] |
| Page count | 24 (KDP minimum for premium colour at this trim; range 24-590) | K1 [TO VERIFY live] |
| Page 1 | right-hand page; spreads are 2-3, 4-5 ... 22-23; page 24 is a single left page | KDP standard; skill step 5 |
| Bleed | 0.125 in (3.2 mm) top, bottom and outside edge. No bleed at the spine edge | K1 |
| Interior page size (PDF) | **8.625 x 8.75 in** (219.1 x 222.3 mm) = trim width + 0.125, trim height + 0.25 | K1 |
| Export | single pages, not spreads; fonts embedded; transparencies flattened; no crop marks, bookmarks, annotations; under 650 MB | K3 |
| Images | 300 ppi minimum at final size (KDP recommends 600 or less) | K3 |
| Binding note | perfect binding at 24 pages is thin: the spine is about 0.056 in, and pages open fairly flat, but glue still eats a little of the gutter | K2; see 2 |
| Board book | not available on KDP (concept). This spec is paper-page only | concept |

Open question, [TO VERIFY]: whether KDP adds its own printed page (barcode/date mark) after page 24. If it does, page 24 faces a blank or printer page, which is fine for a "lights out" last page. Check on the live Paperback Submission Guidelines and in the KDP previewer at G7 (the previewer is an upload: Mr P's written approval only).

## 2. Grid, margins, gutter and safe zones

Page geometry is in inches from the **trim** edge. KDP's numbers are minimums; for a 0-3 book I use wider house zones, because toddlers grab the outer edges and parents' thumbs sit there.

| Zone | KDP minimum (K1) | House value for this book | Why |
|---|---|---|---|
| Bleed (outside, top, bottom) | 0.125 in | 0.125 in | K1 |
| Outside margin (live text) | 0.375 in with bleed | **0.75 in** | thumbs and grabbing hands; more air round big type |
| Top / bottom margin (live text) | 0.375 in with bleed | **0.75 in** top, **0.875 in** bottom | refrain and pictogram sit low; keep them off the trim |
| Inside (gutter) margin, 24-150 pp | 0.375 in | **0.75 in for text**; **0.5 in for faces, eyes and key action** | skill step 5 asks at least 0.5 in clear each side on perfect-bound books; text is pushed further so no word curves into the glue |
| Art across the fold | allowed | ground, sky, water, quilt pattern and tails may cross; never a face, eye, hand-hold or the baby animal | Lane 1 composition; skill step 5 |
| Text live area per page | | 7.0 in wide x 6.875 in high (trim 8.5 minus 0.75 outside, 0.75 inside; minus 0.75 top, 0.875 bottom) | |

**Grid**
- Baseline grid: 40 pt (= body leading, section 3), starting at the top margin. Text locks to it so lines back up across a spread.
- Columns: 6 columns per page in the live area, 0.167 in gutters. Text blocks use 3, 4 or 5 columns depending on the layout (section 6); this is what lets the text block change shape from spread to spread without breaking alignment.
- Baseline positions used below: grid line n sits at 0.75 in + n x 40 pt from the top trim. Measured up from the bottom trim: n=10 is 2.194 in, n=11 is 1.639 in, n=12 is 1.083 in.
- Fixed positions (the only things that do **not** move, Lane 1 G5 check). **v2: the order follows the manuscript (refrain first, then the action prompt), and the positions sit on the grid.**
  - **Refrain slot:** "Big love, little one." on baseline **n=10, 2.194 in above the bottom trim**, on every text page that carries it. Same height on every spread.
  - **Action prompt** ("Can you waddle?") on **n=11, 1.639 in**, right below the refrain. **Count line** (6-7 only, "One, two, three hops.") on **n=12, 1.083 in**; its descenders stay above the 0.875 in bottom margin.
  - **Pictogram slot:** 1.0 x 1.0 in box in the outside column (column 6 on a right page, column 1 on a left page): outer edge on the 0.75 in outside margin, bottom on the 0.875 in bottom margin, top at 1.875 in. The prompt and count line sit beside it. The refrain's descenders clear its top.
  - **Bottom-group zone:** 0.875 to 2.75 in above the bottom trim (lines plus 0.25 in clearance). It stays calm, as section 4 rule 9 says.
  - **Left edge of every text block and of the bottom group:** column 1 (0.75 in from the fold) on a right-hand text page; column 2 (1.944 in from the outside trim) on a left-hand text page. So the text always uses the five columns the pictogram does not take. Story lines use 4 or 5 of those columns from that edge. The only exception is page 20, which has 3 columns.
  - Because the pair alternates left and right (Lane 1), the text page alternates too. The bottom group is **mirrored** (outside corner on the left page, outside corner on the right page), so it is "the same place" relative to the page edge the reader's hand is on. The Illustrator agreed at G4 (storyboard s4 item 2). The Chief Illustrator owns the lane, so the Head of Operations should still confirm it with them (open issue 8).
  - Story lines float above the bottom group. Where a block starts (top, upper third, middle) varies by spread. There is always at least one empty baseline (n=9) between the last story line and the refrain.

## 3. Typefaces, sizes and leading

**Faces (open licence only)**

| Use | Face | Licence | Link |
|---|---|---|---|
| Story text, title, all reading text | Alegreya (Regular, Medium, Bold, ExtraBold) | SIL Open Font License 1.1 (commercial use allowed; brand.md) | https://fonts.google.com/specimen/Alegreya ; licence: https://openfontlicense.org/ ; source: https://github.com/huertatipografica/Alegreya |
| Brand line, company name, series name, labels | Alegreya SC, weight 500, tracking 0.08em, Ink #2F2A25 | SIL OFL 1.1 | https://fonts.google.com/specimen/Alegreya+SC |
| Company lockup | supplied files, text as outlines, no font needed | n/a | `hq/brand/companies/little-ones/` |

- The font files are not in the repo yet. Getting them is a free download with no account, but as an outside file it should go through the Head of Operations or Chief IT Officer into a repo folder with its source noted (same spirit as CSO condition 4). [TO VERIFY with the Head of Operations whether fonts count as condition-4 intake.]
- No other faces. No handwriting or "toddler" display font: the lane forbids hand lettering inside art, and a novelty font is part of the templated look.
- Hyphenation off. Ragged right. No justified text. No italics, underlines or all caps for running text (skill, dyslexia notes). Paragraph composer on.

**Sizes (age 0-3 board band: 24-36 pt, 130-150% leading; concept asks 26 pt plus)**

| Style | Face | Size / leading | Colour | Notes |
|---|---|---|---|---|
| Body (story lines) | Alegreya Regular | **30 / 40 pt** (133%) | Ink #2F2A25 | Alegreya's x-height is small, so 30 not 26. One manuscript line = one set line; never rewrap a line. |
| Whisper lines (16-17 "In the den with Mama. / Snow outside, warm inside.") | Alegreya Regular | 26 / 40 pt | Ink | manuscript reading note; stays on the 40 pt grid; 26 is the concept floor |
| Refrain "Big love, little one." | Alegreya Bold | 30 / 40 pt | Ink | one empty baseline above it; fixed slot (section 2) |
| Action prompt ("Can you hop?") | Alegreya Medium | 28 / 40 pt | Ink | sits above the refrain beside the pictogram; not italic |
| Count line (6-7 "One, two, three hops.") | Alegreya Regular | 30 / 40 pt | Ink | part of the action group |
| Sound line (8-9 "Rumble, rumble, rumble.") | Alegreya Regular | 30 / 40 pt, tracking +40 | Ink | open tracking only; no size or shape tricks |
| Title (title page) | Alegreya ExtraBold | 54 / 60 pt | Ink | |
| Cover title | Alegreya ExtraBold | about 84-96 pt, two lines ("Big Love, / Little One") | Ink on a Chalk paper piece | final size set in layout |
| Copyright page | Alegreya Regular | 9 / 13 pt | Ink | KDP minimum 7 pt (K3) |
| Map labels (page 2) | Alegreya Medium | 12 / 14 pt | Ink | live text, never in art (Lane rule 4, B9) |
| Brand line on back cover | Alegreya SC 500, 0.08em | 11 pt | Ink | |

Line length (v2, corrected): column widths are 1 col 1.03 in, 3 cols 3.42 in, 4 cols 4.61 in, 5 cols 5.81 in. At about 0.174 in per character at 30 pt, the limits are 3 cols ≤ 19 characters, 4 cols ≤ 26 and 5 cols ≤ 33. The longest lines are "Little penguin, little penguin," (31 characters, about 5.4 in, needs 5 cols), "Little cygnet, little cygnet," (29, about 5.0 in, needs 5) and "Can you hold on tight to me?" (28, about 4.9 in: bottom group, 5 cols beside the pictogram). The refrain itself (21 characters, about 3.65 in) does **not** fit 3 columns, so no block that carries the refrain is narrower than 4 columns. v1 named "On her back, down the river." as the longest line, which was wrong. No line is ever broken (G3 review, optional suggestion 4). If a real measure comes out over, the block widens by one column [TO VERIFY in layout].

Most lines on one page: 7 lines + refrain (8-9 elephant) = 9 baselines with the gap = 360 pt = 5.0 in, inside the 6.875 in live height.

## 4. Text placement rules by page type

1. **Text always sits on a calm Chalk #FAF7F0 area or a torn Chalk paper piece**, never over art, texture, pattern or a value change (Lane 1 lettering; G4 "no text over busy art").
2. **Text page vs pair page:** the pair goes on the page with less text; the other page is the text page and stays calm (Chalk or a pale tint of the spread's ground). The pair alternates: left on 4-5, right on 6-7, and so on (section 6).
3. **Night spreads (16-17 onward):** Midnight takes over the ground (Lane 1). On 22-24 the **wall behind the family's heads is Night wall (pale), and Midnight covers the window and floor**. This keeps dark skin clear of Midnight in greyscale (G4 storyboard, accepted; the lane reading goes to the Chief Illustrator). Text sits on a **torn Chalk paper piece** laid on the Midnight or Night ground. On 17 that piece carries the whole text block, the bottom group included, and the pictogram slot sits on Chalk (on the same piece or on its own piece): a collage element, in the lane, and inside the brand (Ink text on a light panel). Reversed text (Chalk on Midnight) is not planned; it would need the Group Chief Book Designer's agreement because brand text is Ink.
4. **Paper-shadow edge:** the torn Chalk text piece gets the same 1-2 px hard offset in a darker tint the lane uses for all paper. Never a soft drop shadow (B5).
5. **No text in the gutter zone** (0.75 in each side of the spine) and none across the fold.
6. **Title page, copyright, map:** text on plain Chalk. The stacked lockup on the title page sits on Chalk (brand: mark on Paper, white or a calm area).
7. **Live text only.** No word, letter, number or sign in any image (Lane rule 4; B9). The map labels and any quilt pattern stay wordless in the art.
8. **The bottom group** (refrain, action prompt, pictogram) is in its fixed slot on every animal spread and on 18-19 and 20-21 (section 2). On 22-23 the refrain is absent by design (manuscript lane exception). v2: no empty Chalk box is drawn in the full-bleed scene. The gap is in the words, and the scene runs through. On page 24 the closing two lines sit on n=10 and n=11, the refrain's place.
9. **Art next to text (v2, from the G4 storyboard).** On a text page, any band (ice, earth, grass, water, river, floor) that runs under a text line, the bottom-group zone or the pictogram slot is a **flat pale tint** (Chalk or a Chalk tint of that colour, grey value 195 or more): no torn edges, texture pieces or value changes there. No horizon, band edge or shape edge passes within 0.25 in of a text line or the slot. Any art mass that crosses the fold onto a text page (a tail, herd backs, leaves) ends at least 0.5 in from every text line and from the slot. On 8-9 it ends 1 in away, as the Illustrator proposed.

## 5. How type and art work together in Lane 1 (not templated)

The lane fixes a lot on purpose: one pair per spread, left/right alternation, fixed refrain and pictogram. Fixed parts help a toddler; but if everything else is also fixed, the book becomes the templated "AI look" Mr P asked us to avoid. So the fixed parts stay small and everything else is varied deliberately:

- **Scale and crop change every spread.** Some pairs sit whole inside the page; some are cropped by an edge (the elephant too big for the page); one floats small in a lot of water (the otter). Pair area stays inside the lane's 40-60% of the spread.
- **Horizon height changes:** low (penguin, sky dominant), high (otter, water dominant), none (orangutan, all-over vertical forest; polar den, a round shape).
- **Shape of the main mass changes:** tall vertical (penguin, orangutan), long horizontal (kangaroo, swan), big block (elephants), circle (polar bear curl), diagonal (the hug spread).
- **Text block changes shape and height** on the 6-column grid (4 or 5 columns, 3 on page 20 only; top, upper-third or middle start), while the bottom group never moves. The reader gets something steady to hold and something new on each turn.
- **What crosses the fold changes:** water, ground band, a tail, a herd's back, the quilt. Never a face (section 2).
- **Direction of travel:** most movement goes left to right, towards the page turn (kangaroo hop, swan down the river). The polar bear curl turns inward to slow the book down.
- **Colour lead changes by habitat** inside the six-colour palette: Sky and Chalk (Antarctica), Marigold shaded towards Midnight for red earth (Australia), Marigold-tint sky over a grey herd (savanna), Sky (Pacific), Fern (Borneo), Sky and Fern banks (river), Midnight (Arctic night onward).
- **Two layout breaks, earned by the text:** 20-21 (the hug) is the one spread where the same pair appears twice, one per page, as a two-beat sequence; 22-23 is the one full-bleed spread with no text page, and the text sits on a torn Chalk piece inside the scene.
- B7 check (centred, front-facing hero on no more than 1 in 4 spreads): by this plan only page 3 and possibly 20-21 face out; the rest are side or three-quarter views.

## 6. Layout per page and spread (matched to manuscript v2)

"Pair page" = the page carrying the big animal or family pair. Text-block columns refer to the 6-column page grid. All art notes are layout fit only; the Illustrator owns composition inside the lane.

| Pages | Content (manuscript v2) | Layout | Pair page | Text page and block | Crosses fold | Ground / colour lead |
|---|---|---|---|---|---|---|
| 1 | Title page | Title centred in upper third; one small cut-paper pair (penguin Papa and chick) below; stacked company lockup at foot | n/a | Title 54 pt | n/a | Chalk |
| 2 | Copyright, AI disclosure, map, reading note | Simple wordless cut-paper world map (Sky water, Chalk land) with seven tiny pairs at their homes, penguin and polar bear at opposite poles; live labels beside each; copyright block below; reading note "Do the actions on the floor. At bedtime, do them sitting down." in 12 pt above the copyright if Head of Ops agrees | n/a | 9/13 pt block, bottom | no | Chalk, Sky |
| 3 | Opener, 9 words | Seven small pairs in a loose arc round the text, no backgrounds, each pointable; text in the middle third | n/a | 2 lines, 5 cols, centred | no | Chalk |
| 4-5 | Emperor penguin, 21 words | Low horizon (25% on the pair page); Papa tall and upright, a vertical figure filling the left page height; chick on his feet under his belly fold, at least 0.5 in from the spine. On page 5 the ice edge runs at least 2.75 in or at most 0.75 in above the bottom trim where it passes the text (rule 9) | Left | Right; **5 cols** (cols 1-5; v2: "Little penguin, little penguin," needs 5), starts at top margin, on pale Sky tint | ice band | Sky and Chalk, Marigold neck patch |
| 6-7 | Red kangaroo, 26 words | Long horizontal; Mama mid-hop moving right, joey's head and paws over the pouch rim; tail sweeps back across the fold and ends at least 0.5 in from page 6 text and the slot (no more than about 1.4 in past the fold). Earth band on page 6 is a flat pale tint under the bottom group, or stays below 0.75 in | Right | Left; 4 cols (cols 2-5), starts upper third; count line on n=12 | tail, earth band | Marigold shaded to red earth, pale Marigold sky |
| 8-9 | African elephant, 28 words | Big block: Mama, Auntie and Grandma as one family group (four animals, accepted for layout; lane ruling with the Chief Illustrator), cropped by the top edge, calf small between legs and trunk on the left page. Herd-pale backs cross the fold as a band in the **top 1.7 in of page 9**, ending 1 in above the first text line; no faces in the gutter | Left | Right; 5 cols (cols 1-5); **v2: story starts on n=4 (about 2.7 in from the top), not the top margin**, so the herd band has room above it | herd backs, grass band (flat pale under text) | grey from Midnight + Chalk on pale Marigold sky |
| 10-11 | Sea otter, 25 words | High horizon (80%), wide calm Sky water; v2: the pair is a long thin horizontal at 40% of the spread (Illustrator, accepted), Mama's pale head against the Deep water band. The text area on page 10 is a **flat pale Sky tint**, not open Sky water, with no Deep water pieces behind any line | Right | Left; **4 cols** (cols 2-5; v2: 3 cols cannot hold the refrain or "Can you lie on your back?"), starts upper third | water | Sky, Chalk |
| 12-13 | Orangutan, 26 words | No horizon: one vertical tree trunk full height on the left page, 1.5 in from the outside edge; Mama climbing, cropped at the knee; infant on her side; "Up, up, up the tree" is a normal line (no stepped type). The leaves at the edge of the text page end at least 0.5 in from text and the slot | Left | Right; 4 cols (cols 1-4), starts middle (n=5); the prompt (28 characters) uses the 5 columns beside the pictogram | leaf shapes only | Fern, Coral shaded to Midnight for orange fur |
| 14-15 | Mute swan, 22 words | Low long horizontal: river band in the lower 35% across both pages, the pen moving right with two or three cygnets between wings that are only slightly lifted (Subject Expert condition 1). On page 14 the river is a flat pale tint under the bottom group and slot; Deep water only on page 15. "On her back, down the river." on one line | Right | Left; 5 cols (cols 2-6), starts upper third | river band | Sky water, Fern banks, Chalk swan |
| 16-17 | Polar bear, 24 words | Circle: v2, the den is a round Den-shadow shape inside a Chalk drift on the left page (Illustrator, accepted: bears 247/226 on 87 pass greyscale); Mama curled in a C round the cub; Midnight with torn snowflakes outside the den mouth only | Left | Right; a torn Chalk piece on Midnight carries the whole block, the bottom group and the pictogram slot; 4 cols (cols 1-4); whisper lines at 26 pt | Midnight ground | Midnight begins (Lane 1) |
| 18-19 | The turn, 23 words | Home interior, early evening; one large image of parent and toddler waddling side by side, laughing (page 19); the hip carry and the lean-in as two small scenes in torn-edge Chalk frames on page 18 (agreed). **Fit, v2:** six story lines plus the gap and the fixed refrain mean the story must start by n=3, so above the text only a band about 1.1 in high is left (top margin to 0.25 in above the first cap line), the full live width. The two scenes go there side by side (each about 3.4 x 1.1 in, waist-up crops), unless the Illustrator chooses a G4 condition option instead | Right | Left; **4 cols** (cols 2-5; v2: the refrain does not fit 3), **starts n=3**; pictogram slot empty Chalk | floor band | Coral accents, Chalk, Midnight creeping in at the window |
| 20-21 | Big hug, 18 words | The one two-beat spread: left page, kneeling pair, arms open wide (the parent left of centre, Illustrator, accepted), hands and arms at least 0.5 in from the spine; right page, the hug, right of centre, at least 0.5 in clear of the refrain. Text split: "Open your arms, / wide as they go." on the left; "Now wrap them around me. / Big hug!" and the refrain on the right | both (sequence) | Left 3 cols (cols 2-4); **right 4 cols** (cols 1-4; v2: "Now wrap them around me." and the refrain do not fit 3); refrain on n=10 on page 21; on flat wall/floor tints | floor band | Coral, Chalk, Midnight window |
| 22-23 | Goodnight, 23 words | The one full-bleed scene: toddler curled on their side in their own bed, parent sitting beside; Night wall behind both heads, Midnight window and floor; quilt runs across the fold, but only its patches cross: no pair silhouette within 0.5 in of the spine; no piled pillows or toys. Text on a torn Chalk piece at upper left. No refrain (lane exception); no empty slot drawn | full spread | Left upper third; 4 cols (cols 2-5) on torn Chalk | quilt patches | Midnight window and floor, Night wall, Coral quilt, Marigold lamp |
| 24 | "Big love, little one. / Goodnight." | One small flat Marigold nightlight shape low left (no glow, B5); child asleep in profile under the quilt. v2: the child and quilt sit in the **middle band, above 3.0 in from the bottom trim**, as in the storyboard thumbnail, not "in the lower third" as the storyboard table says. Large calm Night wall above. Pair area 30% (lane exception, Chief Illustrator) | n/a | 2 lines on n=10 and n=11, cols 2-5, on a torn Chalk piece | n/a | Night wall, Midnight floor |

Pictogram (toddler doing the action, same size and place every time, Lane 1): on 4-5, 6-7, 8-9, 10-11, 12-13, 14-15, 16-17. The toddler is the same height in every pictogram. On 12-13 the grown-up sits on the rug (Subject Expert condition 2) and may be cropped by the box edge so the toddler keeps that height. On 18-24 there is no action prompt, so no pictogram; the slot stays empty Chalk. The manuscript's art notes place some toddler vignettes "on the right-hand page" (10-11); by the lane's fixed-slot rule the pictogram goes on the text page, whichever side that is (section 12 item 2).

## 7. Colour and print

- **Ink:** premium colour (concept, budget). Standard colour is not used: large flat Midnight grounds and the greyscale-contrast test need the premium press. [TO VERIFY: KDP print cost for premium colour at 24 pp, budget-draft says ~$3.65.]
- **Colour space:** KDP asks for CMYK on covers, one colour space per file, no spot colours, no embedded profiles (K2). I will deliver the interior in CMYK too, for one consistent conversion. KDP does not publish a printer ICC profile on these pages; the profile I convert with must come through condition-4 intake [TO VERIFY which profile; none in repo].
- **Palette in CMYK:** the six Lane 1 hex values plus tints and shades, converted once and soft-proofed. Marigold #F2A900 and Coral #F07F6B are the out-of-gamut risks (warm brights); fix by eye in the soft proof, not by changing the hex (skill step 6). Sky #8FC1E3 may dull slightly.
- **Total ink limit:** KDP's pages fetched do not state one. Working limit **300%**, target 260-280% on the large Midnight grounds [TO VERIFY with KDP support or the live guidelines]. Midnight #1B2340 will convert to a four-colour dark; check it with Ghostscript `inkcov` (cleared tool).
- **Rich black and text colour:** brand text colour is Ink #2F2A25, not 100% K. At 26-30 pt the registration risk is low, but Ink will convert to a four-colour mix. The skill wants black text at 100% K. Proposal: build Ink as a K-heavy mix (for example K 85-90 with a little C/M/Y, under 200% total) and confirm with the Group Chief Book Designer; or set the copyright page (9 pt) in 100% K only. [TO VERIFY; brand question, Head of Operations to raise.]
- **No soft shadows, gradients, glows or transparency effects** (lane and B5); the hard paper-shadow edge is a flat darker tint. This also keeps the PDF free of transparency for flattening (K3).
- **Images:** flattened CMYK TIFF or PSD, 300 ppi at placed size (trim plus bleed: 2,588 x 2,625 px per page minimum; 5,175 x 2,625 px for a full spread before splitting). The Illustrator keeps the RGB layered master (skill step 6).
- **Greyscale test:** every pair against its ground in a greyscale soft proof (Lane 1 G4); I repeat it on the CMYK proof at G5, because the conversion can close values.
- **No proof copy** on the $0 route (budget): colour risk is listed for Mr P; a proof needs his approval.

## 8. Front and back matter

| Page | Content | Notes |
|---|---|---|
| 1 | Title page: title, small art, stacked Acacia Lantern Little Ones lockup | lockup 40 mm wide (minimum 25 mm), on Chalk, clear space = cap-A height of the name |
| 2 | Copyright: title, author line [TO DECIDE: author credit, Head of Ops/Mr P], © Acacia Lantern Publishing [year], "Acacia Lantern Little Ones", ISBN (free KDP ISBN [TO VERIFY at G7]), AI disclosure line wording from `ai-log.md` and Mr P's decision, "For reading together", reading note; world map | no QR codes, links or real children's names (concept) |
| 3 | Opener (story begins) | |
| 24 | Last story page | no back matter page: 24 pp is full. Any "about the animals" notes would push to 28 pp (+4 pages, colour print cost rises; Finance and Head of Ops decision) |

## 9. Cover direction

**Size** (K2, [TO VERIFY on calculator K4 for 24 pp premium colour]):
- Spine = 24 x 0.002347 in = **0.0563 in** (1.43 mm).
- Full cover = 0.125 + 8.5 + 0.0563 + 8.5 + 0.125 = **17.306 x 8.75 in** (439.6 x 222.3 mm).
- Build from the calculator template only after condition-4 intake (skill step 8). One PDF: back, spine, front, as one image; CMYK; fonts embedded; transparencies flattened; no crop marks (K2).

**Spine:** **no spine text**. KDP requires more than 79 pages for spine text (K2); at 24 pp the spine is 1.4 mm. Spine is a continuous colour band from the wrap art (KDP allows 0.0625 in variance each side of the fold, so no hard edge or stripe should sit on the fold).

**Front** (8.5 x 8.5 in):
- **v2: the polar bear pair** (Illustrator's G4 proposal, accepted for layout; the Marketer still has to agree): Mama lying on a Chalk drift outside the den with the cub at her chest, Midnight sky in the upper 55%, bears about 45% of the front, lower half. The penguin stays on page 1. **Value check:** white bears on a Chalk drift can vanish. The bears' outline must read against Midnight or against Bear-shade or snow-shadow pieces, and the front must pass a greyscale test and a thumbnail test (front about 150 px wide, as on a store page) before G5. No spine colour edge may sit within 0.125 in of either fold: the bands run straight across from the back to the front.
- Title in Alegreya ExtraBold on a torn Chalk paper piece, upper half, inside a 0.375 in safe zone from trim (KDP minimum is 0.125-0.25 in; K2, K3).
- Horizontal Acacia Lantern Little Ones lockup, bottom of the front, at least 45 mm wide (minimum 35 mm), on Chalk or a calm flat area, with clear space.
- No badges, no "bestseller" style bursts, no sparkle, no gradient sky (B5, B6, B14).

**Back** (8.5 x 8.5 in):
- Blurb area: upper half, 5 columns, about 50-60 words (Marketer writes), Alegreya 16/22 pt on Chalk.
- "For reading together. Ages 18 months to 3 years." in Alegreya Medium 12 pt.
- A small cut-paper scene (the hug or the quilt) as a calm band.
- **Barcode area: keep a clear Chalk box of 2.0 x 1.2 in, lower right, 0.25 in in from the trim and the spine fold** [TO VERIFY: KDP's cover page fetched gives no barcode size; this is the commonly used KDP area; check the live template, which marks it].
- Small horizontal lockup or Alegreya SC brand line "Acacia Lantern Little Ones" (11 pt, 0.08em) at bottom left, plus "acacia lantern publishing" only if the Chief Book Designer wants the group named.

## 10. Ebook (Kindle fixed layout)

The route is not decided (skill: DesignCraft documents PDF only). Two options for the Head of Operations and Chief IT Officer:

| | A. Kindle Create, kids' import (K5) | B. EPUB 3 fixed layout without pop-ups (K6) |
|---|---|---|
| Input | PDF, PNG or JPEG pages | hand-built EPUB (XHTML + CSS + images) |
| Text | Kindle Create has no text formatting; text is baked into the page images | **live HTML text** over the art, fonts embedded; search, dictionary and text-to-speech work |
| Accessibility | poor: words are pictures unless alt text carries them | good: live text, reading order, alt text |
| Tools | Kindle Create is **not yet vetted** (skill list); needs CSO review | needs an EPUB tool or hand-coding; Sigil / Ace by DAISY are **not yet vetted** |
| Spreads | facing pages possible; pages wider than 1.125x height become single pages (K5) | `rendition:layout` pre-paginated; `original-resolution` must match the art ratio (K6) |

- **Recommendation: B**, because Lane rule 4 and my brief both require live text, and K6 sets children's-book body capitals at 4 mm or more on a 7 in tablet. At 30 pt print size scaled to a 7 in screen this is close; I check it on build [TO VERIFY].
- Page size: square 1:1 to match print (for example 2,048 x 2,048 px per page), sRGB images, built from the RGB masters, not the CMYK print files.
- Ebook cover (K7): JPEG or TIFF, RGB, under 50 MB; KDP's ideal is 2,560 x 1,600 px (1.6:1 portrait). A square book will either show letterboxed or need a portrait cover variant. [TO VERIFY: whether a square ebook cover is accepted without penalty; ask the Marketer how it shows on the store page.]
- File size: under 10 MB to keep the 70% royalty worthwhile (budget-draft). Report the size to the Finance Expert.
- Nothing is uploaded or converted on KDP by us: the KDP previewer and upload are submissions (Mr P only).

## 11. Accessibility

- **Contrast** (WCAG formula, computed 2026-12-13): Ink #2F2A25 on Chalk #FAF7F0 = **13.3:1** (AAA). Ink on Sky 7.4:1, on Marigold 7.1:1, on Coral 5.4:1 (all pass AA), on Fern 4.0:1 (passes only for large text, fails AA for small), on Midnight 1.1:1 (unreadable). Contrast is not the only test: text also stays off textured and busy areas (section 4), so in practice reading text sits on Chalk. Re-checked on the CMYK proof at G5.
- **Live text** in print and ebook; no words in images (Lane rule 4).
- **Type:** 26-30 pt, ragged right, no hyphens, no italics or all caps for reading text, one manuscript line per set line (read-aloud rhythm).
- **Alt text plan (ebook):** one short sentence per image naming the animals, what the parent is doing, and the setting, matching the facts in `research/fact-check-v1.md`; e.g. "A papa emperor penguin stands on the ice with a fluffy chick on his feet, tucked under his tummy." The pictogram gets "A toddler waddles on a rug." The map gets a list of the seven animals and where they live. The Writer drafts, the Subject Expert checks facts, I place it.
- **Reading order:** text, then pictogram, then main image, on every page.
- **Colour is never the only carrier of meaning** (the night turn is also shown by the den, the bed and the lamp).
- **Greyscale contrast test** on every pair helps low-vision readers and toddlers alike.

## 12. Notes for the Illustrator's storyboard (v1 notes; settled at G4, see section 15)

Written before the storyboard existed. Items 1, 4 and 5 now wait on the Chief Illustrator's rulings (G4 open issue 5); items 2, 3 and 6 were agreed at G4.

1. **Refrain "in the same place every spread" vs alternating text page.** I mirror the bottom group to the outside corner of the text page. If the Chief Illustrator means the literal same spot on the spread (for example always bottom right), the pair cannot alternate sides on every spread. Needs the Chief Illustrator's ruling via the Head of Operations.
2. **Pictogram vs manuscript vignettes.** The manuscript calls each toddler action a "vignette" and places 10-11's on the right-hand page. In this spec the vignette is the lane's fixed pictogram, on the text page. The Writer's placement note is overruled for layout; the content (toddler, rug, action) stays.
3. **18-19 has three echoes in the art note** (hip carry, lean-in, waddle). Lane 1 wants one pair, large. Proposal: one large image (waddle) plus two small scenes on the text page. Illustrator to agree or propose another way.
4. **20-21 shows the pair twice.** Same pair, one per page, two beats: I read this as inside "one pair per spread", but it should be named in the G4 lane checklist so HQ sees it was a choice.
5. **22-23 has no text page** (full bleed, text on a torn Chalk piece). The lane says the text page stays calm; the calm area here is the torn piece. Flag in the G4 checklist.
6. **Gutter:** no faces, eyes, hands or the baby animal within 0.5 in of the spine; no text within 0.75 in. Canvas spec below.
7. **No letters in art**, including the map, quilt and any book or toy in the bedroom (B9).

**Canvas spec for the Illustrator** (before thumbnails): spread canvas 17.25 x 8.75 in (two 8.5 in pages + 0.125 in outside bleed each side; 0.125 in top and bottom), 300 ppi = 5,175 x 2,625 px; single pages 8.625 x 8.75 in = 2,588 x 2,625 px; guides at trim, 0.5 in each side of the spine (art), 0.75 in each side (text), house margins (section 2), the 6-column grid, the pictogram slot (outside column, 0.875-1.875 in above the bottom trim) and, **v2**, the bottom-group lines (refrain 2.194 in, prompt 1.639 in, count line 1.083 in above the bottom trim; calm zone 0.875-2.75 in). These replace the v1 "refrain baseline 1.625 in" guide. The top of the zone hardly moves; page count 24; working colour RGB layered master, CMYK conversion by me with the intake ICC profile [TO VERIFY profile]. The Illustrator works in spreads; I split to single pages for export.

## 13. Flatplan

| Page | Side | Content | Words | Text (style) | Art | Bleed | Refrain | Pictogram | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Cover | wrap | Front, spine, back | blurb ~55 | title ExtraBold; blurb 16 pt | polar bear pair, front (v2); quilt band, back | yes, 0.125 in | n/a | n/a | spine 0.0563 in, no spine text; barcode box back lower right [TO VERIFY] |
| 1 | R | Title page | 4 + lockup | 54 pt ExtraBold | small penguin pair | no | no | no | stacked lockup 40 mm |
| 2 | L | Copyright, AI line, map, reading note | ~80 | 9/13, labels 12 pt | wordless map, seven tiny pairs | optional | no | no | |
| 3 | R | Opener | 9 | 30/40 | seven small pairs, no ground | no | no | no | |
| 4 | L | Penguin: pair | 0 | | Papa and chick, tall | yes | | | pair left |
| 5 | R | Penguin: text | 21 | 30/40, **5 cols** (1-5), top | ice band continues | yes | yes | waddle | |
| 6 | L | Kangaroo: text | 26 | 30/40, 4 cols (2-5), upper third | red earth band, tail | yes | yes | hop | count line |
| 7 | R | Kangaroo: pair | 0 | | Mama mid-hop, joey peeking | yes | | | pair right |
| 8 | L | Elephant: pair | 0 | | herd wall, calf | yes | | | cropped by top edge |
| 9 | R | Elephant: text | 28 | 30/40, 5 cols (1-5), **from n=4** | herd backs cross fold | yes | yes | trunk swing | sound line +40 tracking |
| 10 | L | Sea otter: text | 25 | 30/40, **4 cols** (2-5), upper third | flat pale Sky tint under text | yes | yes | lie on back | |
| 11 | R | Sea otter: pair | 0 | | long floating pair (40%), wide water | yes | | | pair right |
| 12 | L | Orangutan: pair | 0 | | trunk, Mama climbing, baby clinging | yes | | | pair left |
| 13 | R | Orangutan: text | 26 | 30/40, 4 cols (1-4), middle | leaves | yes | yes | hug | |
| 14 | L | Swan: text | 22 | 30/40, 5 cols (2-6), upper third | river band, flat pale under text | yes | yes | flap | long line on one line |
| 15 | R | Swan: pair | 0 | | pen, cygnets between slightly lifted wings | yes | | | pair right |
| 16 | L | Polar bear: pair | 0 | | round Den-shadow den in Chalk drift, cub curled | yes | | | night begins |
| 17 | R | Polar bear: text | 24 | 30/40, whisper 26/40, 4 cols (1-4), torn Chalk piece holding bottom group and slot | Midnight, snow outside | yes | yes | yawn | |
| 18 | L | The turn: text + 2 small scenes | 23 | 30/40, **4 cols** (2-5), **from n=3** | carry, lean-in (small, top band) | yes | yes | none | |
| 19 | R | The turn: pair | 0 | | waddling side by side | yes | | | pair right |
| 20 | L | Big hug: arms open | 7 | 30/40, 3 cols (2-4) | kneeling, arms wide | yes | no | none | two-beat spread |
| 21 | R | Big hug: hug | 11 | 30/40, **4 cols** (1-4) | the hug | yes | yes | none | |
| 22-23 | spread | Goodnight | 23 | 30/40, 4 cols, torn Chalk piece, upper left | full-bleed bed and quilt; Night wall behind heads | yes | **no** (lane exception) | none | no empty slot drawn |
| 24 | L | Last page | 5 | 30/40 on n=10-11, cols 2-5 | nightlight, sleeping child and quilt in the middle band | yes | yes (as closing line) | none | KDP end page? [TO VERIFY] |

Word total: 250 story words (manuscript v2). Pages with art and bleed: 2 (optional), 4-24 and cover.

## 14. Open issues

1. Every KDP figure came from stored copies dated 2026-10-26/27; re-check live pages and the calculator before G5 [TO VERIFY].
2. No printer ICC profile and no cover template in the repo: both need condition-4 intake (Head of Operations or Chief IT Officer).
3. Ink #2F2A25 vs 100% K text (section 7): brand question for the Group Chief Book Designer.
4. Total ink limit not published on the KDP pages fetched: working 300% [TO VERIFY].
5. Barcode area size not given on the fetched cover page: working 2.0 x 1.2 in lower right [TO VERIFY on template].
6. Ebook route (Kindle Create vs EPUB 3 FXL) and the tools for it are not vetted: CSO and Chief IT Officer.
7. Font files need to be brought into the repo through the Head of Operations or Chief IT Officer.
8. Refrain/pictogram "same place" interpretation (mirrored bottom group) needs the Chief Illustrator (section 12 item 1); the Illustrator agrees.
9. Author credit and AI disclosure wording on page 2: Head of Operations and Mr P.
10. Manuscript v2 is not yet G3-approved; any text change after G3 means I re-check line lengths and the flatplan.
11. No Group Chief Book Designer format spec exists yet; the house margins and type sizes here are proposals for them.
12. No ArtCraft app has been opened for this title; when I do, I record app and version (DesignCraft 0.22.0, PdfCraft 0.23.2, PhotoCraft 0.24.6, VectorCraft 0.25.3 pinned in the CSO install record) in `design/production-notes.md`, and the headless CLIs are not cleared (not installed).
13. Line widths in v2 are estimates (0.174 in per character at 30 pt). Measure them in DesignCraft once the font files are in the repo; any block that comes out over widens by one column [TO VERIFY].
14. 18-19 inset size (about 3.4 x 1.1 in) may be too small for the scenes to read; see the G4 condition for the options.

## 15. Changes in v2 (G4 storyboard reconciliation, 2026-12-13)

| # | Change | Source | Sections |
|---|---|---|---|
| 1 | Cover pair is the polar bear pair; greyscale and thumbnail test on the front; no spine colour edge near the folds | Illustrator proposal, accepted | 9, 13 |
| 2 | Otter pair is a long horizontal at 40%, not small; text block 4 cols, not 3; flat pale Sky tint under text | Illustrator proposal accepted; 3-col block rejected (does not fit) | 6, 13 |
| 3 | Night wall behind heads on 22-24; Midnight on window and floor | Illustrator proposal, accepted | 4, 6, 13 |
| 4 | Elephant herd of four as one group; herd band in the top 1.7 in of page 9, 1 in clear; story starts n=4 | Illustrator proposal, accepted with a text move | 6, 13 |
| 5 | Den is a Den-shadow circle in a Chalk drift; torn Chalk piece on 17 carries bottom group and slot | Illustrator proposal, accepted | 4, 6, 13 |
| 6 | 20-21: parent left of centre; hug right of centre; page 21 text 4 cols | Illustrator proposal accepted; my width correction | 6, 13 |
| 7 | 22-23: no empty slot drawn; quilt patches cross the fold, pair silhouettes do not | Illustrator proposal, clarified | 4, 6, 13 |
| 8 | p24: child and quilt in the middle band, text below | storyboard table vs thumbnail: thumbnail accepted | 6, 13 |
| 9 | Bottom group order follows the manuscript (refrain n=10, prompt n=11, count n=12); positions on the grid | my correction (v1 put the prompt above the refrain, against the manuscript) | 2, 12 |
| 10 | Text-block left edge column 1 (right pages) / column 2 (left pages); 4-col minimum wherever the refrain appears | my correction (refrain does not fit 3 cols) | 2, 3, 5, 6, 13 |
| 11 | Page 5 to 5 cols; page 18 to 4 cols from n=3 | my correction (line widths) | 6, 13 |
| 12 | Rule 9: bands under text are flat pale tints; edges 0.25 in clear; crossing art 0.5 in clear | my rule, from storyboard horizons at 25% and 30% and the bands on 6, 9, 10, 14 | 4, 6 |
