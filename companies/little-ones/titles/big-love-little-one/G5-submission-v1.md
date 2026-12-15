```
gate: G5 Final art and layout
title: Big Love, Little One (working title; D-009 pending)
company: Acacia Lantern Little Ones
submitted by: lantern-little-ones-illustrator and lantern-little-ones-book-designer (done by Claude Duet acting as each role)
date: 2026-12-15
what is submitted (Drive book folder, subfolder "Final package", except the interior PDF, see open issue 4):
  - Big-Love-Little-One_Paperback-Interior_KDP.pdf (24 pages, 8.625 x 8.75 in with bleed)
  - Big-Love-Little-One_Paperback-Cover_KDP.pdf (full wrap, 17.306 x 8.75 in)
  - Big-Love-Little-One_Kindle-Cover_2560.jpg
  - Big-Love-Little-One_Kindle-FXL.epub
  - Big-Love-Little-One_EPUB3-FXL.epub
  - Big-Love-Little-One_Phone-PDF.pdf
  - Big-Love-Little-One_Print-at-Home_A4.pdf (200 dpi, 6.3 MB)
  - Big-Love-Little-One_Contact-Sheet.png
records in the repo: build/ (the scripts that make every file), design/preflight-2026-12-15.md, ai-log.md art log, art/G4-contact-sheet.png
checked against: design/design-spec.md v2; G4-submission-v2.md; manuscript/manuscript-v3.md; hq/policies/child-safety.md; KDP Help pages (below)
```

## KDP numbers, checked today on KDP's own Help pages

| Number | Value used | Source and date |
|---|---|---|
| Trim | 8.5 x 8.5 in | KDP Help "Print options" (G201834560), stored copy about Oct 2026, read 15 Dec 2026 |
| Ink and paper | Premium colour, white | same page: 8.5 x 8.5 premium colour from 24 pages; standard colour needs 72 or more |
| Bleed | 0.125 in on top, bottom and outside edge | same page |
| Interior page size with bleed | 8.625 x 8.75 in | 8.5 + 0.125 by 8.5 + 0.25 |
| Spine | 24 x 0.002347 in = 0.0563 in | same page (colour paper factor). Cross-checked on inkfluenceai.com, which lists 0.002347 for premium colour, checked there against KDP's calculator on 5 Nov 2026 |
| Wrap cover size | 0.125 + 8.5 + 0.0563 + 8.5 + 0.125 = 17.306 in wide, 8.75 in high | formula on the same page |
| Spine text | None: a 0.056 in spine is too thin for text | KDP's minimum page count for spine text was not re-checked today |
| Kindle cover | 2560 x 2560 JPG, RGB, 0.87 MB | KDP Help "Cover image guidelines" (G200645690), stored copy 27 Oct 2026: ideal 2560 x 1600 (1.6:1), minimum 1000 x 625, under 50 MB. A square cover is above the minimum but not the ideal ratio. It matches the square book |
| Barcode area | 2.0 x 1.2 in clear Chalk box, lower right of the back, 0.25 in from trim and fold | KDP prints its own barcode. KDP's cover Help page (G201953020) returned "Server Busy" today, so the exact barcode size is **not verified**. KDP's previewer at G7 will show whether the box is in the right place |

## Page-by-page check

Text in the table is checked against manuscript v3 by script: every line in the build is found word for word in manuscript-v3.md, and the story counts 250 words. "Safe zone" means the renderer logged no line outside the live area (0.375 in from trim, 0.5 in from the fold). Every page image is 2588 x 2625 px at 300 ppi.

| Page | Art | Words | Text in safe zone | Typos | Notes |
|---|---|---|---|---|---|
| 1 | P01 (crop of S04) | title page | yes | none | stacked lockup |
| 2 | MAP | copyright, 9 pt | yes | none | elephant in central Africa (human review) |
| 3 | P03 | 9 | yes | none | |
| 4 | S04 left | 0 | n/a | n/a | penguin pair clear of the fold |
| 5 | S04 right | 21 | yes | none | waddle pictogram |
| 6 | S06 left | 26 | yes | none | hop pictogram |
| 7 | S06 right | 0 | n/a | n/a | |
| 8 | S08 left | 0 | n/a | n/a | |
| 9 | S08 right | 28 | yes | none | trunk pictogram |
| 10 | S10 left | 25 | yes | none | float-on-back pictogram |
| 11 | S10 right | 0 | n/a | n/a | |
| 12 | S12 left | 0 | n/a | n/a | orangutan face colour (human review) |
| 13 | S12 right | 26 | yes | none | hug pictogram, grown-up seated |
| 14 | S14 left | 22 | yes | none | flap pictogram |
| 15 | S14 right | 0 | n/a | n/a | |
| 16 | S16 left | 0 | n/a | n/a | snowflakes may read as stars (human review) |
| 17 | S16 right | 24 | yes | none | yawn pictogram |
| 18 | S18 left | 23 | yes | none | story in column 1, clear of faces |
| 19 | S18 right | 0 | n/a | n/a | |
| 20 | S20 left | 7 | yes | none | compact block at top |
| 21 | S20 right | 11 | yes | none | toddler's hand about 0.25 in from the fold (proof check) |
| 22 | S22 left | 23 | yes | none | toddler lying down, no action in bed |
| 23 | S22 right | 0 | n/a | n/a | |
| 24 | P24 | 5 | yes | none | Midnight, no moon, no stars |

Page count: 24, page 1 on the right. Story total: 250 words.

## Other checks

- **Fonts:** all text is Alegreya (SIL Open Font License), drawn into the page images. pdffonts lists no fonts, so nothing needs embedding. The text is pixels, not vectors.
- **Resolution:** the PDFs are 300 ppi. The art itself came from ChatGPT at about 1536 px across a spread, about 89 ppi at print size, and was scaled up. **It will print softer than native 300 ppi art.** Only a printed proof shows how much (D-011).
- **Colour:** RGB, not CMYK. The repo has no printer ICC profile; KDP accepts RGB and converts it.
- **E-books:** both EPUBs open as valid zip files with mimetype first, 54 entries, and no XML errors. They were **not** run through epubcheck, which is not installed here. The Kindle previewer at G7 is the real test. Each page has alt text.
- **Preflight:** Poppler only (pdfinfo, pdffonts, pdfimages); Ghostscript is not installed. Report in design/preflight-2026-12-15.md.
- **Child safety (hq/policies/child-safety.md):** every action the book asks a toddler to do (waddle, hop, reach like a trunk, float on your back, hug, flap, yawn, curl up) is shown on a rug on the floor in the pictograms. No action is shown in bed. On 22-23 the toddler lies still in their own bed (a child over 12 months, as noted in the art log); the reading note keeps the actions for before bed. No small parts, no water, no heights.
- **Animal facts in the pictures:** checked per image in ai-log.md against research/fact-check-v1.md. Open notes: kangaroo muzzle stripe missing; orangutan mother's face lighter than real; elephant placed in central Africa on the map.
- **Contact sheet:** Big-Love-Little-One_Contact-Sheet.png, all 24 pages as spreads.

## Open issues

1. Human art review of the four flagged items.
2. Printed proof (D-011) before Publish, because of the upscaled art and RGB colour.
3. Barcode box size not verified on KDP's cover page; KDP's previewer will show it.
4. The 20.6 MB interior PDF is over the 7 MB limit of the Drive connector and the 3.8 MB limit of Claude in Chrome. It is attached to the task thread for Mr P to download, put in "Final package" and upload to KDP himself.

---

## Review: Subject Expert (G5)

```
reviewer: lantern-little-ones-subject-expert (done by Claude Duet acting as lantern-little-ones-subject-expert)
verdict: APPROVED WITH CONDITIONS
changes required: none
reason: The text matches manuscript v3 word for word. Every pictured toddler action is safe on a floor or rug, and nothing is done in bed. The bedtime spread shows a child over 12 months alone in a clear bed. The animal facts in the pictures hold, apart from the three notes already listed, none of which teaches a child something false at this age.
conditions:
  1. The human art review settles the orangutan face colour and the map placement before Publish.
```

## Final company review: Head of Operations (G5)

```
reviewer: lantern-little-ones-head-of-operations (done by Claude Duet acting as lantern-little-ones-head-of-operations)
verdict: APPROVED FOR HQ
changes required: none
reason: Both producers named the known gaps plainly (upscaled art, RGB, rasterised text, barcode size, no epubcheck). None of them blocks a KDP draft, and each has an owner: the proof and the human review are on Mr P's list. The page-by-page table matches the contact sheet. The KDP numbers come from KDP's own pages with dates.
```

## HQ review: Group Chief Illustrator (G5)

```
reviewer: hq-chief-illustrator (done by Claude Duet acting as hq-chief-illustrator)
verdict: APPROVED WITH CONDITIONS
changes required: none
reason: Final art matches the G4 sheets: the same father, toddler and animals throughout, coily hair with no ties, dot eyes, flat Midnight night. ai-log.md is complete for all 18 images.
conditions:
  1. The printed proof is checked for softness before Publish. If the art prints visibly soft, the spreads are regenerated at a larger size or upscaled with a better tool before the paperback goes live.
```

## HQ review: Group Chief Book Designer (G5)

```
reviewer: hq-chief-book-designer (done by Claude Duet acting as hq-chief-book-designer)
verdict: APPROVED WITH CONDITIONS
changes required: none
reason: Trim, bleed, spine and wrap sizes match KDP's own pages and the formula. Text is in the safe zone and clear of the gutter on every page. Type sizes suit ages 0-3 (30 pt story, 9 pt copyright). Brand lockups are the approved files. Poppler preflight is saved.
conditions:
  1. Fix whatever KDP's previewer flags at G7 before Save as Draft is final.
  2. Next title: add Ghostscript and epubcheck to the build so preflight is complete.
```
