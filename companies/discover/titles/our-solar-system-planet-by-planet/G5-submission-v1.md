gate: G5 Final art and layout
title: Our Solar System, Planet by Planet
company: Acacia Lantern Discover
submitted by: lantern-discover-book-designer (done by Claude Duet acting as lantern-discover-book-designer)
date: 2026-12-18
version: v1
approvers: lantern-discover-illustrator + lantern-discover-subject-expert, then lantern-discover-head-of-operations (APPROVED FOR HQ), then HQ Chief Book Designer

## What is submitted

A review build. Spread 18 (pages 38-39) is a hold page because its picture is not in Drive yet and one line waits on D-030, so this build is not for KDP until spread 18 is placed.

Built from the 22 kept pictures (20 spreads, SP1, SP2, cover P3) in the book's working folder, manuscript-v3.md and design/design-spec.md.

| File | Check |
|---|---|
| Paperback-Interior_KDP.pdf | 48 pages, 8.625 x 8.75 in each (8.5 x 8.5 trim with bleed), 300 ppi, 30.7 MB |
| Paperback-Cover_KDP.pdf | one page, 17.3627 x 8.75 in (spine 0.1127 in for 48 pages at 0.002347 in a page; no spine text, under KDP's 79-page minimum for spine text) |
| Kindle-Cover_2560.jpg | 2560 x 2560 RGB |
| Kindle-FXL.epub, EPUB3-FXL.epub | 49 pages (cover + 48), 1400 px; epubcheck 5: 0 errors, 0 warnings for both; contents list: Cover, Title page, Contents, every spread title, Glossary, Index, How we checked this book, About us |
| Phone-PDF.pdf, Print-at-Home_A4.pdf | 49 pages each |
| contact-sheet.jpg | every page in order |

Where the files are: Drive 09 "Final package" holds the cover, Kindle cover, both EPUBs, the contact sheet, and the interior (6 parts of 8 pages), phone PDF (2 parts) and A4 PDF (2 parts), because the Drive connector refuses files over about 7 MB. The full single files are in the project folder lantern-final/our-solar-system-planet-by-planet. Build scripts: build/sb.py, build/ms.py (manuscript reader), build/check.py (layout checks), build/epubgen.py, build/alttext.py.

## G4 conditions

1. Upscaling, free method: Lanczos to 5175 x 2625 px plus a light unsharp mask (2 px, 60%). The art's own detail is about 89-105 ppi at print size; the flat halftone style holds up at 100% (checked on S1, S5, S9, S13). No paid tool. PASS, with the note that this is lower than 300 ppi native.
2. S13 size fix: the Moon disc enlarged 13%; Haumea rescaled so its long axis is 0.976 of Pluto's width (Planetary Society: Haumea about 2,322 km on its longest axis, Pluto about 2,380 km). G4 asked for 0.88; I used 0.976 because that is what the sources give (the 0.88 figure had no source). Measured line-up, Pluto = 1: Moon 1.50 (true 1.46), Eris 1.00 (0.98), Haumea 0.976 (0.976), Makemake 0.64 (0.60), Ceres 0.44 (0.40). The caption says "Distances not to scale", so sizes are to scale. PASS.
3. S15 size fix: Jupiter's disc shrunk to the soccer ball's size (200 px disc, old area filled with matched cream and grain). PASS.
4. Spread 18 consent (D-030): no answer, so the Elder's named line and the Emu line are left out of every file. The spread is a marked hold page. OPEN.
5. Mr P's human review of all art and built pages: still needed before G7. OPEN.
6. Picture-only facts added to G1 section 4 with sources (Haumea shape and dwarf-planet sizes, Webb mirror, SKA antennas, Saturn's tilt): done today, see research/g1-brief-v1.md.

## Layout notes (where I went away from the spec, and why)

- Type: Alegreya (OFL) body, Alegreya SC for titles and labels. Straight quotes in the manuscript set as curly ones.
- Contrast: every text block measured against what is under it; the lowest is 10.5:1 (S17 place labels). All far above 4.5:1.
- Built-in checks (check.py) on every spread: no text outside the live area (0.625 in from trim), nothing in the gutter band (8.0-9.25 in across the spread), no two text blocks overlap, and no text block covers more than 4% picture (labels 25%). The only flags left are two labels that sit in a Paper pill on purpose (Great Red Spot, Rings).
- The Sun's lower edge was cut flat in the S1 and S2 art; I mirrored its upper part so the disc reads as round. The seam is soft at full size.
- Fact boxes are anchored to the bottom of the live area so none runs past it.
- Size icons (Earth beside each planet, to scale using NASA widths) sit in the calm corner of each planet spread; captions right-align on right pages so none crosses the gutter.
- S20 quiz: the eight questions are set in reading order (left page Sun, Venus, Saturn, Uranus; right page Mars, Jupiter, Moon, comet) so each question sits by its picture; the upside-down answers follow the same order.
- Back-cover blurb from marketing-outline.md, with "neighbours" changed to US "neighbors" (the book uses US spelling).
- Page 47: the manuscript's note "(No web addresses printed: child-safety rule, no links.)" is an editor's note, so it is not printed.
- Index (page 46): built by the script from the printed words of pages 4-43, for the glossary terms and the names of planets, dwarf planets and spacecraft; page runs are joined (4-6).
- Alt text (EPUB): every page gives its printed words first, then the picture, written from the final art.
- Reading check: a script compared every sentence of manuscript v3's spreads (main text, boxes, notes; 259 sentences) with the printed words of its two pages. All are present except the two spread 18 lines held for D-030, and four table and map headings that are set as column heads or single labels.

## Open items

1. Mr P: D-030 (spread 18 consent). Then the real solar-S18 picture goes into Drive (the Drive file named solar-S18 is a copy of S1) and spread 18 is laid out.
2. Mr P: human review of all art and the built pages.
3. G7: check the spine against KDP's live calculator for premium colour, 48 pages; rebuild the wrap if it differs. Run KDP's previewer.
4. Kindle Previewer and Ghostscript were not run (not installed here).

---

## Review: lantern-discover-illustrator (done by Claude Duet acting as lantern-discover-illustrator), 2026-12-18

```
reviewer: lantern-discover-illustrator
verdict: APPROVED WITH CONDITIONS
changes required: none
reason: I compared the contact sheet and every spread preview with the kept pictures. No planet, face or labelled feature is lost at the trim. The S13 and S15 fixes keep the halftone style and show no patch edges at full size. The Sun repair on S1 and S2 reads as a round disc. People on S15, S16, S17 and S19 follow Mr P's 17 Dec rules (women and girls in skirts, no piercings, no horns).
```
Notes: Conditions: spread 18's picture and Mr P's human review of the art before G7.

## Review: lantern-discover-subject-expert (done by Claude Duet acting as lantern-discover-subject-expert), 2026-12-18

```
reviewer: lantern-discover-subject-expert
verdict: APPROVED WITH CONDITIONS
changes required: none
reason: I re-ran the sentence match myself (259 sentences, all present except the two held spread 18 lines). I measured the S13 line-up against the Planetary Society and NASA widths and the size icons against NASA's Planetary Fact Sheet ratios. The S20 answers match the questions in their new order. The index entries point to pages where the word is printed. The four picture-only facts now have sources in G1.
```
Notes: Condition: spread 18 text follows D-030 (named line only with consent; otherwise ChatGPT task 3's fallback line, checked against G1).

## Review: lantern-discover-head-of-operations (done by Claude Duet acting as lantern-discover-head-of-operations), 2026-12-18

```
reviewer: lantern-discover-head-of-operations
verdict: APPROVED FOR HQ
changes required: none
reason: Both co-approvers approve with conditions. Outputs checked against the gate list: 48-page interior at 8.625 x 8.75 in, wrap 17.3627 x 8.75 in, Kindle cover 2560 px, both EPUBs 0 errors, phone and A4 PDFs, contact sheet. Drive holds every file (large ones in parts, as reported). The build is clearly marked as a review build with spread 18 on hold. Spend: $0.
```

## Review: HQ Chief Book Designer (done by Claude Duet acting as HQ Chief Book Designer), 2026-12-18

```
reviewer: HQ Chief Book Designer
verdict: APPROVED WITH CONDITIONS
changes required: none at G5 apart from spread 18
reason: The layout checks are scripted and repeatable, contrast is high throughout, and the departures from the spec are each recorded with a reason. Using the sourced Haumea ratio over the unsourced 0.88 is right.
```
Notes: Conditions carried to G7: (1) lay out spread 18 once D-030 is settled and the real picture is in Drive, then rebuild all files; (2) spine check on KDP's live calculator; (3) KDP previewer on interior and cover; (4) Mr P's human review of art and pages.

G5: APPROVED at HQ with conditions (spread 18 on hold), 2026-12-18.
