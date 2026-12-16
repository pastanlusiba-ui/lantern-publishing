# Design spec: Our Solar System, Planet by Planet

(done by Claude Duet acting as lantern-discover-book-designer, 2026-12-16)

Formats: paperback, 8.5 x 8.5 in, premium colour on white paper, 48 pages; Kindle fixed layout. Role file names this file design/spec.md; the coordinator's brief names it design/design-spec.md, which matches the other titles, so it is saved here.

KDP sources read 2026-12-16:
- K-TS "Set Trim Size, Bleed, and Margins": https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6
- K-CV "Create a Paperback Cover": https://kdp.amazon.com/help?topicId=G201953020

## 1. Interior canvas

| Item | Value | Source |
|---|---|---|
| Trim | 8.5 x 8.5 in (215.9 x 215.9 mm) | K-TS: 8.5 x 8.5 available with premium colour on white paper, 24-590 pages |
| Bleed | 0.125 in (3.2 mm) on top, bottom and outside edge | K-TS |
| Page size with bleed (single page in the PDF) | 8.625 in wide x 8.75 in high | K-TS formula: width + 0.125; height + 0.25 |
| Spread canvas for art (two pages, no bleed at the gutter) | 17.25 x 8.75 in = 5,175 x 2,625 px at 300 ppi (ratio 1.97:1, "about 2:1") | calculated |
| Single page art (pp 1-3, 44-48) | 8.625 x 8.75 in = 2,588 x 2,625 px at 300 ppi | calculated |
| KDP minimum margins, 24-150 pages | inside (gutter) 0.375 in; outside with bleed at least 0.375 in | K-TS |
| **House text-safe area** | 0.5 in from trim at top, bottom and outside; 0.625 in from the gutter | house, stricter than KDP |
| **Gutter clear zone for art** | no planet feature, face, label or text within 0.75 in either side of the spine fold | house: perfect binding hides the inner edge |
| Resolution | 300 ppi at final size | K-CV (300 DPI for cover images); same used for interior |
| PDF | single pages in order, bleed included, fonts embedded, no crop marks | role file |

The book opens on a right-hand page: p1 is a right page, so spreads are pp 4-5, 6-7 ... 42-43 (left page even, right page odd).

## 2. Cover

| Item | Value | Source |
|---|---|---|
| Spine width | 48 x 0.002347 in = 0.1127 in (2.86 mm), premium colour paper | K-CV formula |
| Full cover | 0.125 + 8.5 + 0.1127 + 8.5 + 0.125 = 17.3627 in wide x 8.75 in high (5,209 x 2,625 px at 300 ppi) | K-CV formula |
| Spine text | **none**: KDP prints spine text only on books of more than 79 pages (Cover Creator needs 80) | K-CV |
| Text safe on front and back | at least 0.125 in inside trim (KDP); house: 0.375 in | K-CV; house |
| Barcode | KDP places a barcode on the back cover if we do not supply one; keep the lower right of the back cover clear: 2.0 x 1.2 in box, 0.25 in from the trim [TO VERIFY size at G5: the K-CV page read today gives no size] | K-CV |
| Front cover art for ChatGPT | square, 8.75 x 8.75 in incl. bleed = 2,625 x 2,625 px; title area top 40%; company lockup bottom | prompts file |

## 3. Type (all SIL Open Font License 1.1, free for commercial use and embedding: hq/policies/brand.md)

| Use | Font | Size / leading | Colour |
|---|---|---|---|
| Planet name (spread title) | Alegreya SC 500, letter-spacing 0.08em | 48 / 52 pt | Ink #2F2A25 on light; Chart cream #EFE3C8 on Deep space |
| Main text | Alegreya Regular | 17 / 24 pt, ragged right, max 45 characters per line | as above |
| Bold glossary word | Alegreya Bold | same | same |
| Fact box heading "FACT BOX", "HOW DO WE KNOW?", "KEEP YOUR EYES SAFE" | Alegreya SC 500, 0.08em | 12 / 14 pt | Ink |
| Fact box rows | Alegreya Medium (label) + Regular (value) | 13 / 17 pt | Ink on Chart cream |
| Diagram labels, "Not to scale" tags | Alegreya SC 500, 0.08em | 10 / 12 pt | Diagram ink or Chart cream |
| Glossary, index, p47-48 | Alegreya Regular | 13 / 18 pt | Ink on Paper |
| Cover title | Alegreya SC 500 | "Our Solar System" about 64 pt; "Planet by Planet" about 52 pt (kept large: title check, research/title-check-2026-12-16.md) | Chart cream on Deep space |

Font files: from the official Alegreya family (Google Fonts distribution). Record the version used in design/production-notes.md at G5.

Contrast (WCAG ratio, calculated 2026-12-16): Ink on Paper 13.2; Ink on Chart cream 11.2; Chart cream on Deep space 14.0; Ink on Ochre 6.3. Cream on Rust is 3.7: **never set body text on Rust**; labels on Rust need a Chart cream panel.

## 4. Page furniture (same place, same size, every planet spread 3-14; spreads 2 and 8 use it too)

| Element | Position | Size | Style |
|---|---|---|---|
| Main text block | left page, text-safe area, upper or lower half as the storyboard marks (always over a calm Deep space or Chart cream area) | up to 3.4 in wide | live text |
| Fact box | right page, bottom outside corner, 0.5 in from trim | 3.1 x 2.4 in | Chart cream fill, 1.5 pt Diagram ink rule, 0.1 in corner radius, heading in Alegreya SC; label/value rows; moon rows read "At least 115" etc. exactly as manuscript |
| "How do we know?" panel | left page, bottom outside corner, 0.5 in from trim | 3.1 x 1.1 in | Paper #FBF6EC fill; spacecraft pictogram 0.8 in left; one sentence right |
| Size-vs-Earth icon | right page, top outside corner | 1.0 x 1.0 in box | Earth disc fixed at 0.3 in; planet disc to true relative scale (Jupiter 3.3 in would not fit: for Jupiter and Saturn show an arc of the planet edge behind a whole Earth, labelled "Earth" and "Jupiter") |
| "Not to scale" tag | next to any picture that is not to scale | 10 pt | Alegreya SC |
| Page numbers | bottom outside corner above the bleed, 0.4 in from trim; omitted on pp 1-3 | 10 pt | Alegreya |

The fact box and panel areas are left as calm, flat colour in every spread prompt.

## 5. Back matter

- pp 44-45 glossary: two columns on Paper, a small pictogram per entry optional.
- p46 index: built at G5 from final page numbers.
- p47 "How we checked this book" plus sources list (no URLs) and the dated moon-count line.
- p48 About Acacia Lantern Discover, stacked company lockup from hq/brand/companies/discover/ (placed unaltered on Paper), KDP AI disclosure wording per Mr P's decision.
- p2 copyright block: copyright line, "Facts checked against NASA, December 2026.", moon-count line, AI-generated text and images statement, "No part of this book implies endorsement by NASA or ESA" (NASA guidelines: no implied endorsement).

## 6. Kindle fixed layout

- One page per screen, same art, live text kept as text where the tool allows (searchable, accessible).
- Page image size and the tool (Kindle Kids' Book Creator or Kindle Create) [TO VERIFY at G5 from current KDP Help].
- File size target under 12 MB so the 70% royalty band stays worth more than 35% (G2 budget-v1: delivery fee $0.15/MB). Flat colour with halftone compresses well; export JPEG at quality that keeps the halftone dots clean, test at G5.

## 7. Preflight (G5)

Ghostscript and epubcheck (handover: install on the Mac before the first G5, no cost) on every file; KDP previewer; report saved in design/.
