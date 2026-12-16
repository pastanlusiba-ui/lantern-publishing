```
gate: G5 Final art and layout
title: The Big Lantern Activity Book
company: Acacia Lantern Play
submitted by: lantern-play-illustrator and lantern-play-book-designer (done by Claude Duet acting as each role)
date: 2026-12-16
what is submitted:
  - build/out/Big-Lantern-Activity-Book_Paperback-Interior_KDP.pdf (120 pages, 8.5 x 11 in, no bleed, black ink, 3.7 MB)
  - build/out/contact-sheet.png
  - design/preflight-2026-12-16.md, design/flatplan.md
  - reviews/puzzle-check-2026-12-16.md (Part C: puzzles tested after layout)
  - reviews/script-review-2026-12-16.md (CITO and CSO approved with conditions)
not submitted: the cover. The spine and wrap sizes are in art/prompts/chatgpt-image-prompts.md; the coordinator makes the cover art and the wrap. Paperback only, no Kindle edition.
checked against: G4-submission-v1.md; manuscript/manuscript-v2.md; G1 brief KDP table K1-K12; hq/policies/child-safety.md
```

## What the checks show (all by script on the finished PDF; details in the preflight)
- 120 pages, every page 8.5 x 11 in; 5 fonts, all embedded; no raster images; only black and white used; thinnest line 0.75 pt (KDP minimum); smallest type 7.5 pt.
- Ink stays at least 0.61 in from the inside edge and 0.49 in from the outside, top and bottom (KDP minimum 0.375 / 0.25).
- 22 mazes read back from the pixels: one path each. 10 spot-the-difference pages: every change where the answer key circles it and nowhere else. 16 dot-to-dots: dots 6 mm apart. 12 word grids: printed letters match the checked grids. All 169 manuscript lines found in the PDF.
- The answer key is drawn from the same data as the puzzles.

## What went wrong and was fixed during the build
1. Calm pages first landed on left-hand pages, so their blank backs were on the wrong leaf. Fixed: each calm page is a right-hand page with its blank back (pages 13/14, 45/46, 95/96, 107/108).
2. City spot-the-difference: a tree was added where a building was removed (looks like one change). Caught by the after-layout test; checker rule added; puzzles remade.
3. A shadow page had ink 0.42 in from the edge; choices made smaller.
4. reportlab added an unembedded Helvetica; fixed by setting the starting font.

## Reviews

### lantern-play-subject-expert (done by Claude Duet acting as lantern-play-subject-expert)
- Child safety at G5: no people, no frightening images, no links or QR codes, no personal data; certificate asks for an optional first name only.
- Instructions match manuscript v2 (script check). Answers checked.
- Notes: dot-to-dot numbers are 9.5 pt; a bit small for a 4 year old. Not a safety point.
- **APPROVED.**

### lantern-play-book-designer (done by Claude Duet acting as lantern-play-book-designer)
- Margins, fonts, page numbers, blank backs and answer key as designed. Preflight passed.
- Known rough edges for a v2: (a) dot-to-dot numbers 9.5 pt and the pre-drawn closing line from the last dot to dot 1 looks like a stray line on some pages; (b) in the answer key the maze solution line pokes up into its "Page N Maze" label; (c) some dot-to-dot figures use only half the page; (d) the flames read as drops at small size.
- **APPROVED (as producer's check).**

### lantern-play-head-of-operations (done by Claude Duet acting as lantern-play-head-of-operations)
- Script review approved with conditions before this gate; final build made from the frozen scripts.
- Output files only under build/out/. Nothing uploaded (KDP weekly limit until Sun 20 Dec 2026 03:00 Kampala time, and Mr P approves any upload).
- **APPROVED FOR HQ.**

### hq-chief-illustrator (done by Claude Duet acting as hq-chief-illustrator)
- Pure black line art, no grey: right for black ink on white paper.
- Recognisability: most icons read clearly; a few full-body animals are crude in outline. Acceptable for a first edition at ages 4-8; human art review on Mr P's list.
- **Verdict: APPROVED WITH CONDITIONS:** (1) human art review (Mr P list); (2) the cover's Glim must match the tell-tale list.

### hq-chief-book-designer (done by Claude Duet acting as hq-chief-book-designer)
- House type: Alegreya body, Alegreya SC for the company name, Alegreya Sans for instructions and puzzle letters. Correct.
- Brand: the Play lockup exists only in colour, so the interior sets the name in Alegreya SC. A one-colour black lockup should be made with tools/make_logo.py (HQ item, queued).
- Print file meets KDP specs on every check we can run here; KDP's previewer and a printed proof are still to come (Mr P).
- **Verdict: APPROVED WITH CONDITIONS:** (1) dot-to-dot numbers to 11-12 pt and remove the pre-drawn closing line, re-verifying spacing, before the KDP upload; (2) move answer-key labels clear of the maze lines; (3) black lockup for interiors (HQ); (4) KDP previewer check and proof decision at G7.

---

## G5 fixes addendum, 16 Dec 2026
(done by Claude Duet acting as lantern-play-book-designer)

The HQ Chief Book Designer's conditions 1 and 2 are fixed in the build scripts, not by hand in the PDF. The whole chain was re-run (`check_draft.py`, `generate.py`, `test_all.py`, `layout.py`, `postcheck.py`).

**What changed**
1. **Dot-to-dot numbers 11.5 pt** (was 9.5 pt). `puzzles.py` sizes every number box for 11.5 pt (`DOT_FS`) and places it with a fuller search: off every dot and joining line, not overlapping another number, and nearer its own dot than any other dot (dense places are placed first). `layout.py` prints them at 11.5 pt.
2. **No closing line.** The pre-drawn line from the last dot back to dot 1 is gone from the puzzle pages (`layout.py`), and the answer key no longer closes the path. So that "Join the dots from 1 to n" still closes the picture and the instruction stays word for word, the last number now shares dot 1 (n numbers on n - 1 dots; e.g. "1" and "60" at the same dot on p99), kept above, below or at least 8 pt apart from "1" so the two cannot read as one number.
3. **Answer-key labels clear.** Maze answers now keep their entry and exit stubs inside the drawing box (`layout.py`, `r_maze`); every answer drawing starts 6 pt below its label's descender (was about 4 pt; the word-search frame now sits inside its box too).

**New checks** (each also proved to catch the fault): `verify_dots` (in `puzzles.py`) now fails on 9 pt numbers, a missing shared last dot, a number on a line or dot, and numbers nearer the wrong dot; `test_all.py` has 4 new broken-puzzle tests (15 in all, all caught). `postcheck.py` now checks, in print, that the stretch back to dot 1 is blank on every dot page, the type size on dot pages is at least 11 pt, every number 1 to n is in the text layer, and that no answer-key label has ink in the 3 pt band under it. Run against the previous PDF, the same checks find the closing line on 16 of 16 dot pages and ink under 16 of 22 maze labels.

**Checker results** (all pass): `generate.py` 100 of 100 pages generated and verified; only the 16 dot-to-dot puzzles changed (the other 84 are byte-for-byte the same data); `test_all.py` 90 saved puzzles re-verified, 15 of 15 broken puzzles caught; `postcheck.py` ALL AFTER-LAYOUT CHECKS PASSED: 120 pages, all 612 x 792 pt (8.5 x 11 in, no bleed, the approved activity spec), 5 fonts embedded, 0 raster images, black and white only, thinnest line 0.75 pt, margins inside 0.611 / outside 0.486 / top 0.500 / bottom 0.514 in, 22 mazes one path each, 10 spot-the-difference, 16 dot pages (distinct dots at least 6.0 mm apart, numbers 11.5 pt, closing stretch blank), 96 of 96 answer labels clear, 12 word grids, 169 of 169 text lines. `check_draft.py` output unchanged.

**Files changed:** `build/puzzles.py`, `build/layout.py`, `build/test_all.py`, `build/postcheck.py`; rebuilt `build/out/Big-Lantern-Activity-Book_Paperback-Interior_KDP.pdf` and `build/out/contact-sheet.png`, `build/data/*`. Hashes updated in `reviews/script-review-2026-12-16.md` (CITO condition 1). Preflight re-run noted in `design/preflight-2026-12-16.md`. Renders for review: `design/g5-fix-renders/` (pages 6, 27, 78, 99, 109, 113, 118; 300 dpi zooms of the p99 dense area and the p113 maze label; "before" renders of p99 and the p113 label from the previous PDF).

**Still open (not part of these fixes):** condition 3 (black one-colour lockup, HQ) and condition 4 (KDP previewer and proof at G7, Mr P); CITO/CSO re-read of the changed script lines; the cover.

### lantern-play-head-of-operations review of the fixes (done by Claude Duet acting as lantern-play-head-of-operations)
I did not make these changes. I re-ran `test_all.py` and `postcheck.py` myself (both pass, same figures as above) and looked at the renders in `design/g5-fix-renders/`:
- p99 (60 numbers): numbers clearly larger than in `before-p99.png`; no line from 59 back to 1; "1" sits above dot 1 and "60" below right of it. In the 300 dpi zoom of the crowded middle every number sits by its own dot. p78 and p6 likewise: no pre-drawn line ("10" above "1" on p6).
- p109, p113, p118 (answer key): every maze solution starts below its "Page N Maze" label with clear white space; compare `before-zoom-p113-maze-label.png`, where the line ran up into "47". The dot-to-dot answers close at dot 1 with no extra segment. Word-search frames clear their labels.
- Page count 120 and 8.5 x 11 in, no bleed, unchanged. Nothing uploaded.
- Notes, not blocking: on Level 3 pages a few neighbouring numbers sit close together (p78 "37" and "32", "16" and "15"), each still nearest its own dot; the p6 watering-can handle line floats until the dots are joined (unchanged figure detail). Both go to the human art review already on Mr P's list.
- **Verdict: APPROVED FOR HQ.**

### hq-chief-book-designer review of the fixes (done by Claude Duet acting as hq-chief-book-designer)
Checked against my conditions of 16 Dec. I rendered all ten answer pages (109-118) from the new PDF myself (`pdftoppm`, side by side), read the font sizes in the page streams of dot pages 6, 78 and 99 (numbers set at 11.5 pt), looked at those three pages, and read the `postcheck.py` changes.
- Condition 1 (numbers 11-12 pt, closing line removed, spacing re-verified): **met.** Numbers are 11.5 pt in the page streams; no closing segment on the puzzle or in the key; distinct dots still at least 6.0 mm apart on all 16 pages. Sharing dot 1 is a common dot-to-dot convention and keeps the manuscript's "from 1 to n" true.
- Condition 2 (answer-key labels clear of the maze lines): **met.** All 22 maze answers end below their labels; the 3 pt band check passes for all 96 labels.
- Type stays in range for ages 4-8 (instructions 20-22 pt, numbers 11.5 pt, smallest 7.5 pt in the answer-key note); margins and spec unchanged; fonts embedded; preflight re-run saved.
- Conditions 3 (black lockup, HQ item) and 4 (KDP previewer and proof decision, G7, Mr P) remain open and do not block the cover work.
- **Verdict: APPROVED** for conditions 1 and 2 (G5 interior now APPROVED WITH CONDITIONS 3-4 only).
