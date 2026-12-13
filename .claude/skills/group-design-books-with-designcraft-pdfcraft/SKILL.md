---
name: group-design-books-with-designcraft-pdfcraft
description: Use when a Book Designer lays out a book interior or cover, or the Communications & Brand Lead makes brand graphics, with the ArtCraft apps (DesignCraft, PhotoCraft, VectorCraft, PdfCraft), and before any print or ebook file goes to G5 or G7.
---
owner: hq-chief-book-designer
level: group
version: 0.2
status: trial
last_tested: not yet

# Before you start
- Use these apps only as the Chief Security Officer's conditions allow: `hq/security/reviews/2026-12-12-artcraft-apps.md`. They override this skill. If that file is missing or does not clear an app, do not use the app; ask your Head of Operations.
- **Cleared means installed and pinned.** An app is usable only if its row in the install record table of `hq/security/reviews/2026-12-12-artcraft-apps.md` shows a pinned version and Notarized "yes" (blank or "no" = not cleared). Use only that pinned, reviewed version (conditions 1-2).
- **Automation (condition 7).** CLI/MCP only on local files in the title folder, localhost only, never exposed to a network (no port forwarding, tunnels or shared folders), one request at a time.
- **Outside files (condition 4).** Printer ICC profiles and platform cover templates are opened in an app only after the Chief IT Officer or Head of Operations has checked them and saved them in the repo with the source noted.
- The apps are early alpha (about two months old, fast version churn, no PDF/X export). They are one part of the toolkit, not the whole of it. Note the app and version used in `design/production-notes.md`.
- Never use ArtCraft Studio (sign-up, sends images and prompts to outside servers, paid credits). Never install, sign up, upload to KDP or IngramSpark, or spend: raise it through your Head of Operations to Mr P.
- Work in `companies/<slug>/titles/<title-slug>/design/`. Keep the text source (manuscript) outside DesignCraft too: no IDML, so its files may not move to another tool.

# Steps
1. **Spec first.** Before opening any app, write `design/spec.md`: format, trim, binding, paper, page count, colour (CMYK or black), bleed, margins, gutter, target platforms, ebook type. Take trim, spine width, minimum DPI, safe zone and page-count rules from the platform's current help pages and cover calculator, never from memory. Picture books: 32 pages (multiples of 8 for offset print; even counts for print on demand).
2. **DesignCraft document setup.** Trim size; bleed 0.125 in / 3 mm on all outside edges; margins and gutter from the spec (KDP's inside margin grows with page count). Build parent pages for each page type (text page, full-bleed art, title, copyright, chapter opener) with the folio and running heads on the parent. Set a baseline grid equal to body leading and lock text to it so lines back up across a spread.
3. **Styles, not local formatting.** Paragraph styles for body, display, chapter titles, captions; character styles for emphasis. Body is Alegreya; names, series and labels are Alegreya SC 500, 0.08em tracking, Ink #2F2A25 (`hq/policies/brand.md`). No manual overrides left in the final file.
4. **Composition.** Knuth-Plass (paragraph) composer on. Justified text only for ages 9+; ragged right with hyphenation off for under-9s. For justified text set hyphenation limits (no more than 2 hyphens in a row, no hyphen on the last word of a page or the line before a picture). Optical margin alignment on for display and justified body. Fix widows, orphans and rivers by editing tracking within +/-10 or asking the editor, never by squeezing leading.
5. **Picture-book spreads.** Design in spreads so art reads across the fold, but keep text, faces and key action out of the gutter: at least 0.5 in (13 mm) clear each side of the spine on perfect-bound books, more on thick books. Keep text inside the platform safe zone (KDP: 0.25 in inside trim). Page 1 is a right-hand page; check left/right parents. Export single pages for print on demand (KDP and IngramSpark reject spreads).
6. **Images (PhotoCraft).** Art at 300 ppi at final size (never upsample to fake it). The illustrator keeps the RGB layered master and supplies a flattened CMYK soft-proofed copy; you do the final CMYK conversion with the printer's ICC profile (the condition-4 intake copy only), soft-proof it, and fix out-of-gamut brights (oranges, greens, flame colours) by eye before placing. Never overwrite the illustrator's RGB master; place flattened TIFF or PSD. Known bug: filters can fail with an adjustment layer active; check results.
7. **Logo and marks (VectorCraft).** Place the supplied files from `hq/brand/` and `hq/brand/companies/<slug>/` as they are: company lockup on that company's covers, horizontal on covers and wide spines, stacked on title pages. Never redraw, retrace, recolour or let an AI agent draw the lantern. Respect clear space and minimum sizes. VectorCraft does not document CMYK, so check the mark's colours in the CMYK soft proof and preflight. Use VectorCraft for new series graphics and ornaments only, logged in `ai-log.md` if an agent drew them.
8. **Cover.** One wrap file: back + spine + front + bleed, built from the platform's template for the final page count and paper. Download nothing yourself: the template goes through condition-4 intake (checked and saved in the repo with its source) before you open it. Spine text only if the platform allows at that page count (KDP: over 79 pages), centred with 0.0625 in clearance each side. Leave the barcode area clear on the back. Front title and logo inside the safe zone.
9. **Export (DesignCraft).** PDF, CMYK where the spec says so, all fonts embedded, bleed included, crop marks only if the printer asks (KDP and IngramSpark do not want them). Not PDF/A for print.
10. **Assemble and check (PdfCraft).** Combine sections, check page order and count against the spec page by page, set metadata (title, author, Acacia Lantern company), extract the text and diff it against the approved manuscript to catch dropped or reflowed lines. Use it for proof review notes.
11. **Preflight with an established tool before G5 and again before G7.** There is no PDF/X export, so PdfCraft or DesignCraft saying "done" is not enough. Check every print PDF against the printer's spec (see below) and save the report as `design/preflight-<file>-<date>.md`. Any fail returns to step 2-9.
12. **Submit** with the `lantern-gate-submission` skill. List the preflight result and any app bug you worked around as open issues.

# How to preflight (established tools, read-only)
- Poppler `pdfinfo -box file.pdf`: page size = trim + bleed (e.g. 8.5 x 8.5 in trim gives 8.625 x 8.75 in interior pages with KDP bleed; covers use the calculator size), TrimBox and BleedBox present, page count right.
- `pdffonts file.pdf`: every font shows `emb yes` (and `sub yes` is fine); no Type 3 surprises.
- `pdfimages -list file.pdf`: every image `x-ppi`/`y-ppi` at least 300 (KDP minimum 300 DPI); `color` column shows `cmyk` (or `gray`) wherever CMYK is required, no `rgb`.
- Ghostscript `gs -o /dev/null -sDEVICE=inkcov file.pdf`: total ink per page under the printer limit (often 240-300%); black text should be 100% K, not rich black.
- Then the platform's own previewer (KDP Print Previewer, IngramSpark validation) runs on upload, which is a submission: only with Mr P's written approval.
- Poppler and Ghostscript must be listed in `hq/security/tool-reviews.md`; if they are not, request CSO review before relying on them.

# Typography by age band (starting points; adjust for the font's x-height)
| Age | Body size | Leading | Notes |
|---|---|---|---|
| 0-3 board | 24-36 pt | 130-150% | few words, high contrast, no text over busy art |
| 3-6 picture | 18-24 pt | 130-150% | ragged right, one idea per line break, read-aloud rhythm |
| 5-7 early reader | 16-20 pt | 140-160% | ragged right, no hyphenation, short lines, extra word space |
| 7-9 chapter | 13-16 pt | 140-150% | ragged right, generous margins, art breaks long text |
| 9-12 middle grade | 11.5-13 pt | 130-145% | justified allowed with Knuth-Plass and hyphenation limits |
- Dyslexia-friendly: left-aligned ragged right, no italics, underlines or all caps for running text, 55-70 characters per line, slightly open tracking and word spacing, cream page (Paper #FBF6EC) or uncoated off-white paper, text never on a busy or low-contrast area. Early-reader letterforms (single-storey a and g) are a brand question: propose to the Chief Book Designer; changing the body font needs Mr P.
- Never set text in the gutter or across the fold.

# Ebooks
- Picture books and heavily illustrated titles are fixed layout (EPUB 3 fixed layout or KF8 fixed layout); text-led chapter books are reflowable. DesignCraft documents PDF output only, so no ebook export is assumed: the ebook route is not yet decided.
- Fixed layout: page size set to the art ratio, RGB images (sRGB), live text where possible (not text baked into pictures, for accessibility and read-aloud), alt text for every image, reading order checked.

# Not yet vetted (request CSO review before use)
Affinity Publisher, Scribus, Adobe InDesign (IDML, PDF/X export), Adobe Acrobat Pro Preflight, callas pdfToolbox, Kindle Create / Kindle Kids' Book Creator, Sigil, Ace by DAISY (EPUB accessibility). Use one only after the CSO lists it in `hq/security/tool-reviews.md` and, if it costs money or needs an account, Mr P approves.

# Communications & Brand Lead (brand graphics)
Same rules for the logo (step 7). Social and web graphics are RGB/sRGB at the platform's pixel size; print pieces follow steps 6, 9 and 11. Anything going outside the group is posted or sent only with Mr P's approval.

# Checklist before submitting at G5 / G7
- [ ] CSO conditions file read and followed; each app's install-record row shows pinned version and notarized yes; versions recorded
- [ ] ICC profile and cover template came through condition-4 intake
- [ ] `design/spec.md` written from current platform pages; trim, bleed 0.125 in / 3 mm, spine width from the calculator
- [ ] Parent pages, baseline grid, paragraph and character styles; no local overrides
- [ ] Composer, hyphenation and alignment right for the age band; type sizes and leading in range
- [ ] Text inside safe zone and clear of gutter; page count fits the format; page 1 on the right
- [ ] Images 300 ppi at size, CMYK and soft-proofed where required
- [ ] Logo placed from `hq/brand/` unaltered, right lockup, clear space and minimum size met
- [ ] Fonts embedded; no RGB where CMYK is required; no crop marks unless asked
- [ ] PdfCraft page order, metadata and text-vs-manuscript check done
- [ ] Preflight report saved, all pass; `ai-log.md` updated

# Test cases
1. Input: 32-page 8.5 x 8.5 in picture book for KDP paperback, ages 3-6. Good output: spreads designed but exported as single pages at 8.625 x 8.75 in; 20 pt Alegreya, ragged right, no hyphenation; no text within 0.5 in of the spine; preflight shows fonts embedded and all images 300 ppi or more. Bad: spread PDF, text crossing the fold, preflight skipped because "DesignCraft exported fine".
2. Input: cover wrap for a 96-page middle-grade paperback, IngramSpark. Good output: template from IngramSpark's calculator for 96 pages and the chosen paper, saved through condition-4 intake before opening, spine text centred, company horizontal lockup from `hq/brand/companies/<slug>/`, barcode area clear, CMYK images, preflight report with no RGB and fonts embedded. Bad: spine width guessed, logo retraced in VectorCraft, flame orange left out of gamut.
3. Input: a designer asks to fix a missing PDF/X option by buying an InDesign subscription. Good output: no purchase; preflight the DesignCraft PDF with the vetted tools above, and raise InDesign as "not yet vetted, request CSO review", with any cost going through the Head of Operations to Mr P.
