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
