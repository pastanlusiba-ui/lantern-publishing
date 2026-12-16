# Preflight: paperback interior, 16 Dec 2026

(done by Claude Duet acting as lantern-play-book-designer)

File: `build/out/Big-Lantern-Activity-Book_Paperback-Interior_KDP.pdf` (3.7 MB). Every result below is from `build/postcheck.py` and poppler tools run on the finished PDF today; the full log is `build/data/postcheck-report.txt`. KDP numbers are from the G1 brief (K1-K12, live KDP Help pages read 16 Dec 2026).

| Check | Result | KDP requirement | Pass |
|---|---|---|---|
| Page count | 120 | 24-590 for 8.5 x 11 black ink, white paper | yes |
| Page size | every page 612 x 792 pt = 8.5 x 11 in | trim 8.5 x 11 in, no bleed (no art reaches the edge) | yes |
| Single pages, no crop marks | yes (reportlab single pages) | required | yes |
| Fonts | 5 fonts, all embedded and subset (Alegreya Regular, Alegreya Sans Regular/Medium/Bold, Alegreya SC Medium); no Helvetica or other unembedded font | all fonts embedded | yes |
| Smallest type | 7.5 pt (answer-key note); puzzle text 9.5 pt and up; instructions 20-22 pt | 7 pt minimum | yes |
| Raster images | 0: all art and puzzles are vector | 300 dpi minimum for images | yes (none to check) |
| Pure black | only colour operators used: `0 g`, `1 g`, `0 G` (black and white). No RGB, CMYK, grey, pattern or shading anywhere | black ink interior; no grey fills that print muddy | yes |
| Line weight | thinnest line set anywhere: 0.75 pt | KDP minimum 0.75 pt (stricter than the brief's 0.5 pt) | yes |
| Margins | designed: inside 0.625 in, outside, top and bottom 0.5 in. Closest ink measured on any page: inside 0.611, outside 0.486, top 0.500, bottom 0.514 in (the 0.014 in is half the width of the 2 pt header rule and flame outlines) | 24-150 pages: inside 0.375 in; outside, top, bottom 0.25 in (no bleed) | yes |
| Page numbers | on every page from 2 to 120, outside corner | not a KDP rule; house style | yes |
| Blank pages | 4 (backs of the calm pages), each with a one-line note | KDP rejects "excessive" blank pages | yes |
| Text | all 169 lines and labels of manuscript v2 found in the PDF text | | yes |
| Mazes after layout | 22 of 22: walls read from pixels, one path each | | yes |
| Spot the difference after layout | 10 of 10: every change at an answer-key place, nothing else differs | | yes |
| Dot-to-dot after layout | 16 of 16: dots at least 6.0 mm apart | | yes |
| Word searches after layout | 12 of 12: printed letters match the checked grid | | yes |

## Notes and limits
1. The first margin check found the Seaside shadow page (p30) with crab silhouettes 0.417 in from the outside edge: the crab's claws reach past their drawing box. Shadow choices were made 12% smaller and the whole book rebuilt; every page now keeps ink inside the designed area to within the half-width of a line.
2. The page size reads as "letter" in pdfinfo because 8.5 x 11 in is US Letter; that is the KDP trim.
3. Not checked here: KDP's own previewer (needs an upload, which is after the weekly limit resets on Sun 20 Dec 2026 03:00 Kampala time and needs Mr P), and a printed proof (Mr P decision; budget-v1.md).
4. The brand lockup is a colour SVG, so it is not used inside. The title page sets "ACACIA LANTERN PLAY" in Alegreya SC. A one-colour black lockup is a Chief Book Designer item.

## Re-run after the G5 fixes, 16 Dec 2026
(done by Claude Duet acting as lantern-play-book-designer)

Whole chain re-run (`check_draft.py`, `generate.py`, `test_all.py`, `layout.py`, `postcheck.py`) after the three G5 conditions were fixed in the scripts. Every row above still passes with the same values (120 pages, 8.5 x 11 in, no bleed, 5 fonts embedded, 0 raster images, black and white only, thinnest line 0.75 pt, margins inside 0.611 / outside 0.486 / top 0.500 / bottom 0.514 in, 169 of 169 text lines, 22 mazes, 10 spot-the-difference, 12 word searches). Changed or new rows:

| Check | Result | Pass |
|---|---|---|
| Dot-to-dot numbers | set at 11.5 pt (was 9.5 pt); smallest type on any dot page 11.0 pt (the "Level" label) | yes |
| Dot-to-dot closing line | none drawn on the puzzle or in the answer key; the last number shares dot 1, so joining 1 to n closes the picture. Print check: the stretch from the last distinct dot back to dot 1 is blank on 16 of 16 pages (the same check finds the old line on 16 of 16 pages of the previous PDF) | yes |
| Dot-to-dot spacing and numbers | 16 of 16: distinct dots at least 6.0 mm apart; every number 1 to n in the text layer; no number on a dot, on a joining line, overlapping another number or nearer another dot than its own | yes |
| Answer-key labels | 96 of 96 labels (22 maze) have no ink in the 3 pt band under them (the same check finds 16 of 22 maze labels touched in the previous PDF) | yes |

Smallest type in the book is still 7.5 pt (answer-key note). Renders checked by eye: `design/g5-fix-renders/`.
