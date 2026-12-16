# Design spec: Hippo Goes to Bed at Breakfast

- Book Designer: lantern-picture-books-book-designer (AI agent). Date: 2026-12-13. Status: DRAFT v3, 2026-12-16 (done by Claude Duet acting as lantern-picture-books-book-designer): HQ Chief Illustrator's D2 underwater ruling, G2 prices and file-size target, the acacia and cover conditions and the art method (ChatGPT images, Mr P 15 Dec) folded in. v2 (2026-12-13) recorded the D1-D8 rulings, see section 13 and `G4-submission-v1.md`. No app has been opened; this spec comes first (group skill step 1).
- Visual lane: **Lane 2**, opaque gouache with visible brush (`hq/standards/2026-12-13-visual-lanes.md`). Brand: `hq/policies/brand.md`.
- Made from: `concept.md`, `plan.md`, `manuscript/manuscript-v2.md` (449 words, 14 spreads, G3 not yet approved), `budget-draft.md`.
- This file is the `design/spec.md` that the role and group skill ask for, saved under the name the task brief gave. If the Head of Operations wants the skill's name too, rename it; do not keep two copies.
- **Storyboard check:** `art/storyboard.md` does not exist yet, so there is nothing to conflict with. Section 13 lists where the manuscript's art notes and the lane already pull against each other, so the Illustrator can settle them in thumbnails.

### How the KDP numbers were checked
Fetched from kdp.amazon.com help pages on 2026-12-13. The fetch tool served **stored copies dated 2026-10-26/27**, not live pages. Numbers marked "KDP" below match those copies. All are **[TO VERIFY live]** once more before G5, and the cover template must come from the live calculator through condition-4 intake.

| Ref | Page | URL |
|---|---|---|
| K1 | Set Trim Size, Bleed, and Margins | https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 |
| K2 | Create a Paperback Cover | https://kdp.amazon.com/en_US/help/topic/G201953020 |
| K3 | Paperback Submission Guidelines | https://kdp.amazon.com/en_US/help/topic/G201857950 |
| K4 | Color Ink Options | https://kdp.amazon.com/en_US/help/topic/GX56BFPW4BKNPGFW |
| K5 | Barcodes | https://kdp.amazon.com/en_US/help/topic/G5HDYGP4BXLX4RUW |
| K6 | Creating Fixed-Layout Books Without Pop-Ups | https://kdp.amazon.com/en_US/help/topic/GEGU359TQLKDJZZH |
| K7 | Creating Fixed-Layout Books with Text Pop-Ups | https://kdp.amazon.com/en_US/help/topic/GFFHCXVPHRZW8SJ5 |
| K8 | Prepare Comic and Kids' eBooks with Kindle Create | https://kdp.amazon.com/en_US/help/topic/G201562880 |
| K9 | Cover Image Guidelines for Kindle eBooks | https://kdp.amazon.com/en_US/help/topic/G6GTK3T3NUHKLEFX |
| K10 | KDP Cover Calculator (template source, not opened) | https://kdp.amazon.com/cover-calculator |

---

## 1. Format

| Item | Value | Source |
|---|---|---|
| Format | Paperback, perfect bound, 32 pages | concept, plan; Chief Book Designer's format spec (8.5 x 8.5 in colour, bleed, Kindle fixed layout) |
| Trim | 8.5 x 8.5 in (215.9 x 215.9 mm) | K1 lists 8.5 x 8.5 for paperback |
| Ink and paper | Premium colour, white paper, 60-71 lb (88-105 gsm), varies by print site | K4 |
| Page count | 32 (premium colour minimum is 24; even count is fine for print on demand) | K1, K4 |
| Hardback | Not on KDP at 32 pp: KDP hardcover premium colour is 75-550 pages. This settles the concept's [TO VERIFY]: a 32-page hardback needs another printer and money (Mr P). | K1 |
| Ebook | Kindle fixed layout, square pages, live text (section 11) | K6, K7 |
| Cost note for Finance | **Settled at G2** (`budget-v1.md`): 8.5 in wide is a large trim; premium colour 24-40 pages is a fixed $4.20 / £3.24 / €3.61 per copy on KDP's Printing Cost page. | K4; KDP Printing Cost G201834340 |

## 2. Page geometry (interior)

| Item | Value | Source |
|---|---|---|
| Bleed | 0.125 in (3.2 mm) on top, bottom and outside edge only. No bleed on the spine edge. | K1 |
| PDF page size | **8.625 x 8.75 in** (219.1 x 222.3 mm), single pages, never spreads | K1, K3 |
| KDP minimum inside margin (24-150 pp) | 0.375 in (9.6 mm) | K1 |
| KDP minimum outside margin with bleed | 0.375 in (9.6 mm) | K1 |
| **Our text margin, all four sides** | **0.625 in (15.9 mm)** from trim. Stricter than KDP so text survives trim drift and the bind. | house choice |
| Faces, eyes, mouths, key action | At least **0.5 in (13 mm)** clear each side of the spine (1 in band in total across the fold); **0.75 in** for the two big gags (spread 7 mouth, spread 12 tiptoe). | group skill step 5 |
| Art | Full-bleed art extends to the bleed edge (0.125 in past trim) on the three outside edges. Nothing important in the outer 0.375 in. | K1 |
| Page 1 | Right-hand page. Even pages left, odd pages right. p32 is a left page facing the inside back cover. | group skill |

**Coordinates.** On a left page the bleed is on the left, so trim runs from x = 0.125 in to 8.625 in; on a right page trim runs from x = 0 to 8.5 in. Height: trim from y = 0.125 in to 8.625 in on every page. Set left and right parent pages accordingly.

### Grid
- Live area per page: 7.25 x 7.25 in (inside the 0.625 in margins).
- **6 columns** per page, column 1.069 in, column gap 0.167 in (12 pt). The 12-column spread grid lets text blocks sit at 2, 3 or 4 columns wide in different places, so pages don't all look the same.
- **Baseline grid 28 pt** (= body leading), starting at the top margin: 18 lines per page. Lock body text to it so lines on facing pages line up.
- **Water-line guides** (lane-specific): three horizontal guides at 1/3, 1/2 and 2/3 of trim height. The river band in most spreads sits on one of them; the guide used per spread is in section 6, so the horizon moves through the book.

## 3. Typefaces (open licence only)

| Use | Face | Licence |
|---|---|---|
| Body text, read-aloud lines | Alegreya Regular (400) | SIL Open Font License 1.1. https://fonts.google.com/specimen/Alegreya/about ; licence text https://openfontlicense.org |
| Noise words, title display | Alegreya Bold (700) and ExtraBold (800), with Bold Italic for noises | same family, same licence |
| Company and series names, labels ("Real hippos", age band, "Acacia Lantern Picture Books" if set as text) | **Alegreya SC Medium (500)**, tracking +80 (0.08 em), Ink #2F2A25 | SIL OFL 1.1. https://fontsource.org/fonts/alegreya-sc/about , https://www.fontsquirrel.com/license/alegreya |

- No other font. The lane allows noise words to change size and rotation only, with no new font without the Chief Book Designer.
- The lockup files are outlines, so they need no font installed.
- **Font install is Mr P's job** (CSO condition 3: agents install no fonts). Before DesignCraft work, the Head of Operations asks Mr P to install the Alegreya and Alegreya SC families from Google Fonts. Record the version in `production-notes.md`.

## 4. Type sizes and leading (ages 3-7, read aloud)

Alegreya has a smallish x-height, so sizes sit at the top of the group skill's 3-6 range.

| Style | Font | Size / leading | Setting |
|---|---|---|---|
| Body | Alegreya Regular | **20 / 28 pt** (140%) | Ragged right, **no hyphenation**, Knuth-Plass composer, one sense unit per line (keep the manuscript's line breaks), no justified text. Word space +5%. |
| Body, isolated line (page-turn line, "Bed.", "For one moment.", the last line) | Alegreya Regular | 20 / 28 pt, alone with at least 3 empty baselines around it | Same size: isolation does the work, not size. |
| Refrain ("Shh! It's my bedtime." / "But it's morning!" / "Exactly.") | Alegreya Regular | 20 / 28 pt | Always set beside Hippo's head, the same distance from her each time (section 5). |
| Noise words | Alegreya Bold Italic | 28-60 pt, rotation within ±8° | Live text. Size by loudness: chitter-chatter 36-44 (repeated small), *Plop!* 48, *HAA-HAA-HAAA!* 48-52 (at 64 pt it is about 6.9 in wide, too close to the 7.25 in live width), *PFFFRRT!* 52-56. **"SHHHHHHHHHH!"** (12 characters, about 8 em wide, estimate): the largest size that fits on **one line** inside the spread 7 mouth, **target 56-60 pt** [TO VERIFY by setting it in DesignCraft]. No other noise word in the book is set larger than SHHH: it is the loudest by width, size and place. (v1 said 96 pt: at that size it would be about 10.7 in wide and cannot fit a page.) |
| Whisper (*Hhhhhhhh.*, "Up... breathe... down.") | Alegreya Italic | 18 / 28 pt | Softer than body: the only text smaller than body in the story. |
| Back matter facts (p32) | Alegreya Regular | 14 / 20 pt | For the grown-up reading; left aligned, ragged. |
| Back matter heading "Real hippos" | Alegreya SC Medium | 22 pt, +80 tracking | Label style per brand. |
| Copyright page | Alegreya Regular | 9 / 13 pt | KDP minimum is 7 pt (K3). |
| Cover title | Alegreya ExtraBold | about 72-90 pt, 2-3 lines, tight leading (95%) | Set live, then outlined only in the final cover PDF if the printer needs it. |

- No italics, underline or all caps for running text. The capitals in noise words are deliberate display, not body.
- Contrast and colour of text: section 10.

## 5. Text placement rules by page type

1. **Full-bleed spread:** text sits in the calmest band: sky, flat water or bank. Never over Hippo's body, faces, foliage or the brush-textured mud. Under body text the art is one flat field from the **body-text grounds** in section 10 only: Ink on Paper, Sun cream or DAWN CORAL T3; reversed Paper on Night indigo, RIVER MUD S2-S3 or PAPYRUS S3. Dawn coral T0-T2 and Papyrus S2 and lighter take display type only. If the art has no calm area, the Illustrator paints one in; we never add a box or drop shadow.
1a. **Underwater text (spreads 8, 9 below the line, 10 right):** each text block sits on a flat patch of RIVER MUD S2-S3 or PAPYRUS S3 (reversed Paper, 8:1 or better), at least 0.25 in bigger than the text on every side, with no silt flecks, light bands or ripple marks inside it.
1b. **Banded skies (spreads 2, 10, 11, 12 right):** a text block sits wholly inside one band, never across a band edge, with at least one baseline (28 pt) of the same band above and below it.
2. **Split-level spread (above and below water):** text above the water line in day scenes, below it in underwater scenes, never across the line itself.
3. **Single-page picture plus facing text page:** the text page is a calm tint (Sun cream or Paper) with a small spot of art. Used twice only (spreads 5 and 12), so it doesn't become a template.
4. **Dialogue near the speaker:** the refrain and every spoken line sit within about 1.5 in of the speaker's head, Hippo's lines on her side. This answers the manuscript's read-aloud check (spread 3: who says "Shh!"?).
5. **Page-turn lines** ("For one moment.", "She opened her mouth...") sit alone at the foot of the right-hand page, bottom margin, right-aligned to the live area.
6. **Noise words:** in calm sky or water, near their source, never touching the gutter band, never overlapping body text.
7. **Gutter band:** no text within 0.625 in of the spine on either page, so nothing crosses the fold.
8. **Front and back matter:** Paper #FBF6EC background, Ink text, generous space.

## 6. Type and art together: a layout per spread

Lane 2 rules: one colour leads per spread by time of day (night = Night indigo, dawn/dusk = Dawn coral, day = Sun cream, underwater = River mud shaded towards Night indigo, per the Chief Illustrator's 13 Dec amendment). Strong horizontals, viewpoint at water level, spread 7 loudest, spread 8 emptiest, page turns land the jokes.

**Against the templated look:** seven different layout types; none used more than three times or on two spreads in a row. The horizon moves (low, middle, high, gone). Text moves to a different area on each spread. Hippo is never dead centre and front-facing (blacklist B7: zero planned spreads, limit 1 in 4). Her size changes from a full page down to a tenth of the spread.

Codes as re-coded by the Illustrator (storyboard D1, accepted): compositions unchanged, codes now show that no two neighbouring spreads share a layout. Eleven codes; none used more than three times or on two spreads in a row.

| Code | Layout type | Used on spreads |
|---|---|---|
| P | Panorama: one full-bleed picture across the spread, wide and low | 1, 14 |
| Dp | Diptych: each page its own view (often a close crop facing a wide view) | 2, 10, 12 |
| W | Water-line spread: river band on a guide, Hippo's eyes and nostrils just above | 3 |
| K | Canopy: a branch across the top of both pages frames the picture | 4 |
| VQ | Vertical + sequence: tree on one page, beats on a calm facing page | 5 |
| Dg | Diagonal: spray cuts across the horizontals and the fold | 6 |
| CT | Close-up + typographic build: type is a main part of the picture | 7 |
| U | All underwater: no surface, no sky | 8 |
| SQ | Split-level sequence: above and below the water, Hippo in beats | 9 |
| WQ | Water-line sequence: one image, earlier stages behind her | 11 |
| F | Frieze: animals in a single band along one ground line, as in Nile tomb registers (the lane's first tradition) | 13 |

| Spread | Pages | Lead colour | Layout | Hippo | Text placement |
|---|---|---|---|---|---|
| 1 Supper | 4-5 | Night indigo | **P.** Horizon on the 2/3 guide; moon round and **low, setting**, on the side opposite to spread 14's rising moon (Subject Expert G4 condition 3), clear of text areas and the gutter band; sleeping ibises and monkeys in the fig on the left page; Hippo grazing on the right page bank, facing right (she moves the story on). | Medium, low on right page, eating | Body reversed (Paper) in the sky, top left of left page, 3 columns. *Munch, munch.* (Italic 24 pt) small, beside her mouth on the right page. |
| 2 Yawn | 6-7 | Dawn coral | **Dp.** Left: the yawn as a close crop, head bleeding off the bottom and outside edges, mouth opening up (Dawn coral inner mouth). Right: wide, empty river, horizon on the 1/2 guide, only ears, eyes and nostrils on the water line, right of centre. | Huge (left), tiny (right) | First four lines on left page top, in the sky above the yawn. "She walked into the river..." top of right page. **"Bed."** alone, just above the water line beside her ears. |
| 3 Hadadas | 8-9 | Sun cream (with coral tint, early) | **W.** Horizon low (1/3 guide); big sky. Hippo's head in the water on the left page, eyes shut; three ibises landing on the right page bank, bills up. | Head only, left page, lower third | *HAA-HAA-HAAA!* 64 pt, rising left to right over the ibises. "Hippo closed her eyes." top left. Refrain block beside Hippo's head on the left page; "But it's morning!" said an ibis near the ibises on the right. |
| 4 Weavers | 10-11 | Sun cream + Papyrus | **K.** A branch runs across the top of both pages, cropped by the top trim, with hanging nests dropping into the picture; water at the bottom; Hippo's nose and eyes bottom right with the grass end on her nose, her head at least 0.75 in inside the outside and bottom trim so it and the refrain both sit inside the live area. | Small, bottom right | *Chitter-chatter* repeated small (36-44 pt), several times among the nests. Body in the middle band between nests and water, left page, 4 columns. Refrain near her nose, right page. |
| 5 Figs | 12-13 | Papyrus | **VQ.** Left page: full-bleed fig tree, trunk up the page, vervets eating, the marked small monkey visible. Right page: Sun cream, two stacked beats: fig lands beside Hippo, then fig on her head like a hat. | Two small beats on right page | "In the fig tree..." top of left page in a sky gap. *Plop!* (48 pt) beside each beat. Refrain beside the second beat. |
| 6 Elephants | 14-15 | Sun cream (midday) | **Dg.** Horizon on the 1/2 guide. Elephant family on the left page bank; the small one's spray arcs diagonally across the fold and down onto Hippo at the right page's lower right. The spray crosses the gutter; no face or text does. | Medium, lower right, dripping, ears flat | Body top right of right page in sky. *PFFFRRT!* 80 pt, rotated along the spray (rotation only), on the left page. "Hippo folded her ears flat." alone near her. |
| 7 SHHH | 16-17 | All colours, Sun cream ground | **CT, loudest.** Left: Hippo's mouth fills the **lower 55%** of the page, opening up from the bottom edge and bleeding off the bottom and outside edges; the upper 45% is calm Sun cream for the type. Mouth interior one flat Dawn coral field (D5) at least **6.9 in wide and 1.3 in tall** at the SHHH line, stopping 0.75 in short of the spine. Right: every animal frozen mid-noise, fig in the air, spray hanging. | Mouth fills left page | **Noise stack**, upper left of the left page, stepping down and right, each noise bigger: *HAA-HAA-HAAA!* 28, *Chitter-chatter!* 32, *Plop!* 36, *Plop!* 40, *PFFFRRT!* 48. The four lines "Hippo opened one eye. / Then the other. / She opened her mouth. / It kept on opening." in a narrow column to the right of the stack (about 2.7 in), ending 0.625 in from the spine. "SHHHHHHHHHH!" on one line inside the mouth, 56-60 pt, with 0.25 in of coral clear round it (Ink on Dawn coral, 5.3:1, display size). Space check (estimate, [TO VERIFY] in DesignCraft): stack about 3.6 in wide by 2.8 in tall + column 2.7 in fits the 7.25 in by 3.2 in upper band. Right page: "The whole river went still." top left; **"For one moment."** alone, foot right. |
| 8 Riverbed | 18-19 | River mud S1-S2 (underwater; Chief Illustrator's D2 ruling, item 13.1) | **U, emptiest.** No surface, no sky. Wobbly light bands at the top. Hippo lying on the riverbed low on the right page, eyes shut; one small fish. About 70% empty water. | Medium-small, low right | Short block upper left of left page, 3 columns, below the light bands. "A small fish came to look." beside the fish. **"Hippo was asleep."** alone, near her, lower right. All three on flat underwater text patches (rule 1a). |
| 9 Up, breathe, down | 20-21 | Split: Sun cream above, underwater below | **SQ.** Water line high (2/3 guide). Above, small and far: ibises, monkeys, elephants leaving. Below: Hippo three times, pushing off, at the surface, sinking gently (continuous narration), left to right. No figure in the gutter band. | Three small figures | "Up went Hippo..." beside the first figure, "Down went Hippo..." beside the third. "Above her, morning turned into afternoon." above the water line. *Up... breathe... down.* (Italic 18 pt) twice, each word in its own frame, stepped up and down along her path. |
| 10 Evening | 22-23 | Dawn coral (dusk) | **Dp.** Left page: dusk above water, a line of several acacias in colour, never black silhouettes (the text names acacias; tiny distant ones also sit in night colour on spread 1, SE G4 condition 6), ibises flying to their tree, monkeys curling up. Right page: close crop at the water line, one eye opening, then the other; she starts up the slope. | Eye close-up (right) | Body left page top, sky. "Down below, Hippo opened one eye. / Then the other." right page beside the eye, below the water line. "Hippo walked into the shallows." foot of right page. |
| 11 The breath | 24-25 | Dawn coral fading to Night indigo, as flat bands (rule 1b) | **WQ.** One big image. Horizon low. Hippo in the shallows on the left page, facing right, swelling; two fainter earlier stages behind her (see section 13, item 2). Fig tree cropped at the right page's outside edge, **no monkey visible**. | Large and growing, left page | "Hippo breathed in..." top left. "And in." and "And in, until..." step up and to the right like rising breath. **"She opened her mouth..."** alone, foot right. |
| 12 The monkey / tiptoe | 26-27 | Night indigo (early night) | **Dp (single-page gag on the right).** Left: the sleeping marked monkey big in the fig, half fig in hand; Hippo's closing mouth at the bottom. Right (D4): **two flat bands, no gradient**: Night indigo top band (sleeping weavers, ibis roost) no deeper than the top 2.25 in of trim; Sun cream stage below, Hippo in full side view on four tiptoes, mid-step, lots of space around her; sleeping birds above. | Mouth only (left); full figure (right) | Left: "In the fig tree..." top left; mouth and breath lines beside the mouth; *Hhhhhhhh.* Italic 18 pt drifting from her nostrils. Right: the three tiptoe lines in Ink on the Sun cream stage, starting at least 28 pt below the band edge, above her, so the picture lands after the words. |
| 13 Goodnights | 28-29 | Night indigo | **F.** One ground line across the spread on the 1/3 guide. In order left to right: ibises in their tree, weavers in nests, small monkey with half fig, elephants far off standing, the water's edge with the fish under the surface. Hippo enters from the left, tiptoeing. | Small, left page edge | Each goodnight line reversed (Paper) directly above its creature, like a register caption. The elephant line goes on the right page, not in the gutter band. "Nobody said anything back." foot right. |
| 14 Breakfast | 30-31 | Night indigo | **P, widest.** Huge sky; moon round and **low near the horizon, rising** (Subject Expert G4 condition 3), clear of the upper-left text; dark river band low; Hippo small (about 10% of the spread) on the right page bank, eating, **facing left** (D7), face at least 0.5 in from the spine. | Smallest in the book | Reversed text in the open sky. "The moon came up. / Hippo began her breakfast. / *Munch, munch.*" upper left. "She will be awake all night." and, after 3 empty baselines, **"So you don't have to be."** lower right of right page, on flat Night indigo: no ripple lines inside that text area. |

**Rhythm check:** horizon 2/3, crop+1/2, 1/3, top branch, tree, 1/2, none, none, 2/3, split, 1/3, none, 1/3, low. Hippo scale: medium, huge/tiny, head, nose, small x2, medium, mouth, medium-small, three small, eye, large, mouth/full, small, smallest. Layout sequence (v2 codes): P, Dp, W, K, VQ, Dg, CT, U, SQ, Dp, WQ, Dp, F, P: no two neighbours share a layout code, and none repeat both layout and Hippo scale.

## 7. Front and back matter page plan

| Page | Side | Content |
|---|---|---|
| 1 | R | **Title page.** Paper. Title in Alegreya ExtraBold; creator line [TO VERIFY: how author and illustrator are credited is undecided, depends on Mr P's AI ownership decision]; a small gouache spot of Hippo's ears and eyes on a water line; **stacked lockup** `hq/brand/companies/picture-books/acacia-lantern-picture-books-stacked.svg` at the foot, at least 25 mm wide, clear space = cap-A height. |
| 2 | L | **Copyright page.** Paper, 9/13 pt, at the foot: © line, "First published 2027 by Acacia Lantern Publishing", ISBN [TO VERIFY: KDP free ISBN, Mr P's account], AI disclosure line [wording for Mr P, from `ai-log.md`], "Text set in Alegreya". No links, no QR codes. |
| 3 | R | **Dedication.** Paper, one line [Mr P to supply, or leave blank]; a small spot: the small fish. (Not `SPOT-LANTERN.png`: that belongs to another book's dedication.) |
| 4-31 | | Story, spreads 1-14 (section 6). |
| 32 | L | **"Real hippos."** Paper; heading in Alegreya SC Medium; five facts at 14/20 pt; "Stay safe" line in Alegreya Bold 14 pt in its own space; one small gouache spot (Hippo walking on the riverbed, eyes shut). Only cleared facts go in: the manuscript still marks one [ONE SOURCE] and the safety line [TO VERIFY]. Optional mark alone (8 mm min) at the foot: needs Chief Book Designer's view, since the brand asks for the logo on "about pages". |

No blank pages. If the story grows, there is nowhere to go: the 32 pages are full.

## 8. Cover

### Size (KDP formulas, K2)
- Spine width = 32 x 0.002347 in = **0.0751 in (1.9 mm)** (premium colour paper).
- Cover width = 0.125 + 8.5 + 0.0751 + 8.5 + 0.125 = **17.325 in**. Height = 0.125 + 8.5 + 0.125 = **8.75 in**.
- **Template:** from the KDP cover calculator (K10) for 8.5 x 8.5, 32 pages, premium colour. I do not download it: the Head of Operations or Chief IT Officer takes it through condition-4 intake and saves it with its source, then I open it. Use the template's numbers if they differ from mine.

### Spine
- **No spine text**: KDP allows it only above 79 pages (K2). The spine is a continuous band of art (River mud and Papyrus wrapping round from front to back) with no edge or stripe, so a small fold shift doesn't show.

### Front (right half)
- Hippo at sunrise, eyes and nostrils above the water, **one eye open, the other shut** (D8, accepted: a yawn would repeat spreads 2 and 7), an ibis landing with its bill up (the joke in one picture). Hippo's head at least **40% of the front width** so the open eye still reads in a retailer thumbnail; head and ibis below the title band and above the logo area. Keep sky and water as flat bands so the art can be extended top and bottom for a 1.6:1 ebook cover without repainting the head. Lead colour Dawn coral with Sun cream sky. In the lane: no backlight, no glow, no acacia-sunset silhouette (lane "must not look like").
- **Title** in Alegreya ExtraBold, Ink, in the Sun cream sky, top third, 2-3 lines: "Hippo / Goes to Bed / at Breakfast". The Illustrator leaves that area calm.
- **Company horizontal lockup** `acacia-lantern-picture-books-horizontal.svg`, placed unaltered, foot of the front, at least 35 mm wide, on Sun cream or a Paper panel, clear space = cap-A height.
- All front text and the logo at least **0.375 in** inside trim (KDP safe minimum for covers is 0.125 in from trim per K2 and 0.25 in from the outside edge per K3; we use more).

### Back (left half)
- Paper or Sun cream ground with one small art spot (Hippo tiptoeing).
- Blurb (from the Marketer's G6 outline) at Alegreya 14/20 pt, upper two thirds, about 3.5 in wide, left aligned.
- Age band "Ages 3-7" or "4-6" [HoO to decide: the concept says cover band 4-6, the profile asks for a clear age band] in Alegreya SC Medium 11 pt.
- **Barcode area:** keep a clear box of **2 x 1.2 in** (KDP suggested size; minimum 1.4 x 0.8 in) at the lower right of the back, at least **0.25 in** from the spine and trim (K5). Flat Paper colour under it, no art.
- Optional mark alone (8 mm min) near the blurb.

## 9. Images and colour for print

- **Premium colour**, CMYK at export (KDP removes embedded colour profiles anyway, K2). Art at **300 ppi at final size**, up to 600 (K3). Full-bleed art supplied at 8.625 x 8.75 in per page at 300 ppi = 2588 x 2625 px.
- The Illustrator keeps the layered RGB master (Drive, per IT condition 4) and supplies a flattened copy per page. I convert to CMYK, soft-proof and fix out-of-gamut colours by eye. **Watch Dawn coral #E9825A** (orange, can dull in CMYK) and Papyrus #7A9A3A.
- **ICC profile:** KDP does not publish a press profile on the pages read. Proposal: soft-proof against a standard coated profile (for example a GRACoL or FOGRA set) brought in through condition-4 intake by the Chief IT Officer. [TO VERIFY with the Chief Book Designer which profile the group uses for KDP premium colour.]
- **Total ink:** KDP pages read state no limit. House target **280%, maximum 300%** [TO VERIFY], checked with Ghostscript inkcov. Night indigo areas on spreads 1, 12-14 are the risk: build them without heavy black.
- **No rich black for text.** Body text prints as **100% K**; the brand Ink #2F2A25 on screen and in the ebook. On white premium paper 100% K reads close to Ink. [Brand question for the Chief Book Designer through the Head of Operations: confirm 100% K print equivalent for Ink, as four-colour small text risks fuzzy edges.]
- **Reversed text** (Paper out of Night indigo) on spreads 1, 13, 14 at 20 pt is safe for knockout. [Brand question with the one above: the guide says Ink text but does not cover night pages.]
- Paper #FBF6EC background on pp1-3, 32 and the cover back prints as a light tint on white paper.
- Flatten transparency before export (K3). No crop marks (K3). Fonts embedded (K3). Single-page PDF.
- Lockups: placed as supplied, then their colours checked in the CMYK soft proof and preflight (flame #E2A13A is also an orange).

## 10. Accessibility and legibility

**Contrast (WCAG ratio, computed from the hex values):**

| Text on | Ratio | Use |
|---|---|---|
| Ink #2F2A25 on Paper #FBF6EC | 13.2:1 | all text |
| Ink on Sun cream #F4E3B5 | 11.2:1 | all text |
| Paper on Night indigo #2E3159 | 11.5:1 | reversed text on night spreads |
| Ink on Dawn coral #E9825A | 5.3:1 | display only (noise words, SHHH), 36 pt and up |
| Ink on Dawn coral T3 #F1CB9E | 9.3:1 | body allowed (banded dawn and dusk skies) |
| Ink on Dawn coral T1 #EC9A71 / T2 #EEB288 | 6.4 / 7.7:1 | display only |
| Paper on River mud S3 #453B52 / S2 #5C464A | 9.7 / 8.0:1 | body allowed, reversed (underwater text patches) |
| Paper on Papyrus S3 #414B51 | 8.3:1 | body allowed, reversed (underwater text patches) |
| Paper on Papyrus S2 #54664A / River mud S1 #735042 | 5.8 / 6.6:1 | display only |
| Ink on Papyrus #7A9A3A | 4.4:1 | display only, avoid |
| Ink on Hippo mauve #8C7A8F | 3.6:1 | **never** |
| Paper on Papyrus | 3.0:1 | **never** |

Rule (v2): body text only on the grounds marked "body allowed" above (8:1 or better): Paper, Sun cream, Dawn coral T3 (Ink); Night indigo, River mud S2-S3, Papyrus S3 (reversed Paper). Hexes are the Illustrator's computed steps (character-sheets 9.5); recheck if the VectorCraft swatches differ. Texture under text must be flat enough not to break letter edges at 100%.

- **Live text everywhere.** No words in the art (lane rule 4, concept). Noises are live text too.
- Ragged right, no hyphenation, no italic running text, line length short by nature (2-4 columns).
- **Alt text plan:** one description per spread (and per page for split pages), written by me from the final art, not from the art notes, checked by the Subject Expert. It describes what is seen, not the words on the page. Draft for spread 1: "Night on the river. Under the moon, birds and monkeys sleep in a fig tree. A big grey-mauve hippo stands on the bank, munching grass." Cover alt text the same way.
- Reading order marked per page for the ebook (body, then noises, in the order read aloud).

## 11. Ebook (Kindle fixed layout)

- **Type:** fixed layout (K6): `rendition:layout` prepaginated (or `fixed-layout` true), `original-resolution` matching the square page ratio, for example 2400 x 2400 px per page [TO VERIFY: K7 suggests at least 3840 x 2400 for a 16:10 landscape spread at 2x zoom; scale accordingly]. One HTML file per page (K7). Fonts embedded (K6, K7). Images RGB (sRGB).
- **Spreads:** pages are delivered single; facing-page display depends on device and orientation [TO VERIFY in Kindle Previewer]. Because art reads across the fold, the gutter band rule (section 2) protects the ebook too.
- **Text size:** KDP asks that body capitals be **at least 4 mm tall on a 7-inch device** for children's content (K6, K7). My estimate: a square 8.5 in page shown in portrait on a 7-inch screen shrinks to about 44%, so 20 pt Alegreya capitals come out near 2 mm. **The print text size fails this in the ebook.** Options: (a) a larger ebook text layer (about 40 pt equivalent) in the same places, with text boxes moved where needed; or (b) text pop-ups / Region Magnification (K7). [TO VERIFY in Kindle Previewer; decide with the Chief Book Designer.]
- **Tool route not decided.** Kindle Create's kids' route (K8) imports PDF/PNG/JPEG and "doesn't offer text formatting", so text would be baked into images. **That breaks the live-text rule** (concept, lane rule 4, accessibility). A hand-built EPUB 3 fixed layout keeps live text, but no EPUB tool is vetted yet (group skill "not yet vetted"; Chief Book Designer's open question 2). Raise through the Head of Operations; no tool used until the CSO lists it. Kindle Previewer would also need a CSO review.
- **File size:** keep the EPUB **under 8 MB** (`budget-v1.md`: each extra 6 MB costs about $0.63 a sale on the 70% option). JPEG page images at quality about 80, sized to the original resolution.
- **Ebook cover:** 2560 x 1600 px is KDP's ideal (portrait 1.6:1); our cover is square, so either a square JPEG (allowed; min 500 px long side, max 10,000 px, under 50 MB, RGB, K9) or a version recomposed to 1.6:1. [Decide with the Marketer: Amazon thumbnails are portrait.]

## 12. Flatplan

| Page | Side | Content | Spread | Layout | Lead colour | Text words (approx.) |
|---|---|---|---|---|---|---|
| Cover | wrap | Front, 0.0751 in spine (no text), back with blurb and barcode box | - | - | Dawn coral / Sun cream | title + blurb |
| 1 | R | Title page, stacked lockup | - | spot | Paper | title, credits |
| 2 | L | Copyright, AI disclosure | - | text | Paper | about 60 |
| 3 | R | Dedication, fish spot | - | spot | Paper | 1 line |
| 4 | L | "Everybody on the river was asleep..." | 1 | P | Night indigo | 15 |
| 5 | R | "Munch, munch." / "She ate the grass..." | 1 | P | Night indigo | 22 |
| 6 | L | Yawn close-up | 2 | Dp | Dawn coral | 18 |
| 7 | R | Ears, eyes, nose; "Bed." | 2 | Dp | Dawn coral | 18 |
| 8 | L | Hippo's head; refrain | 3 | W | Sun cream | 15 |
| 9 | R | Hadadas; HAA-HAA-HAAA! | 3 | W | Sun cream | 13 |
| 10 | L | Nests; chitter-chatter | 4 | K | Sun cream + Papyrus | 18 |
| 11 | R | Grass on nose; refrain | 4 | K | Sun cream + Papyrus | 15 |
| 12 | L | Fig tree, vervets | 5 | VQ | Papyrus | 16 |
| 13 | R | Two beats, fig hat; refrain | 5 | VQ | Sun cream | 22 |
| 14 | L | Elephants; PFFFRRT! | 6 | Dg | Sun cream | 15 |
| 15 | R | Spray on Hippo; refrain; ears flat | 6 | Dg | Sun cream | 22 |
| 16 | L | Noise stack; the mouth | 7 | CT | all | 25 |
| 17 | R | Frozen animals; "For one moment." | 7 | CT | all | 9 |
| 18 | L | Riverbed text | 8 | U | underwater | 25 |
| 19 | R | Fish; "Hippo was asleep." | 8 | U | underwater | 9 |
| 20 | L | Up / breathe | 9 | SQ | split | 14 |
| 21 | R | Down; the day above | 9 | SQ | split | 14 |
| 22 | L | Dusk, animals to bed | 10 | Dp | Dawn coral | 18 |
| 23 | R | One eye, the other; into the shallows | 10 | Dp | Dawn coral | 13 |
| 24 | L | The breath builds | 11 | WQ | coral to indigo | 16 |
| 25 | R | "She opened her mouth..." | 11 | WQ | coral to indigo | 4 |
| 26 | L | Sleeping monkey; breath out | 12 | Dp | Night indigo | 26 |
| 27 | R | Tiptoe gag | 12 | Dp | indigo band / Sun cream stage | 26 |
| 28 | L | Goodnights 1-3 | 13 | F | Night indigo | 10 |
| 29 | R | Goodnights 4-5; "Nobody said anything back." | 13 | F | Night indigo | 9 |
| 30 | L | Moon; breakfast | 14 | P | Night indigo | 8 |
| 31 | R | "So you don't have to be." | 14 | P | Night indigo | 12 |
| 32 | L | Real hippos, Stay safe | - | text + spot | Paper | about 130 |

Word counts per page are estimates for text-space planning (story total 449). The longest page is about 26 words, which fits in 6-8 lines of 20/28 pt in a 3-4 column block.

## 13. Notes for the Illustrator, Subject Expert and Chief Illustrator (to settle at G4)

1. **Spread 8 water colour.** Lane 2 says underwater = Papyrus shaded towards Night indigo and calls spread 8 "quiet green water". The manuscript art note (from the fact-check) says brown-gold, silty, "not bright green". Mixing River mud into the water would be a mix of two lane hues, which the palette rule does not allow. **Ruled (Chief Illustrator, 13 Dec):** River mud S1-S2 leads as flat horizontal bands, River mud T2 flat horizontal light bands near the surface, Papyrus as accent only, sparse silt flecks kept out of text patches; text patches River mud S2-S3 (HoO E3). **v2:** I withdraw my colour suggestion. Colour is not a layout question: the Subject Expert's accuracy target (G4 condition 2: River mud S1-S2 leading, Papyrus as accent) and the Illustrator's D2 (silt flecks) both go to the Chief Illustrator. Whatever is ruled, the underwater text patches follow rule 1a.

### G4 rulings on the Illustrator's proposals (storyboard section 1), 2026-12-13
| # | Ruling | Effect on this spec |
|---|---|---|
| D1 re-code layouts | **Accept** | Section 6 code table and flatplan use K, U, Dp, Dg, VQ, CT, SQ, WQ |
| D2 spread 8 silt flecks | **Not mine to rule** (colour): to the Chief Illustrator with the Subject Expert's condition 2 | Rule 1a: flecks stay out of text patches |
| D3 spread 11 tints, no outlines | **Accept** | Item 2 below stands (Hippo mauve T2 and T1) |
| D4 spread 12 right flat bands | **Accept** (gradient is blacklist B6) | Spread 12 row: band depth limit, text on the Sun cream stage |
| D5 flat coral mouth for SHHH | **Accept**, with a size correction on my side | SHHH 56-60 pt on one line, not 96 pt; mouth lower 55%; noise stack 28-48 pt |
| D6 spread 2 gape about 70 degrees | **Accept** | none (text stays in the sky above the yawn) |
| D7 spread 14 Hippo faces left | **Accept** | Spread 14 row: face clear of gutter band; flat river under the last lines |
| D8 cover one eye open | **Accept** | Section 8 front: head size for thumbnails, flat bands for ebook recompose |
2. **Spread 11 "three growing outlines".** The manuscript offers outlines; Lane 2 has no outlines. Suggest two earlier stages as flat, paler tints of Hippo mauve behind her, brush edges only.
3. **Spread 6 spray crosses the fold.** Fine for spray, but the small elephant's face and Hippo's face stay 0.5 in clear of the spine.
4. **Spread 10 acacias.** The text names acacias, so a line of several acacias in colour is right here; tiny distant ones may sit in night colour on spread 1 (SE condition 6). Never silhouettes, and **never on the cover** (HQ Chief Subject Expert: the flat-topped acacia is another book's landmark).
5. **Calm areas for text** are listed per spread in section 6. Please paint them flat (Sun cream, Paper-like, Dawn coral or Night indigo) and mark them on the thumbnails.
6. **Marked small monkey** (spreads 5, 12, 13): the mark must survive at the frieze size on spread 13 (about 1 in tall).
7. **Cover:** title area in calm Sun cream sky, top third; logo area at the foot, calm.

## 14. Open issues

1. KDP numbers came from stored copies dated 2026-10-27, not live pages: re-check all before G5. Cover template through condition-4 intake.
2. ~~Large-trim print cost~~ Settled at G2: fixed $4.20 per copy, large trim (`budget-v1.md`).
3. Ebook: print type size fails KDP's 4 mm children's capital height; Kindle Create bakes text into images; no EPUB or previewer tool vetted. To the Chief Book Designer and CSO through the Head of Operations.
4. Brand questions for the Chief Book Designer: 100% K as the print equivalent of Ink for body text; reversed Paper text on night spreads; mark on p32.
5. ICC profile and ink limit not given by KDP: group choice needed, profile through condition-4 intake.
6. Fonts not yet installed (Mr P only).
7. Creator credit, ISBN, AI disclosure wording, dedication: Mr P's decisions.
8. Manuscript v3 (16 Dec): story text unchanged from v2 except spread 9, which ChatGPT task 1 rewrites (26 words or fewer, against 25 now: page 20-21 text space unchanged). Back page gains about 15 words (dawn line, float line, vervets, safety wording): re-check p32 fits at 14/20 pt. Any text change after G3 re-runs the flatplan word counts.
9. Storyboard v1 (words) reviewed at G4. SHHH width, the spread 7 upper band and all underwater text patches are estimates until the drawn storyboard at final ratio is checked with real text boxes in DesignCraft.
