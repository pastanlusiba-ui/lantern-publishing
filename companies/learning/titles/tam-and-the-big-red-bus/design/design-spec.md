# Design spec: Tam and the Big Red Bus (Lantern First Readers, Stage 1)

Owner: lantern-learning-book-designer (AI agent). Date: 2026-12-13. Status: draft for the Illustrator (canvas spec) and for G4 layout-fit review; not a gate submission. **v1.1, 2026-12-13:** flatplan and page rules updated after my G4 v1 review of the Illustrator's storyboard (see `G4-submission-v1.md`, Book Designer review). **v1.2, 2026-12-16 (done by Claude Duet acting as lantern-learning-book-designer):** Andika set as the recommended default (release 7.000), with the decision left to Mr P (dashboard D-006); explicit rule that decodable text never sits inside the art; acacia replaced by the Nandi flame tree; lion removed from the bus; overprint values corrected to HQ ruling 1; copyright credit wording added; manuscript reference now `manuscript-v3.md`.
Lane: **Lane 7, Learning** (`hq/standards/2026-12-13-visual-lanes.md`): monoline pen line plus three overprinting spot inks on Paper.
Sources read: `concept.md`, `plan.md`, `manuscript/manuscript-v2.md` (now v3) and `story1-6.txt` (the checked text), `budget-draft.md`, `hq/policies/brand.md`, `hq/brand/companies/learning/`, the visual-lanes standard, the `group-design-books-with-designcraft-pdfcraft` skill, the CSO's ArtCraft review and `hq/security/tool-reviews.md`.
No app has been opened. This file is the "spec first" step (skill step 1) and stands in for `design/spec.md`.

Status marks: **[KDP checked]** = read on a kdp.amazon.com help page on 2026-12-13 (the fetch tool served stored copies dated 2026-10-26 to 2026-10-28; re-check the same pages at G5 and again at G7). **[TO VERIFY]** = not confirmed.

---

## 1. Format and print

| Item | Value | Status / source |
|---|---|---|
| Product | KDP paperback, perfect bound, colour interior | concept, plan |
| Trim | 8.5 x 8.5 in (215.9 x 215.9 mm). Listed by KDP as a **large trim** (wider than 6.12 in), which carries different printing costs | [KDP checked] GVBQ3CMEQW3W2VL6 |
| Ink and paper | **Premium colour, white paper.** Standard colour needs at least **72 pages** at this trim, so 48 pp must be premium (24-590 pp allowed) | [KDP checked] GVBQ3CMEQW3W2VL6. Finance: large-trim premium rates still [TO VERIFY] in `budget-draft.md` |
| Page count | **48** (even; KDP minimum 24; KDP rounds odd counts up) | [KDP checked] G201857950 |
| Bleed | Yes. 0.125 in (3.2 mm) top, bottom and outside. Interior page size with bleed **8.625 x 8.75 in**. If one page bleeds, every page is set up with bleed | [KDP checked] GVBQ3CMEQW3W2VL6 |
| KDP minimum margins | Inside (gutter) 0.375 in for 24-150 pp; outside, top, bottom at least 0.375 in with bleed | [KDP checked] GVBQ3CMEQW3W2VL6 |
| Line weight minimum | 0.75 pt (lane line is 1.2 pt: passes) | [KDP checked] G201857950 |
| Minimum font size | 7 pt (smallest here is 9 pt, copyright page) | [KDP checked] G201857950 |
| Images | 300 ppi minimum at final size (KDP suggests no more than 600) | [KDP checked] G201857950 |
| PDF | Single pages, fonts embedded, transparency flattened, no crop or trim marks, not encrypted, under 650 MB | [KDP checked] G201857950 |
| Total ink limit | KDP publishes none on the pages read. Working limit **240%** until confirmed | [TO VERIFY] |

### Our margins and grid (inside the KDP minimums)
All measured from the trim edge. Mirror on left/right pages.

| | Value | Why |
|---|---|---|
| Inside margin (text) | 0.75 in (19 mm) | KDP needs 0.375; the house skill wants 0.5 in clear each side of the spine; 0.75 keeps any word well out of the fold |
| Inside clear zone (art) | 0.5 in (13 mm) each side of the spine: no face, hand, Peg, speech pose or key action | skill step 5 |
| Outside margin | 0.5 in (12.7 mm) | KDP 0.375 with bleed, plus a little air |
| Top margin (art window, no text) | art may bleed off the top; keep faces and Peg 0.5 in below trim | |
| Bottom margin (text) | 0.45 in to the last descender | KDP 0.375 with bleed |
| Live text width | 7.25 in (8.5 - 0.75 - 0.5) | longest line is 27 characters ("No, Peg! Get off the bus!" in quotes), about 5.4 in at 26 pt Andika |
| Baseline grid | **40 pt** (= body leading), starting from the first baseline of the text panel | lines back up across a spread |
| Columns | one column for story pages; a 4-column grid (gutter 0.2 in) for the sound chart, word lists and back matter | |

### The two zones of every story page
- **Art window:** the top **5.125 in** of the trim, plus 0.125 in bleed at the top and the outside edge (and across the fold on the two planned panorama spreads, 12-13 and 34-35, section 5). Art lives only here.
- **Text panel:** a band of Paper #FBF6EC across the bottom **3.375 in** of the trim, running into the bottom and outside bleed (and across the fold, so a spread reads as one continuous paper strip). **Same place and size on every story page**, as the lane and the concept require. Art never runs under it. The panel edge is a straight horizontal line; the art window's bottom edge is where art stops, with the book's fixed 0.3 mm registration offset allowed on the art side only.
- Panel size is set by the longest pages: story 4 p6 and story 6 p6 have five lines. Five lines at 26/40 pt plus 0.3 in top padding and 0.45 in bottom margin = 3.33 in. Every other page has 1-4 lines and leaves calm Paper below; the first line always starts on the same baseline, so the child's eye knows where to go.

---

## 2. Typefaces (all SIL Open Font License 1.1)

| Use | Face | Licence |
|---|---|---|
| Child reading text (stories, word lists, sounds) | **Andika** (SIL), Regular; Bold for story titles only. Default single-storey a and g (do not switch on `ss01`, which gives double-storey forms) | OFL-1.1: https://openfontlicense.org (licence text) and https://software.sil.org/andika/ (SIL product page, release **7.000**, 3 June 2025; checked 2026-12-16, see `research/g1-brief-v1.md` section 3). OFL conditions that bite: the font may be embedded in the PDF and ebook; it may not be sold on its own; any modified version may not use the name Andika (we do not modify it) |
| Grown-up text (copyright, how to use, read-it-again prompts, back matter), cover title | **Alegreya** (Juan Pablo del Peral, HT Fonts), Regular and Bold | OFL-1.1: https://fontsource.org/fonts/alegreya/about; source https://github.com/huertatipografica/Alegreya and https://github.com/googlefonts/Alegreya |
| Brand line: company and series names, labels | **Alegreya SC 500**, tracking 0.08em, Ink #2F2A25 (`hq/policies/brand.md`) | OFL-1.1: https://fontsource.org/fonts/alegreya-sc/about [TO VERIFY page wording] |
| Company lockup | supplied files only, text already outlined: `hq/brand/companies/learning/acacia-lantern-learning-{horizontal,stacked}.svg` | brand guide |

**Andika is the recommended default, and the decision is Mr P's (dashboard D-006).** Everything in this spec is set for Andika. Why: single-storey a and g by default (the shapes children are taught to write), clear b/d/p/q and I/l/1 shapes, made by SIL for beginning readers, free under the OFL with embedding allowed. Until Mr P says yes, it stays a Decisions item, and the Group Chief Book Designer's agreement (lanes open issue 4) goes with it.

**Fallback if Andika is refused: Alegreya Medium (500)**, the approved house body face, so no exception is needed.
- Size **28 pt / 42 pt** leading (Alegreya's x-height is smaller than Andika's; 28 pt keeps the same apparent size [TO VERIFY with a printed proof]). Panel grows to **3.5 in** and the art window shrinks to 5.0 in; baseline grid 42 pt. Everything else stays.
- Known cost: Alegreya has double-storey **a** and **g**, which many phonics programmes do not teach first. Mitigation: the sound chart shows both shapes of a and g side by side with a grown-up note ("the book prints a and g like this"); the Subject Expert must agree this is acceptable for Stage 1.
- Do not substitute any other "dyslexia" or infant font without the Chief Book Designer: the only open-licence options I would propose are Andika (first choice) or this fallback.

### Sizes and leading (ages 4-6, dyslexia-friendly)
| Style | Face | Size / leading | Notes |
|---|---|---|---|
| Story text | Andika Regular | **26 / 40 pt** (154%) | ragged right, left-aligned, no hyphenation, never justified, one sentence per line exactly as in `story<n>.txt`; word space +15%, tracking +10 (1/1000 em) |
| Story title (p1 of each story, first line of the panel) | Andika Bold | 32 / 40 pt | sentence as written ("Tam Naps"); the title line is checked text |
| Story label (p1, above the title, in the panel) | Alegreya SC 500, 0.08em | 12 pt, Ink | "Story 1" only; grown-up label |
| New sounds (read-it-again pages, sound chart) | Andika Regular | 48 pt | lowercase, letter-spaced 0.2em so each grapheme stands alone; **never** in small caps or capitals (that changes the letter shapes the child is learning) |
| Word lists | Andika Regular | 24 / 36 pt | in a 4-column grid, one word per cell |
| Tricky words | Andika Regular | 24 / 36 pt | each inside a 1 pt Ink dashed rounded box; identified by shape, not colour |
| Grown-up body | Alegreya Regular | 13 / 19 pt | ragged right |
| Grown-up headings | Alegreya SC 500 | 16 pt, 0.08em | "For grown-ups: Read it again", "Sounds in this book" |
| Folio | Alegreya Regular | 10 pt, Ink | outside bottom corner of the panel; see open issue 6 |
| Copyright page | Alegreya Regular | 9 / 13 pt | |

Rules for all child text: no italics, no underlines, no capitals for emphasis, bold only for the story title, no word split across lines, quotation marks straight from the `.txt` file (curly marks set by style, checked by eye), text only on Paper.

---

## 3. Text placement by page type
| Page type | Text placement |
|---|---|
| Story page | Panel only. Lines start at the inside text margin on right pages and the outside margin (0.5 in) on left pages; first baseline 0.3 in + one ascender below the panel top. Speech stays in the panel in quotation marks (see open issue 3 on speech bubbles) |
| Story p1 | Panel: "Story n" label, then title line (Andika Bold), then the story lines on the same 40 pt grid. Pages 1 have at most 3 story lines, so 4 lines plus the label fit |
| Read it again (one per story) | Full-page Paper, no art window. Top: grown-up heading; new sounds at 48 pt; "Words to sound out" grid; tricky words in boxes; the question for grown-ups in Alegreya at the bottom. One small wordless spot of Peg in the outside corner (Paper, line and one ink) |
| Sound chart | Full-page Paper. 5-row table: set label (Alegreya SC), sounds (Andika 48 pt), example words (Andika 24 pt). Tricky words row below in boxes |
| Contents / how to use | Grown-up page, Alegreya. Story titles in the contents are in Andika (child-readable, checked text) with page numbers |
| Title, copyright, about | See section 7 |

Text never on art, never across the fold, never within 0.75 in of the spine.

---

## 4. How type and art work together in Lane 7 (avoiding a templated look)
The fixed panel is a reading aid, so all the variety goes into the art window, deliberately and by plan, not by chance:

1. **Nine layouts for the art window, rotated so no layout appears on more than two pages in a row:**
   - **W** Wide establishing: full window to bleed, low horizon, figures small. Used at the start of each story (lane rule) and nowhere else in that story.
   - **M** Mid shot at Tam's eye level, hero off-centre (left or right third).
   - **C** Close-up crop: a face, hands or an object cropped by the window edge.
   - **S3** Strip of three panels inside the window, Paper gutters 4 mm, read left to right, for "and then, and then" beats.
   - **V** Vignette on Paper: figures with no background float on Paper, so the window and the panel read as one quiet page. Used for calm or big-joke beats.
   - **H** High wide view: from above and behind, figures small, for a wide scene inside a story so W stays the story-start signal (p37). Added at G4.
   - **P** Panorama: the art window crosses the fold on a spread (faces and Peg kept 0.5 in clear of the spine). Two in the book: stories 2 (12-13) and 5 (34-35). The S6 panorama was dropped at G4: in Kenya (left-hand traffic) the door side shows only on a bus facing left, so it cannot pull in left to right across the fold.
   - **T** Thought bubbles: picture-only bubbles (story 2 p3).
   - **J** Joke page: the biggest, simplest figures in the book on a flat ground of one ink (lane: "the biggest, simplest picture"). Last page of each story.
2. **Hero position alternates** (left third / right third / small in a wide scene). R3 on a left page and L3 on a right page are the spine side: figures there keep faces, hands and Peg at least 0.5 in from the spine. Tam centred and front-facing on at most 1 page in 4 (B7); the flatplan names the position for each page.
3. **One lead ink per story**, so the six stories feel like six places, inside the fixed five-colour palette: S1 Sun yellow (a sunny room), S2 Hill green (Nan's plot), S3 Bus red (Dad's cap) on yellow sun, S4 Paper and white flour (the quietest, most open pages), S5 Hill green with the town small below, S6 Bus red.
4. **Scale shifts at the page turn:** wide to close, close to wide; never two same-scale shots in a row inside a story (comics rule borrowed for rhythm).
5. **Ground plane changes:** flat colour ground, Paper ground (vignette), horizon line, interior wall; at most three background elements per page (lane).
6. **No letters, numbers or signs anywhere in the art**: newspaper as grey lines, no bus-stop sign at all (shelter roof and bench show the stop; ruled at G4), the bus decoration patterns only (stars, wave band, yellow and Paper stripes, rosettes; no lion or any animal), market stalls by fruit and cloth.
6a. **Decodable text never sits inside the art.** Every word a child reads (story lines, titles, word lists, sounds) is live Andika type in the Paper text panel or on a Paper page, set from `story<n>.txt`. Nothing the child reads is painted, drawn, lettered or baked into a picture, in print or in the ebook. **The picture supports the words:** it shows exactly what that page's lines say, in line order where there are panels, and adds no extra plot, so a child who sounds out the words can check them against the picture. G5 re-runs the decodable check on laid-out pages.
7. **Colour-blind safety:** Bus red and Hill green are nearly the same lightness (contrast 1.25:1), so a red bus on a green hill (S6 p5) can merge for red-green colour-blind readers. Always separate them with the line ink outline and a strip of Paper or Sun yellow (road, sky), and never use red against green as the only clue to anything.

---

## 5. Page-by-page flatplan (48 pp, page 1 on the right)
Story pages run R-L-R-L-R-L for stories 1, 3, 5 and L-R-L-R-L-R for stories 2, 4, 6. This is chosen on purpose so that the page turns fall where the text needs them:
- Story 2: turn between p4 "Tip, tip, tip..." and p5 "It is a cat!" (the manuscript's page-turn pause). Works only if story 2 starts on a left page.
- Story 5: turn between p5 "And Peg the hen?" and p6 "Peg sits on Dad!" (required by the G3 review). Works only if story 5 starts on a right page.
- Stories 1 and 3: the last-page joke lands on a left page after a turn. Stories 4 and 6: the joke is inside the page (the buns; the horn), so the facing page does not spoil it.

| pp | Side | Content | Lines | Art layout and hero position | Notes |
|---|---|---|---|---|---|
| 1 | R | Title page | - | V: Peg alone, small, on Paper | Title (Alegreya Bold), subtitle, series in Alegreya SC 500, stacked Learning lockup at least 25 mm wide |
| 2 | L | Copyright and credits | - | none | section 7 |
| 3 | R | Contents; how to use this book | - | none | grown-up text |
| 4 | L | Sound chart "Sounds in this book" | - | none | faces story 1 p1 |
| 5 | R | S1 p1 "Tam naps." | 2 + title | W: sunny room, Tam on mat small left, Peg asleep on sill right | lead ink yellow |
| 6 | L | S1 p2 "Dad taps a pan." | 2 | M: Dad right third, pan held a step away at the foot of the mat (never by Tam's ear); Peg's eyes pop | sound lines only, no letters |
| 7 | R | S1 p3 "Tam is mad." | 2 | C: Tam upright, arms folded, cropped at waist, left third | speaker shown by pose and open mouth; only the speaker's mouth open (agreed at G4) |
| 8 | L | S1 p4 "Dad sits." | 3 | S3: sits / sips / naps; Tam in doorway in panel 3 | one panel per line |
| 9 | R | S1 p5 "Tam taps a pan." | 4 | M: Dad upright right; pan and plain tin on a low side table beside the sofa (not by Dad's ear), Tam left tapping each with the wooden spoon (no words on tin) | mirror of p7 (G4: Subject Expert condition 3) |
| 10 | L | S1 p6 "Nan taps a pan!" | 3 | J: sofa sleepers, Nan big in doorway with the biggest pan, Peg on her shoulder | after turn |
| 11 | R | Read it again, story 1 | list | Peg spot | |
| 12 | L | S2 p1 "Nan and Tam dig." | 2 + title | **P (12-13)**: Nan's plot across the spread, sukuma wiki rows; Nan left page, Tam right page | lead ink green; faces 0.5 in from spine |
| 13 | R | S2 p2 "Tam digs a pit." | 3 | P continued: Tam's spade on the pot rim, Tam pointing back to Nan | |
| 14 | L | S2 p3 "Is it a map?" | 3 | T: three picture bubbles (map with dotted path and star, no X; tin can; dog); ear over the rim | one bubble per line, same order as the lines |
| 15 | R | S2 p4 "Tam tips the pot." | 3 | M: Nan and Tam tilting the pot, low angle, both off-centre | ellipsis before the turn |
| 16 | L | S2 p5 "It is a cat!" | 2 | C: ginger cat close R3 (spine side: keep 0.5 in clear), fur up; Nan and Tam leaning back at the outside edge; Peg small at the edge | after turn |
| 17 | R | S2 p6 "The cat digs." | 4 | J: cat asleep in the pit, Tam in the pot, Peg on the rim | |
| 18 | L | Read it again, story 2 | list | Peg spot | faces S3 p1 |
| 19 | R | S3 p1 "Dad gets a red cap." | 2 + title | W: yard, bench, sun; Dad small, right | lead ink red on yellow; newspaper as grey lines |
| 20 | L | S3 p2 "Peg runs up." | 3 | M: Dad on bench R3 (spine side: Dad's face and Peg 0.5 in clear); one Peg settling on the cap, a dashed motion path from the ground up his leg, arm and shoulder | G4: one Peg, no ghost copies |
| 21 | R | S3 p3 "Get up, Peg!" | 3 | C: Dad's face cross-eyed, Peg asleep on the cap; Tam enters at edge | |
| 22 | L | S3 p4 "Tam tugs." | 4 | S3: Tam tugs / Dad tugs / cap comes off with Peg on it | nobody pulls Peg |
| 23 | R | S3 p5 "Tam gets nuts in a cup." | 4 | M: cap on the ground, Tam pouring nuts left, Peg running right | |
| 24 | L | S3 p6 "Dad gets the cap." | 4 | J: Dad smug, Peg back on top, Tam laughing small | after turn |
| 25 | R | Read it again, story 3 | list | Peg spot | |
| 26 | L | S4 p1 "Nan gets a big bag." | 3 + title | W: Nan's kitchen, Peg on the fridge, plain flour bag | lead: Paper and flour white; no oven |
| 27 | R | S4 p2 "Tam tips the bag." | 2 | C: flour cloud, Tam's eyes and cornrows peeking through; Peg's tail at the table edge | cloud is Paper with line, not a gradient |
| 28 | L | S4 p3 "Peg the hen hops up." | 3 | M: Peg on table pecking; Nan's hand from the edge | |
| 29 | R | S4 p4 "Peg is a mess." | 3 | S3: Peg / Tam / Nan, flour patches building, eyes, brows, nose and mouth always visible (no white mask) | one portrait per line |
| 30 | L | S4 p5 "Nan and Tam pat the buns." | 3 | V: hands, dough, bun tin on Paper; no hot surface | |
| 31 | R | S4 p6 "A bun." x3, "A bun?", "No! A hen!" | 5 | J: the bun tin, four cups left to right, three buns then floury Peg as the fourth "bun"; Tam's finger from the right | panel lines 1-4 match cups 1-4 in order; line 5 "No! A hen!" answers the whole row. Writer's fallback "A bun, a bun, a bun." not needed (panel holds 5) |
| 32 | L | Read it again, story 4 | list | Peg spot | faces S5 p1 |
| 33 | R | S5 p1 "A big hill!" | 3 + title | W: hill, path, Nandi flame tree at the top; Peg already on Dad's back | lead ink green |
| 34 | L | S5 p2 "Up, up, up." | 4 | **P (34-35)**: the path climbs left to right across the spread; Tam ahead, Dad behind | |
| 35 | R | S5 p3 "Dad sits on a rock." | 3 | P continued: Dad on rock, right of spine, Peg behind his head | Dad clear of the fold |
| 36 | L | S5 p4 "Tam tugs Dad up." | 2 | M: Tam leaning back pulling (speaking), Dad rising, mouth closed | |
| 37 | R | S5 p5 "Tam gets to the top." | 4 | H: summit from above and behind, town small below (roof blocks, no signs), Tam arms up, Dad bent over, Peg half hidden | question on last line before the turn; relabelled W to H at G4 |
| 38 | L | S5 p6 "Peg sits on Dad!" | 1 | J: Dad straight, turned away, Peg on his back, Tam pointing | the only one-line page: big Paper area is intended |
| 39 | R | Read it again, story 5 | list | Peg spot | |
| 40 | L | S6 p1 "Nan and Tam sit and sit." | 3 + title | W: from the kerb; shelter (roof and bench, no sign) with Nan, Tam and Peg in L3 on the outside half; the bus arrives side-on **facing left**, door side toward us, entering from the spine side and heading for the shelter; decoration patterns only | lead ink red. Bus nose, door, Ken and all figures at least 0.5 in from the spine; only the bus's rear may meet the inside trim. G4: panorama dropped |
| 41 | R | S6 p2 "Nan gets on." | 3 | C: close on the open front door from the kerb: Nan's foot on the step, Tam holding her hand, Peg hopping up behind; Ken waving through the door; two seated passengers | door and faces 0.5 in from the spine (left edge of this page) |
| 42 | L | S6 p3 "No, Peg! Get off the bus!" | 3 | M: inside, Peg hopping seat back to Ken, bus parked, doors open | |
| 43 | R | S6 p4 "Ken runs the bus." | 3 | C: Ken turned round, laughing, Peg on his cap, hands off wheel | |
| 44 | L | S6 p5 "Ken pops Peg into his cap." | 3 | S3 (2 panels): cap-nest on front seat / bus going up the hill, same Nandi flame tree | red bus on green hill: keep a Paper road and line between them |
| 45 | R | S6 p6 "Ken taps." ... "Peg runs the bus!" | 5 | J: market (fruit, cloth, no signs), Peg pecking the horn, Ken's hand just lifted off it, Tam and Nan standing at the door, Nan holding Tam's hand; only Tam's mouth open | |
| 46 | L | Read it again, story 6 | list | Peg spot | |
| 47 | R | "Where is Peg?" answer key (grown-ups) and "Next: Stage 2" | - | small wordless thumbnails | grown-up text |
| 48 | L | About Acacia Lantern Learning; stacked lockup; final picture: Peg asleep in Ken's cap | - | V | logo on Paper |

Count of centred, front-facing Tam: planned 0 of 36 story pages (B7 limit 9). Panoramas: 2 spreads (12-13, 34-35). Peg appears on every story page, small and at the edge where the text does not name her (G4).
Read-it-again Peg spots: about 1.5 in, in the outside bottom corner of the Paper page, clear of the word grid and 0.5 in inside trim.

---

## 6. Colour and print notes
- **Premium colour, CMYK.** KDP prints four-colour; the "spot inks" are a look, not real spot plates. Each lane ink gets one fixed CMYK recipe, set once in the swatch file and used everywhere [recipes TO VERIFY by soft proof once a checked ICC profile comes through condition-4 intake].
- **Overprints are drawn, not set as PDF overprint.** Only two exist (HQ ruling 1 at G4 v1): red over yellow = **#B8290B** and green over yellow = **#49680F**, locked as swatches and made in the art as flat fills, flattened. Red never overprints green; every other colour meeting is a knockout. Do not rely on PDF overprint attributes: KDP asks for flattened transparency, and overprint settings can vanish or print differently.
- **Line ink #262626:** build as black only (about 90% K, no CMY) so a 1.2 pt line cannot mis-register into colour fringes. The lane's offset is set once for this book at **0.3 mm down and right**, between line and colour fills, made on purpose in the art.
- **Reading text:** brand Ink #2F2A25 is a four-colour mix. Small type in four colours risks fuzzy edges if plates shift. Proposal: print reading text in a black-dominant Ink build (K plus at most one light tint), or 100% K. Either is a brand-colour question for the Chief Book Designer (open issue 2). Ebook text uses true #2F2A25.
- **No rich black** on text or lines. Rich black, if ever needed for a large dark area, stays under the 240% working limit.
- **Paper panel #FBF6EC** prints as a very light tint on white KDP paper (the concept notes the paper is white). Very light tints can band or nearly disappear on digital presses [TO VERIFY with a proof copy, which is cost request 2 in `plan.md`]. If it bands, the fallback is to deepen the panel tint slightly; that needs the Chief Book Designer because Paper is a brand colour.
- **Ink coverage:** check every page with Ghostscript `inkcov` (CLEARED in `hq/security/tool-reviews.md`) against 240%. Flat overprint areas are the most likely to run high.
- **Images:** art at 300 ppi at final size: full page with bleed 2588 x 2625 px; art window (with top and outside bleed) 2588 x 1575 px; panorama windows (12-13, 34-35) 17.25 x 5.25 in = 5175 x 1575 px, with the fold line and a 0.5 in clear zone each side on the `GUIDES` layer. The Illustrator keeps the RGB master; I convert to CMYK with the checked ICC profile and fix any out-of-gamut orange in the red-over-yellow overprint by eye.

---

## 7. Front and back matter
| Page | Content |
|---|---|
| 1 Title | *Tam and the Big Red Bus* (Alegreya Bold 40 pt), *Six Stories to Sound Out* (Alegreya 18 pt), "Lantern First Readers · Stage 1" (Alegreya SC 500, 0.08em, Ink), stacked Learning lockup at least 25 mm wide with clear space = cap-A height, small vignette of Peg |
| 2 Copyright | Title, © line and year, Acacia Lantern Learning, an Acacia Lantern Publishing company; ISBN (KDP-assigned or own: [TO VERIFY], Mr P decides); AI disclosure text exactly as Mr P approves it from `ai-log.md`; font credits ("Set in Andika and Alegreya, SIL Open Font License"); phonics source credit, confirmed at G1 (Open Government Licence v3.0), optional, wording exactly: "Sound order follows Letters and Sounds Phase Two (DfES, 2007), Crown copyright, Open Government Licence v3.0." Never "validated", "approved" or "matched to" any programme; edition-neutral English note. No QR codes or links |
| 3 Contents and how to use | Six story titles (Andika) with new sounds per story and page numbers; the "How to use this book" grown-up note from the manuscript |
| 4 Sound chart | The manuscript's chart; tricky words in dashed boxes |
| 11, 18, 25, 32, 39, 46 | Read it again pages |
| 47 | "Where is Peg?" page list for grown-ups (stories 1-2 especially, where Peg cannot be named) and a one-line Stage 2 note (no price, link or promise of dates) |
| 48 | About Acacia Lantern Learning (two lines, grown-up text), stacked lockup, final vignette |

## 8. Cover direction
Built later from the KDP cover calculator template for 48 pp premium colour, which comes through condition-4 intake before any app opens it.

| Item | Value | Status |
|---|---|---|
| Spine width | 48 x 0.002347 in = **0.113 in** (2.86 mm) premium colour paper | formula [KDP checked] G201953020; final number from the calculator [TO VERIFY] |
| Full cover size | 0.125 + 8.5 + 0.113 + 8.5 + 0.125 = **17.363 x 8.75 in** | [TO VERIFY with calculator] |
| Spine text | **None.** KDP allows spine text only at 79 pages or more (80 with Cover Creator). Spine is plain colour continuing from front and back; no lockup (too narrow for the mark-alone minimum of 8 mm on a 2.86 mm spine) | [KDP checked] |
| Cover bleed | 0.125 in all outside edges | [KDP checked] |
| Safe zone | KDP: text at least 0.125 in inside trim (cover page) and 0.25 in from the outside edge (submission guidelines). We use **0.375 in** for all type and the lockup | [KDP checked] G201953020, G201857950 |
| Barcode area | Back cover, lower right, **2 x 1.2 in** (50.8 x 30.5 mm), white, at least 0.25 in from spine and trim; keep a Paper/white box with no art | [KDP checked] G5HDYGP4BXLX4RUW; lower-right position [TO VERIFY on the template] |
| Images | 300 ppi, CMYK, at 100% | [KDP checked] |

- **Front:** the big red bus, **pure side-on, facing left** (door side; a three-quarter view would show a number plate, B9; agreed at G4), parked at the stop on a Paper road, filling the lower two-thirds (decoration patterns only, stars, wave band, stripes and rosettes, no animals: no words, numbers or plates). Tam and Nan at the open front door in the front (left) third; Peg on Ken's cap seen through the cab side window. Nothing on the roof (G3 cliché ruling). Title on a calm Paper or Sun yellow sky area at the top, Alegreya Bold, never on the bus. Series line "Lantern First Readers · Stage 1" in Alegreya SC 500, Ink, 0.08em. **Horizontal Learning lockup** at least 35 mm wide on a Paper area, bottom outside corner, clear space respected. "Ages 4-6" small, near the series line.
- **Back:** blurb space (about 60 words, grown-up text, Alegreya 12/17 pt) in the upper half on Paper; a strip "Sounds in this book: s a t p i n m d g o c k ck e u r h b f ff l ll ss" in Andika lowercase (the concept: name the sounds, not a programme); a small wordless picture of Peg; barcode box bottom right; horizontal or mark-alone lantern only if space allows minimum sizes.
- **Colour:** Bus red leads the front, Sun yellow sky, Hill green ground with a Paper road between red and green (colour-blind rule).

## 9. Ebook (fixed layout)
- Illustrated title, so **fixed layout** (skill; concept). Page size 1:1 to match print; each page stands alone (spreads also work in landscape). Panoramas are drawn so each half reads by itself.
- Images in sRGB from the Illustrator's RGB master (not the CMYK print files). Build pages at 2400 x 2400 px minimum (KDP recommends images that hold up at 2x magnification; its reference device figure is 3840 x 2400) [square size TO VERIFY with Kindle Previewer].
- **Live text**, positioned absolutely over the Paper panel area, Andika embedded with `@font-face` (OFL allows embedding). Text is never baked into images.
- KDP: children's text at least 4 mm tall on a 7 in device can skip Region Magnification. Our 26 pt on an 8.5 in page displays at roughly 3 mm x-height on a 7 in screen, so plan for text pop-ups at 150% unless Kindle Previewer shows otherwise [TO VERIFY]. Source: https://kdp.amazon.com/en_US/help/topic/GFFHCXVPHRZW8SJ5
- EPUB 3 with `rendition:layout` pre-paginated is KDP's suggestion when text should enlarge separately from art (same page).
- Back cover: no barcode or price in the ebook.
- Ebook cover: JPEG, RGB, at least 300 ppi; KDP recommends 2560 x 1600 px (1.6:1); our square cover would be about 2560 x 2560 px within the 10,000 px limit [square ratio TO VERIFY]. https://kdp.amazon.com/en_US/help/topic/G6GTK3T3NUHKLEFX
- File size matters: the 70% royalty deducts delivery per MB (`budget-draft.md`). Flat-colour art compresses well; target under 10 MB [TO VERIFY].
- **Route not decided.** DesignCraft makes PDF only; Kindle Create, Kindle Kids' Book Creator, Sigil and Ace by DAISY are "not yet vetted" (skill). Any of them needs CSO review first, raised by my Head of Operations. Kindle Previewer is the KDP validation tool named on the help page; it is also not yet on the tool-review list [TO VERIFY].

## 10. Accessibility
| Check | Plan |
|---|---|
| Text contrast | Ink #2F2A25 on Paper #FBF6EC = **13.2:1**; 100% K on Paper = 19.5:1 (WCAG AAA is 7:1). Computed 2026-12-13 |
| Non-text contrast | Line ink on Paper 14.1:1. Bus red on Paper 4.8:1, Hill green 3.9:1, Sun yellow only **1.6:1**: yellow shapes always carry the line ink outline. Red vs green 1.25:1: never rely on red/green alone (section 4.7) |
| Dyslexia-friendly | Concept rules plus the skill: left-aligned ragged right, no justification or hyphenation, one sentence per line, 26 pt, leading 1.54, no italics/underline/caps emphasis, text on plain Paper, same position every page, open word space |
| Live text | All words live in print PDF (searchable, diffable at G5) and in the ebook |
| Alt text plan | One alt text per page, written by me from the final art (not the art notes), checked by the Subject Expert so it does not reveal page-turn jokes early, gives no words that are not in the story where that matters, and names Peg's position. Format: who, doing what, where Peg is (max 2 sentences). Stored in `design/alt-text.md` at G5 |
| Reading order | Ebook: story label, title, lines top to bottom; alt text after text on each page |
| Decodable check on layout | At G5 extract text from the print PDF (PdfCraft or Poppler `pdftotext`, cleared) and diff against `story1-6.txt`; Writer re-runs `decodable_check.py` |

## 11. Conflicts and notes for others
- **Illustrator's storyboard:** checked at G4 v1 (2026-12-13). Accepted: S6 panorama replaced by p40 W + p41 C; no bus-stop sign; p20 one Peg with a motion path; p37 relabelled H; cover pure side-on; Peg on every story page. Section 5 updated to match. Layout-fit conditions are in my review in `G4-submission-v1.md`.
- **Manuscript art notes vs lane (open issue 3):** the art notes ask for speech bubbles (S1 p3, S2 p2, S3 p3, S4 p1, S5 p1/p3/p4, S6 p3, S6 p6). The lane allows no lettering in art and the concept wants text in one fixed panel. All speech stays in the panel in quotation marks; the art shows the speaker by pose and open mouth (only the speaker's mouth open); no empty bubbles. **Agreed by the Subject Expert and Illustrator at G4 v1.**
- **S4 p6 bun lines:** the art note asks for one "A bun." under each bun. Putting text in the art window breaks the fixed panel. Ruled at G4: four cups match panel lines 1-4 in order; line 5 "No! A hen!" sits under them; fallback line not needed.
- **S2 p3 thought bubbles:** pictures only; the map has a dotted path and a star, no X (G3 ruling).
- Finance: confirm large-trim premium colour print cost at 48 pp (`budget-draft.md` was from memory).

## 12. Open issues (for my Head of Operations)
1. **Andika** is the recommended default; the decision is Mr P's (dashboard D-006), with the Group Chief Book Designer's agreement. Fallback specified: Alegreya Medium 28/42 pt, panel 3.5 in.
2. **Reading-text black:** print in 100% K or a black-dominant Ink build instead of four-colour #2F2A25? Brand-colour question for the Chief Book Designer.
3. ~~Speech bubbles~~ **Closed at G4 v1:** no bubbles; speech in the panel (section 11).
4. **Paper panel tint** may band on white paper; only a proof copy (cost request 2, Mr P) settles it.
5. **Cover template and ICC profile** must come through condition-4 intake; I have downloaded nothing.
6. **Folios:** page numbers are numbers on the page, though not in the art. Proposed only in the panel corner at 10 pt for grown-ups using the contents page; Subject Expert to confirm they do not confuse the decodable rule.
7. **Ebook tool route** is not vetted (section 9).
8. Total ink limit, square ebook cover and page sizes, spine width from the calculator: all [TO VERIFY].

## Sources (kdp.amazon.com help pages, read 2026-12-13; stored copies dated 2026-10-26 to 2026-10-28)
- Set Trim Size, Bleed, and Margins: https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6
- Paperback Submission Guidelines: https://kdp.amazon.com/en_US/help/topic/G201857950
- Create a Paperback Cover: https://kdp.amazon.com/en_US/help/topic/G201953020
- KDP Cover Calculator (not run; interactive): https://kdp.amazon.com/cover-calculator
- Barcodes: https://kdp.amazon.com/en_US/help/topic/G5HDYGP4BXLX4RUW
- Creating Fixed-Layout Books with Text Pop-Ups: https://kdp.amazon.com/en_US/help/topic/GFFHCXVPHRZW8SJ5
- Cover Image Guidelines for Kindle eBooks: https://kdp.amazon.com/en_US/help/topic/G6GTK3T3NUHKLEFX
- Fonts: https://github.com/silnrsi/font-andika, https://en.wikipedia.org/wiki/Andika_(typeface), https://fontsource.org/fonts/alegreya/about, https://fontsource.org/fonts/alegreya-sc/about
