# Worry Came Too: design spec

- Acacia Lantern Heart. Book Designer: lantern-heart-book-designer (Claude agent). Written 2026-12-13.
- Status: **draft, revised at G4 (v1.1, 2026-12-13)** after the Illustrator's storyboard and the Subject Expert's G4 review; rulings in section 16. Written before any app is opened, as the group skill requires (it also stands as this title's `design/spec.md`). No file has been made, nothing has been uploaded and no money has been spent.
- Inputs: `concept.md`, `plan.md`, `budget-draft.md`, `manuscript/manuscript-v2.md` (746 story words, US English), visual lane 3 in `hq/standards/2026-12-13-visual-lanes.md`, `hq/policies/brand.md`, the skill `group-design-books-with-designcraft-pdfcraft` (v0.2, trial), and the CSO conditions in `hq/security/reviews/2026-12-12-artcraft-apps.md`.
- `art/storyboard.md` and `art/art-briefs.md` now exist (G4-submission-v1). Section 13 records how each pre-storyboard point was resolved; section 16 records my rulings on the Illustrator's proposed changes D1-D5.

## 0. Sources and how current they are

All figures were read from kdp.amazon.com help pages on 2026-12-13. **Caveat:** the fetch tool returned stored copies of these pages, timestamped 2026-10-27, not live pages. Each figure is still marked `[TO VERIFY live]` until someone opens the live page before G5. That needs no account.

| ID | Page | URL |
|---|---|---|
| K1 | Set Trim Size, Bleed, and Margins | https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 |
| K2 | Create a Paperback Cover | https://kdp.amazon.com/en_US/help/topic/G201953020 |
| K3 | Paperback Submission Guidelines | https://kdp.amazon.com/en_US/help/topic/G201857950 |
| K4 | Barcodes | https://kdp.amazon.com/en_US/help/topic/G5HDYGP4BXLX4RUW |
| K5 | Color Ink Options | https://kdp.amazon.com/en_US/help/topic/GX56BFPW4BKNPGFW |
| K6 | Fixed-Layout Books with Image Pop-Ups or Virtual Panels | https://kdp.amazon.com/en_US/help/topic/G9GSTY4LTRT39D4Z |
| K7 | Prepare Comic and Kids' eBooks with Kindle Create | https://kdp.amazon.com/en_US/help/topic/GJMRD9F78MS9F43R |
| K8 | Cover Image Guidelines for Kindle eBooks | https://kdp.amazon.com/en_US/help/topic/G6GTK3T3NUHKLEFX |
| K9 | KDP Cover Calculator (template download; condition-4 intake only) | https://kdp.amazon.com/cover-templates |

## 1. Format, trim, paper, ink

| Item | Spec | Source |
|---|---|---|
| Format | KDP paperback picture book, perfect bound, plus a fixed-layout Kindle edition | concept |
| Trim | 8.5 x 8.5 in (215.9 x 215.9 mm). KDP classes this as a **large** trim (wider than 6.12 in) | K1 [TO VERIFY live] |
| Hardcover | Not available: KDP hardcover does not offer 8.5 x 8.5 | K1 [TO VERIFY live] |
| Page count | **32**, which is in range (premium colour on white paper: 24-590 pp). Even count; page 1 is a right-hand page | K1 [TO VERIFY live] |
| Ink | **Premium colour.** Standard colour is not possible at 32 pp because its minimum is 72 pp | K1, K5 [TO VERIFY live] |
| Paper | White, 60-71 lb (88-105 GSM) for premium colour. Weight varies by print location | K5 [TO VERIFY live] |
| Print cost input for Finance | Large-trim premium colour is listed at USD 0.080 per page. The fixed per-book charge was not on the page I read. The Finance Expert should recheck the ~$3.65 estimate in `budget-draft.md` | K5 [TO VERIFY live] |

## 2. Interior page geometry

| Item | Value | Source |
|---|---|---|
| Bleed | 0.125 in (3.2 mm) on top, bottom and outside edges. No bleed at the spine. If one page bleeds, the whole interior must be set up with bleed | K1 |
| PDF page size | **8.625 x 8.75 in** (219.1 x 222.3 mm) per single page. The 0.125 in width goes on the outside edge: left on even pages, right on odd pages | K1 |
| KDP minimum margins (with bleed, 24-150 pp) | Inside 0.375 in; outside, top and bottom 0.375 in | K1 |
| File rules | Single pages, not spreads. No crop marks, annotations, bookmarks or placeholder text. Fonts embedded. Transparency flattened. Images at least 300 DPI (at most 600 recommended). Text at least 7 pt. File no larger than 650 MB | K3 |

**House safe zones** (stricter than KDP, for a book about small faces and small hands):

| Zone, measured from trim | Text | Key art (faces, hands, Fizz, story action) |
|---|---|---|
| Top | 0.5 in | 0.5 in |
| Bottom | 0.625 in | 0.5 in |
| Outside | 0.5 in | 0.5 in |
| Inside (spine) | **0.75 in** | **0.75 in** (KDP minimum 0.375; group skill 0.5) |

Non-key art (floor, wall, wash, curtain) may cross the fold on spreads. No text ever crosses the fold.

**Grid** (per page, inside the text safe zone): live area 7.25 in wide x 7.375 in deep. Six columns with 0.2 in gutters (column = 1.042 in). Baseline grid 30 pt starting at the top margin, with a 15 pt half-grid for bubbles and back matter. Body text locks to the grid so lines back up across a spread. A text block is at most four columns wide (about 4.6 in, roughly 30-45 characters per line at 20 pt) so it reads aloud in phrases.

## 3. Typefaces (open licence only)

| Use | Face | Licence |
|---|---|---|
| Body, Fizz bubbles, back matter | **Alegreya** (Regular; Italic only for the two italic lines in spreads 8 and 11; Bold for Fizz's shouted bubbles) | SIL OFL 1.1. https://fonts.google.com/specimen/Alegreya · source https://github.com/huertatipografica/Alegreya · licence https://openfontlicense.org |
| Brand line, section labels ("Sami's Brave Steps", "For grown-ups"), age label, series name | **Alegreya SC 500**, tracking 0.08em, Ink #2F2A25 | SIL OFL 1.1. https://fonts.google.com/specimen/Alegreya+SC |
| Front-cover and title-page title | Alegreya ExtraBold, set live by the Book Designer. Hand-lettering is allowed only as an Illustrator vector layer checked letter by letter (lane rule 4). Default: Alegreya | as above |
| Company name | Never typeset. Placed from `hq/brand/companies/heart/` as outlined artwork | brand.md |

No other faces are used. Neither font is installed on the workstation: there is no Alegreya file on this machine or in the repo. Agents install nothing (CSO condition 3), so the Head of Operations has to request installation from the official Google Fonts or GitHub source (open issue 1).

## 4. Sizes and leading (ages 4-7, read aloud)

| Style | Size / leading | Setting |
|---|---|---|
| Body (default) | **20 / 30 pt** (150%) | Ragged right, hyphenation off, Knuth-Plass composer, one phrase per line where possible, no widows (last line at least 2 words) |
| Body, dense spreads (6, 7, 8, 9, 11: 74-96 words) | 18 / 27 pt | Never below 18 pt for story text |
| Spread 10 (19 words) | 24 / 34 pt | The quietest page gets the biggest, slowest type |
| Refrain "Smell the flower. Blow out the candle." | Body size, each repeat on its own line with a 15 pt half-line space above | Spacing shows the breathing |
| Fizz bubbles, by manuscript mark | tiny 14 pt · small 17 · bigger 20 · bigger still 23 · BIG 28 Bold · BIGGER 34 Bold · biggest yet 44 Bold (fills the mirror) · smaller 17 · tiny/sleepy 14 | Bubble size follows type size. Caps get +0.04em tracking. Ink on unprinted paper inside the bubble |
| "I AM THE SUN!" (spread 11) | 36 pt Bold | The only display line in the story |
| Brave Steps (pp 28-29) | Step names Alegreya SC 500, 20 pt; text 18 / 27 pt | Child-facing |
| For grown-ups (pp 30-31, 263 words in manuscript v3) | 13 / 19.5 pt, ragged right, two pages | Adult reader. Note 16 Dec 2026 (done by Claude Duet acting as lantern-heart-book-designer): v3 adds the safeguarding paragraph; 263 words over two columns of about 6.9 x 7 in at 19.5 pt leading (about 25 lines of 12-13 words a page at 13 pt, roughly 300 words a page; estimate until set in DesignCraft) fit with room. If the set text runs long, drop to 12.5 / 19 pt, never below 12 pt |
| Copyright page | 9 / 12 pt | Above KDP's 7 pt minimum |

Dyslexia-friendly defaults: left aligned, no underlines, no running all-caps (only the short shouted lines the manuscript writes in caps), no text over busy art.

### 4a. Minimum bubble size for live text (added at G4)

- **Process:** I set each bubble's text at its size with my line breaks and give the Illustrator a bubble-text guide layer (text box plus padding) before finals. The Illustrator draws the bubble outline around that guide, not to a guess. Line breaks are mine; no bubble text is ever drawn in the art (B9).
- **Rule:** clear inside of the drawn line = longest line + 0.6 em padding each side (width), and lines x 120% leading + 0.6 em top and bottom (height). The tail is extra. No pencil line or lilac edge within the padding. **Floor for any bubble: 1.25 x 0.6 in inside.** At most 2 lines for 14-23 pt bubbles and 3 lines for 28 pt and up.
- **Estimated minimum inside sizes** (Alegreya, average 0.5 em per character, caps Bold about 0.68 em; I confirm from the set text before finals):

| Spread | Text and size | Line breaks | Min inside (W x H) |
|---|---|---|---|
| 2 | "What if you forget?" 14 pt | What if / you forget? | 1.25 x 0.7 in |
| 3a | "What if your shoe flies off?" 17 pt | What if your shoe / flies off? | 2.3 x 0.85 in |
| 3b | "What if the grown-ups laugh?" 20 pt | What if the / grown-ups laugh? | 2.6 x 1.0 in |
| 3c | "What if your voice switches off?" 23 pt | What if your voice / switches off? | 3.3 x 1.15 in |
| 4 | "WHAT IF YOU FORGET?" 28 pt Bold | WHAT IF YOU / FORGET? | 3.4 x 1.4 in |
| 4 | "WHAT IF EVERYONE LOOKS?" 34 pt Bold | WHAT IF / EVERYONE / LOOKS? | 3.1 x 2.3 in |
| 5 | "WHAT IF YOU CAN'T?" 44 pt Bold | WHAT IF / YOU CAN'T? | 4.9 x 2.2 in |
| 6 | "...what if?" 17 pt | one line | 1.4 x 0.6 in |
| 10 | "What if...?" 14 pt | one line | 1.25 x 0.6 in |
| 11 | "What if you forget?" 17 pt | What if / you forget? | 1.5 x 0.85 in |
| 12 | "What if... pancakes?" 14 pt | What if... / pancakes? | 1.25 x 0.7 in |

- **Space this reserves:** spread 4 right page keeps its top 3.75 in (inside the safe zones) calm for the two stacked bubbles, with the under-table crop below. **Correction (G4 v2 review, 2026-12-13):** the two inside heights (1.4 + 2.3 in) already total 3.7 in before the drawn lines and the gap between bubbles, so 3.75 in is too tight. Either reserve **4.0 in** for a stack, or stagger the two bubbles side by side (3.4 + 3.1 in wide fits the 7.25 in live width) in the top 3.0 in. I choose from the set text in DesignCraft and send it with the bubble-text guide. Spread 5's mirror glass is at least 5.5 x 5.5 in, inside the key-art zone, with a calm centre of at least 5.0 x 2.4 in for the 44 pt bubble.

## 5. Text placement rules by page type

- **Story text page:** text sits on unprinted paper or a pale, calm wash (no stronger than a 30% tint, so contrast stays at least 9.8:1; see section 11). It never sits over pencil line or texture-heavy areas. If no calm area exists, the Illustrator leaves one. A Paper #FBF6EC panel is a last resort only, because panels look templated.
- **Text position varies on purpose.** No two consecutive spreads use the same text position (section 6). Text goes where the eye arrives: before the art it introduces, or after the beat it lands on before a page turn.
- **Fizz bubbles:** the Illustrator draws the bubble shape in graphite line on a vector layer, with an optional thin Fizz-lilac edge (lilac is Fizz's colour, so it may touch Fizz's bubble and nothing else). The text inside is live. The tail points to Fizz. The bubble sits in the reading order where the manuscript puts it.
- **Page-turn lines:** the last line before a turn sits at the outside bottom of the right page (spreads 1, 4, 11). On spreads 1 and 11 nothing drawn may share that corner: at least 0.25 in of calm paper or pale wash round the text.
- **Full bleed (spread 11):** every text area is a calm area of 30% tint or paler with no figures or texture-heavy marks under the words (curtain fold left; back wall upper right; bare stage floor lower outside right). If a curtain area still reads busy, the Illustrator leaves a bare-paper gap, never a Paper panel.
- **Front and back matter:** see section 9.

## 6. Making the pages not look templated (lane 3)

Lane 3 asks for pencil and loose wash, a lot of white paper, vignettes rather than full bleed, and Fizz as the only saturated flat element. The risk in a white-space book is sameness: twelve centred vignettes with a text block under each. Rules:

1. **Seven layout types, none used on consecutive spreads more than once,** and the flatplan says which spread uses which: A wide vignette band · B unboxed sequence of moments · C single-page vignette facing text on white · D close crop · E framed object (the mirror is the book's only hard rectangle) · F tiny art in vast white · G full bleed (spread 11 only, per lane).
2. **Vignette edges are drawn, not masked.** They come from the wash drying and the pencil stopping short. Never use a soft feathered mask, oval fade or gradient: those read as the AI look (B5/B6) and band in print.
3. **Fizz's size is the chart, and the type follows it.** Bubble type sizes (section 4) rise and fall with Fizz's size chart. The Illustrator's Fizz size chart and my bubble table must match line for line at G4.
4. **Hero off centre:** Sami sits centred and front-facing on no more than 2 of 12 spreads (B7 allows 3). The flatplan gives her placement.
5. **Asymmetry of white:** the white moves round the spread (top on 1, left on 5, right on 8, everything on 10) so the white space reads as part of the story, not as margin.
6. **Type and art touch.** On 3 spreads (2, 7, 12) a line of text sits close to the drawing it names, as if written beside a sketch, instead of in a separate block. Still at least 0.25 in from any pencil line.

## 7. Colour and print

- **Colour mode:** the Illustrator keeps the RGB layered masters on Drive (CSO condition 4). I convert flattened copies to CMYK with KDP's printer profile, but only after the profile has passed condition-4 intake, and soft-proof before placing. KDP does not publish an ICC profile on the pages I read [TO VERIFY]. Fallback: a generic coated or uncoated profile chosen by the Group Chief Book Designer.
- **Paper colour:** the lane's Warm paper #FFFDF7 is left **unprinted** in print. **Delivered art (added at G4):** bare paper must be pure white (0% ink) in the flattened print files. The paper-grain texture sits only inside washed and drawn areas, never as a full-page layer; no #FFFDF7 fill on print files (spread 11, full bleed, is the only fully painted page). The sRGB ebook copies may keep #FFFDF7.
- **Paper colour, reason:** KDP premium colour prints on white stock, and a full-page near-white tint would add ink, risk visible banding and leave white slivers at the trim. The ebook uses #FFFDF7 as its page colour.
- **Rich black:** none. There are no large black areas in this lane. Graphite #4A4A4A line converts as the printer profile gives it, and I check the result.
- **Text colour:** brand Ink #2F2A25. A four-colour build of Ink for 18-20 pt text risks fringing if the press registration drifts. **Recommendation (needs the Group Chief Book Designer, through my Head of Operations):** set print body text as a K-dominant build or 100% K, and keep exact Ink in the ebook. Until that is decided, the brand value stands (open issue 2).
- **Ink limit:** KDP's pages give no total-ink limit [TO VERIFY]. House limit: **260%** total area coverage, with a 300% maximum, checked with `gs -sDEVICE=inkcov` (Ghostscript, CSO-cleared, `-dSAFER`). The lane is mostly light wash, so expect coverage well under the limit except on spread 11.
- **Pale washes:** tints below about 5% may disappear on POD presses, and smooth wash fades may band. Wash edges should be hard-dried edges and paper grain (lane texture), not digital gradients.
- **Gamut:** Fizz lilac #B7A3D6, Mustard #D6A63A and Terracotta #C66B4E get a soft-proof check. Correct out-of-gamut colour by eye within the lane's tints and shades only.
- **Images:** 300 ppi at final size, never upsampled. Flattened TIFF placed.
- **Proof:** a printed proof copy is the only true colour and skin-tone check. It costs money (budget item 2, Mr P).

## 8. Front and back matter page plan

| Page | Side | Content |
|---|---|---|
| Inside front cover | | KDP prints nothing here |
| 1 | R | Title page: title in Alegreya ExtraBold, author and illustrator credit (wording is Mr P's decision), **stacked Heart lockup** at the foot, at least 25 mm wide, with clear space |
| 2 | L | Copyright: copyright line, edition, ISBN (free KDP ISBN [TO VERIFY wording]), the AI disclosure line from `ai-log.md` (Mr P approves the wording), "Acacia Lantern Heart, an Acacia Lantern Publishing company", printed-by-Amazon line if KDP requires one [TO VERIFY]. No links, no QR codes |
| 3 | R | Dedication (text TBD; who writes it is Mr P's call), with Fizz peeking from behind the dedication line: a small spot. The first lilac in the book |
| 4-27 | | Story, spreads 1-12 |
| 28-29 | spread | Sami's Brave Steps (62 words): five steps in a loose path across the spread, not a grid. Spots of Sami and a small Fizz. A blank space framed by a hand-drawn pencil line for "Draw it", at least 3 x 3 in, on the right page away from the gutter |
| 30-31 | spread | For grown-ups (263 words, v3). Section label in Alegreya SC 500. One small pencil spot (Grandpa's hands, flower and candle). No links |
| 32 | L | About Acacia Lantern Heart (Marketer's text, about 60-80 words), **stacked Heart lockup**, a "Sami and Her Feelings" series line only if the name clears at G6 |
| Inside back cover | | Blank |

## 9. Cover

**Size (from the K2 formula, premium colour):** spine = 32 x 0.002347 in = **0.0751 in** (1.91 mm). Full wrap = 0.125 + 8.5 + 0.0751 + 8.5 + 0.125 = **17.325 x 8.75 in**. The real size comes from the K9 calculator template for 32 pp, premium colour, white paper. That template is downloaded only through condition-4 intake (the Head of Operations or Chief IT Officer checks it and saves it with its source). I download nothing myself.

**Spine:** no text, logo or mark. KDP requires at least 79 pages for spine text. With a 0.075 in spine and KDP's stated spine-shift tolerance (the page says "0.0125 in (3.2 mm)", which do not match each other [TO VERIFY]), the spine must be the **same background as the panels on either side**: unprinted or the same calm wash. A distinct spine colour would visibly wander onto front or back.

**Front:**
- Pencil-and-wash vignette on white. Sami in three-quarter view, walking with her backpack (not front-facing and not centred), and Fizz peeking out of the backpack (eyes and two bumps). **No speech bubble on the cover** (G4 ruling D3). White cover space sets it apart from the saturated covers of comparable titles.
- Title "Worry Came Too" in live Alegreya ExtraBold, Ink, in the upper third.
- **Horizontal Heart lockup** at the foot, at least 35 mm wide, on clear white with clear space equal to the cap-A height.
- All text and the lockup at least 0.375 in inside trim (KDP cover safe zone: 0.125 in in K2, 0.25 in in K3; house: 0.375 in).
- Lettering is only the title, credit line and lockup. No lettering inside the art (B9).

**Back:**
- Blurb area, upper left, about 4.5 x 3 in, for the Marketer's 50-70 words at 13-14 pt Alegreya. "A story about worry" label in Alegreya SC 500. "Ages 4-7" label.
- A small Fizz-asleep-in-pocket spot.
- **Barcode area:** 2 x 1.2 in (50.8 x 30.5 mm) at lower right, at least 0.25 in from trim and spine. Kept as unprinted white with 0.125 in extra clear around it. KDP adds the barcode automatically if none is supplied (K4).
- Mark-only lantern is optional. If used: at least 8 mm tall, and from `hq/brand/acacia-lantern-mark.svg` only.
- No price, no QR code, no links.

**File:** a single PDF, CMYK images, fonts embedded, no spot colours or mixed colour spaces, 40 MB or less recommended (K2). 300 DPI minimum.

## 10. Ebook (fixed layout)

- **Type:** fixed layout (EPUB 3 pre-paginated, KF8), square page in the art's ratio (1:1). Single pages in portrait, facing pages in landscape. Spread 11 is the one spread that must be set as facing pages.
- **Images:** sRGB JPEG, made from the RGB masters, not from the CMYK print files. Proposed size 2400 x 2400 px per page [TO VERIFY against the current Kindle fixed-layout guidance; K6 only covers the pop-up and comic case, where 300 ppi and an `original-resolution` value are required].
- **Live text, not text baked into the picture**, so it can be resized and read aloud, and for accessibility. **Conflict:** K7 says Kindle Create "doesn't offer text formatting features" and expects text to be added to the images beforehand. Text baked into images breaks our live-text and accessibility rule. Kindle Create is also on the skill's "not yet vetted" list. So the ebook route is **undecided** (open issue 4). Options for the Head of Operations to raise with the Chief Book Designer and the CSO: (a) a hand-built EPUB 3 fixed layout with live text (a tool such as Sigil needs CSO review first); (b) Kindle Create with baked text plus full alt text, accepting the accessibility loss (not recommended).
- **File size:** the Finance draft assumes 5 MB for the 70% royalty, and at about 14 MB the 35% rate pays more. About 32 pages at 2400 px is likely 10-18 MB. **Target: 10 MB or less** (about 1800 px pages at moderate JPEG quality). Finance should confirm the break-even [TO VERIFY delivery-fee basis].
- **Ebook cover:** 2560 x 2560 px sRGB JPEG, square to match the book. K8 recommends 2560 x 1600 (1.6:1) but accepts other ratios up to 10,000 px per side [TO VERIFY that a square thumbnail displays well].

## 11. Accessibility

- **Contrast** (WCAG ratios, computed 2026-12-13): Ink on white 14.2:1; on Warm paper 14.0:1; on Paper 13.2:1; on a 30% wash blue-grey tint 11.0:1, mustard 11.2:1, terracotta 9.8:1. Ink on full Terracotta is only 3.8:1, so **text never sits on full-strength terracotta**. Graphite on full wash blue-grey is 3.6:1, so graphite is never used for text. Story text needs at least 7:1, which all the above meet except the two noted.
- **Live text everywhere** in print and ebook. No words in the art (B9, lane rule 4).
- **Alt text plan:** one alt text per page image, 1-2 sentences, written by the Book Designer from the art and checked by the Subject Expert. Each says who is there, what they are doing and Fizz's size and place (Fizz's size carries the meaning). No "image of". Decorative spots get empty alt text. Reading order: narrative text, then the Fizz bubble, as in the manuscript.
- No meaning carried by colour alone: Fizz's size and bubble size carry the worry, not only lilac.
- Minimum child-facing text 14 pt (the tiny Fizz bubbles); adult text 9 pt (copyright only).

## 12. Flatplan (32 pages)

Words = story words per spread, Fizz bubble text included (script count of manuscript v2). Layout letters are from section 6.

| Pages | Side | Content | Words | Layout | Art (lane 3) | Text placement | Sami placement / notes |
|---|---|---|---|---|---|---|---|
| 1 | R | Title page | 3 | — | Small Fizz-free spot of the paper-plate Sun | Title upper third; stacked lockup at foot | — |
| 2 | L | Copyright + AI note | ~80 | — | None | Lower third, 9/12 pt | — |
| 3 | R | Dedication | TBD | F | Fizz peeking behind the line | Centre-low | First lilac |
| 4-5 | spread | 1 Rehearsal | 51 | A | Wide vignette band across lower two-thirds: class in costumes (cloud in wheelchair, tree with hearing aid, moon, birds). Fizz drops into the backpack on a peg, right page, **above or inside of the last-line block**, at least 0.5 in from the outside trim | Lines 1-4 upper left; "Sami's arms came down." mid-right; "Something small and lilac… Nobody saw." lower outside right, before the turn, with 0.25 in calm round it | Sami in the middle of the class line, in the **middle third of the left page** (D1), clear of the 0.75 in spine zone and off the spread's centre |
| 6-7 | spread | 2 Bus | 58 | D | Close crop of bus interior on right page: Grandpa's microphone hand, Sami, backpack, a sliver of Fizz lilac at the zipper. Window on left page with the pancake sign drawn as a pancake stack only | Narration in a left-page column beside the window; tiny bubble at the zipper; last 2 lines tight under the backpack (type touching art) | Seated, three-quarter, facing into the spread, at least 0.75 in from spine |
| 8-9 | spread | 3 Home, three what-ifs | 64 | B | Three unboxed moments stepping up from lower left to upper right: Fizz peeking out of a sneaker's opening (the sneaker gets no eyes), cracker bowl, two feet behind TV. Fizz grows each time | Each moment's text sits under it; moment (a)'s text ends at least 0.625 in above the bottom trim; bubbles grow 17→20→23 pt (sizes in 4a) | Sami never looks at Fizz; profile and back views |
| 10-11 | spread | 4 Dinner | 54 | C | Left: tall vignette of table and soup, Grandpa over his glasses. Right: under-table crop, **socked** feet on bulging Fizz (comic, no pain) | Left top: narration. Right: the two biggest bubbles (28, 34 pt Bold) in the calm top 3.75 in of the page (4a). "Her spoon clattered. / Grandpa passed the bread." quiet at lower outside right | Sami seated side-on |
| 12-13 | spread | 5 Mirror | 41 | E | Right page: the mirror, the book's only hard rectangle, Fizz-foam eyes filling it (turn reveal); glass at least 5.5 x 5.5 in with a calm 5.0 x 2.4 in centre for the bubble (4a). Left: small Sami brushing; Grandpa on the tub edge, lower left | Left: lines 1-2 top; right: 44 pt bubble inside the mirror; "I'm not doing the play." and Grandpa's lines lower left beside him | Sami's normal reflection; bright, no looming |
| 14-15 | spread | 6 Naming | 74 | C | Left: the same mirror redrawn at about 60% of spread 5's size (a visual rhyme for the shrink), Grandpa nodding. Right: soap dish **on the low shelf beside the sink** (one place for spreads 6-8) with quiet Fizz, low, much white | Dialogue column left (18/27); bubble 17 pt by the mirror; last line beside the soap dish | Sami side-on, pulling her cuff |
| 16-17 | spread | 7 Breathing | 96 | A | Sami on left page facing right, Grandpa on right page facing left: the gutter is the empty air the breath crosses. Hands at least 0.75 in from spine. Fizz small on the soap dish on the same low shelf, right page outside, clear of the refrain and at least 0.5 in from trim (replaces "top corner", D5) | Refrain stepped down the spread, three times, with extra space; "Oops. Sleepy candle." beside Grandpa's drooping finger | Profile; no key action in the gutter |
| 18-19 | spread | 8 Both at once | 77 | D | Left: close crop at eye level of Sami and Fizz on the soap dish (same low shelf), Grandpa's shoulder cropped at the edge | Right page text on white (18/27); the white sits on the right this time | Sami three-quarter, looking at Fizz |
| 20-21 | spread | 9 Practice | 79 | B | Three steps getting bigger: Teddy with Grandpa clapping its paws (small, left top), Sami practising to Grandpa on the rug (medium, left bottom), phone call with Mama in a break room (large, right) | Text by each step; the "the… the…" wobble line set with real spacing, not italics | Centred front-facing allowed once, here: centred on the left page only, never on the spread's centre |
| 22-23 | spread | 10 Sleepy Fizz | 19 | F | Small bedroom vignette, lower right: door ajar, mustard wedge of hall light across the quilt, nightlight, thumb-sized Fizz yawning beside Teddy. Nothing dark | 24/34 pt, left page, low, lots of air | Eyes closed, side view |
| 24-25 | spread | 11 Stage | 89 | **G (the only full bleed)** | Left: wings, curtain in a terracotta and mustard wash, 30% tint or paler under text (D2), Sami in **three-quarter side view** patting the tabard pocket so the hand and lilac bump are seen (Fizz 0.3 H, D4); Sami beside the text, never under it. Right: the stage from Sami's side, a friendly audience shown by overlap and value (no blur), a baby at the back, Mama mid-skid at the back door | Narration on calm curtain area left (contrast at least 7:1, or a reserved pale area); "I AM THE SUN!" 36 pt Bold on the calm back wall, right-page upper; "A pair of work shoes…" lower outside right on bare stage floor, no audience figures or Mama in that corner | Three-quarter side view in the wings, back to us on stage; second permitted centred moment not used |
| 26-27 | spread | 12 Pancakes | 44 | A | Wide vignette by the classroom door, left of centre: Sami between Grandpa and Mama, the bent ray, the pocket lump. The same pancake-stack sign through the window, right | Right page upper; the last exchange at lower outside right, small sleep bubble 14 pt | Three-quarter, squeezed between adults |
| 28-29 | spread | Sami's Brave Steps | 62 | B (path) | Five spots along a loose path, drawing frame right | Step labels Alegreya SC 500 | — |
| 30-31 | spread | For grown-ups | 263 | text | One small pencil spot | 13/19.5 pt, two columns, one per page | — |
| 32 | L | About Acacia Lantern Heart | ~70 | — | None or the mark | Stacked lockup | — |

Layout sequence 1-12: A D B C E C A D B F G A. Same-type spreads never sit next to each other.

## 13. Points the Illustrator's storyboard needs to resolve

Written before the storyboard. **All eight are resolved in `art/storyboard.md` and `art/art-briefs.md` (checked at G4, 2026-12-13):** 1 looser, paler pencil audience, no blur; 2 flat lilac sliver; 3 picture-only sign; 4 two small eyes (Subject Expert ruled, concept updated); 5 middle third of the left page (D1); 6 flat mustard shapes; 7 spread 11 only; 8 text areas marked, with the spread 11 and spread 4 conditions in sections 4a and 5.

1. **Spread 11 "audience soft and blurred"** (manuscript art note) conflicts with blacklist B5 (no blur; depth only through overlap, scale and colour). Draw the audience as looser, paler pencil instead.
2. **Spread 2 "thin lilac glow at the zipper"** conflicts with B5 (no glow). Show a sliver of Fizz's flat lilac instead.
3. **Pancake-place sign (spreads 2 and 12)** must not carry lettering in the art (B9, lane rule 4). Draw a pancake-stack picture sign only. If a word is wanted, I set it as live text on its own layer, and the Subject Expert checks it.
4. **Concept "Fizz with big eyes"** conflicts with lane 3's "two small eyes, no catchlights" and B3. The lane wins.
5. **Spread 1 "Sami in the middle"** counts toward B7. Keep her central within the class line but off the spread's centre (see flatplan).
6. **Spread 4 "warm light", spread 10 "hall light"**: show these as flat Mustard wash shapes, never as glow or light shafts (B5).
7. **Spread 11 is the only full bleed** (lane). All key action at least 0.75 in from the spine and 0.5 in from the outside trim; art extended 0.125 in into bleed.
8. **Text space:** spreads 7, 9 and 11 (79-96 words) need the most calm white or pale wash. The Illustrator should leave the areas marked in section 12.

## 14. Apps and tools (to be recorded in `design/production-notes.md`)

- DesignCraft 0.22.0, PhotoCraft 0.24.6, VectorCraft 0.25.3 (series ornaments only, never the lantern), PdfCraft 0.23.2: all pinned and notarized in the install record. CLI only if the same release; localhost only; one request at a time; files in `design/work/` only, after the Chief IT Officer adds it to `.gitignore`.
- Preflight before G5 and G7: Poppler `pdfinfo -box`, `pdffonts`, `pdfimages -list`, and Ghostscript inkcov (CSO-cleared, read-only, group-made PDFs only). Reports saved as `design/preflight-<file>-<date>.md` with tool versions.
- ArtCraft Studio is never used. Kindle Create, Sigil, InDesign and Affinity are not vetted.

## 15. Open issues

1. Alegreya and Alegreya SC are not installed. The Head of Operations should request installation from the official source (agents install nothing).
2. Print text colour: Ink #2F2A25 as a four-colour build versus K-only. Decision for the Group Chief Book Designer, raised through the Head of Operations.
3. KDP printer ICC profile and cover template both need condition-4 intake before I open them. Neither is in the repo yet.
4. The ebook route is undecided: Kindle Create bakes text into images and is unvetted. Needs a CSO review of an EPUB route.
5. All KDP figures come from stored copies dated 2026-10-27 and need a live recheck before G5. Gaps: ink limit, ICC profile, fixed-layout image size and the spine-shift figure.
6. Credit line, dedication text and AI disclosure wording are Mr P's decisions.
7. A printed proof (cost, Mr P) is the only reliable check of skin tone and Fizz lilac in print.
8. ~~No storyboard exists yet.~~ Resolved at G4: flatplan updated to the accepted storyboard changes (section 16).
9. Bubble sizes in 4a are estimates until I set the text in DesignCraft (needs the fonts, issue 1). I send the bubble-text guide layer before finals.

## 16. G4 rulings on the Illustrator's proposed changes (2026-12-13)

| ID | Proposal | Ruling | Reason |
|---|---|---|---|
| D1 | Spread 1: Sami in the middle third of the left page, not the right third | **Accept** | The right third of the left page runs into the 0.75 in spine zone, where her raised hands would fall. She is still off the spread's centre (B7). Flatplan updated |
| D2 | Spread 11: curtain 30% tint or paler under text, stronger colour at the edges; bare-paper gap if still busy | **Accept**, with the condition that no figures, pencil texture or blooms sit under the words, on all three spread 11 text areas | Matches the contrast table (terracotta 30% tint 9.8:1, mustard 11.2:1) and the no-Paper-panel rule. Section 5 updated |
| D3 | Cover: no bubble, or a live "What if...?" | **Accept "no bubble"; reject the live-text bubble** | At thumbnail size a small bubble reads as clutter next to the title, competes with it as a second line of type, and an empty one looks unfinished. The bare-paper cover is our difference from the comparables. Section 9 updated |
| D4 | Spread 11 Fizz 0.3 H (was 0.2) | **Accept** | Keeps Fizz's size in step with the 17 pt "small" bubble (6.3). Bubble table unchanged. Subject Expert also accepted |
| D5 | Spread 7: soap dish moves to a shelf top right | **Accept as superseded** by the Subject Expert's change 3 | One location (a low shelf beside the sink) for spreads 6, 7 and 8. Flatplan rows 6-8 updated; "top corner" withdrawn |
| (unlisted) | Spread 9 medium step is Sami practising, not Grandpa | **Accept** | Closer to the text and keeps the one centred pose; centred on the left page only |
| Bubble minimum | Asked for by the Illustrator (open issue 8) | **Set** in 4a | Bubble outline is drawn round my set-text guide layer |

