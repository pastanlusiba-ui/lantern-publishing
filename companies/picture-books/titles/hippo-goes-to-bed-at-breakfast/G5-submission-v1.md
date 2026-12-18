gate: G5 Final art and layout
title: Hippo Goes to Bed at Breakfast
company: Acacia Lantern Picture Books
submitted by: lantern-picture-books-book-designer (done by Claude Duet acting as lantern-picture-books-book-designer)
date: 2026-12-18
version: v1
approvers: lantern-picture-books-illustrator + lantern-picture-books-subject-expert, then lantern-picture-books-head-of-operations (APPROVED FOR HQ), then HQ Chief Book Designer

## What is submitted

Built from the 19 kept pictures that Mr P put in Drive ("New Images batch", 17 Dec), the G3 v3 manuscript (449 words) and design/design-spec.md.

| File | Check |
|---|---|
| Paperback-Interior_KDP.pdf | 32 pages, 8.625 x 8.75 in each (8.5 x 8.5 trim with bleed), 300 ppi, 18.9 MB |
| Paperback-Cover_KDP.pdf | one page, 17.3251 x 8.75 in (spine 0.0751 in for 32 pages at 0.002347 in a page) |
| Kindle-Cover_2560.jpg | 2560 x 2560 RGB |
| Kindle-FXL.epub, EPUB3-FXL.epub | 33 pages, 1400 px; epubcheck 5: 0 errors, 0 warnings for both |
| Phone-PDF.pdf, Print-at-Home_A4.pdf | 33 pages each |
| contact-sheet.jpg | every page in order |

Where the files are: Drive folder 06 "Final package" (cover, Kindle cover, both EPUBs, phone and A4 PDFs, contact sheet, and the interior as four review parts of 8 pages, because the Drive connector refuses files over about 7 MB). The full single-file KDP interior and every other file are in the project folder lantern-final/hippo-goes-to-bed-at-breakfast. Build scripts: build/hb.py, build/epubgen.py, build/alttext.py (fonts and outputs stay out of git).

## G4 conditions

1. Palette lock: every pixel compared with the six palette colours (and their mixes towards Sun cream and Night indigo, distance 40). Off-palette share at most 2.4% (S04), most files 0.0%. PASS, nothing recoloured.
2. Greyscale check: no pixel under grey value 25 in any file, so no 300% black risk. S06 in greyscale: the elephants (mid grey on the light bank) and Hippo (mid grey on the dark water) are a similar value but never touch, and each stands clear of its ground. PASS.
3. Upscaling: Lanczos, 887 to 2,625 px tall (about 2.96x). The flat painted style holds up; checked at 100% on S01, S07 and S13.
4. S12 and BACK tiptoe: still PROVISIONAL, Mr P decides (see open items). The S12 tail also curls up, which the G4 log flagged as wrong for a hippo on BACK v1.
5. Mr P's human review of all art: still needed before G7.

## Layout notes (where I went away from the spec, and why)

- Type: Alegreya (OFL) 20/28 body, italics for the whispers, bold italic for the noise words; Alegreya SC for small caps. Straight quotes and apostrophes from the manuscript are set as curly ones.
- Text colour is picked per block from the art under it (Ink or Paper) and every block was measured. All blocks are at least 4.5:1. These are under 8:1 because the art has no calmer place: S01 Munch 5.5, S02 "Bed." 5.5, S08 7.6, S09 5.5 and 7.5, S10 5.1, 5.3 and 6.0, S11 5.0, S12 4.5, S13 5.7.
- Moved off the spec's text areas so no word sits on a face, the moon or a branch: S01 all text in the right-page sky, in manuscript order; S05 all text on the right page; S09 "Above her" on the right page under "She breathed"; S10 all upper text on the right page's brown water; S14 the last lines above Hippo and the moon.
- S13: the art is moved 0.75 in left (edge column repeated) so the small monkey's face is clear of the gutter (was 0.18 in from the spine, now about 0.7 in).
- Reading order: a script compares the printed lines of each spread, in reading order (left page, then right page), with manuscript v3. The first build had four spreads out of order (S01 "Munch, munch." after the grass line; S03 and S06 with the noise or the refrain on the wrong page; S09 "Above her" first). All four fixed and re-checked. Every spread now matches the manuscript line for line, except S04, where *Chitter-chatter* is repeated four times among the nests as the spec asks ("repeated small, several times").
- Gutter check in the build: no word in the band 8.0 to 9.25 in, and none outside the live area. The first build split S09's top line across the spine; fixed.
- Spots on cream pages (P01, P03, BACK, P32) are colour-matched to the page so no square edge shows.
- The front-cover lockup sits on a small Paper panel at the foot, as the house rule and the spec ask (it was unreadable on the indigo water).
- Back-cover blurb: from marketing-outline.md, with the refrain set as "Shh! It's my bedtime." to match the manuscript. Barcode box 2.0 x 1.2 in, Paper, lower right.
- Alt text (EPUB): the spec asked for a picture description only. Because every page is an image, each alt text gives the page's words first and then the picture, written from the final art.

## Open items

1. Mr P: S12 and BACK tiptoe (keep, or fix the feet with ChatGPT's Edit tool).
2. Mr P: human review of all art and of the built pages (creation policy).
3. Mr P: creator credit on the copyright page and KDP (now "Text and pictures created with AI tools (ChatGPT and Claude) and reviewed by a person"), the dedication page (now the fish picture only, no words), and the age band (3 to 7).
4. G7: check the spine against KDP's live cover calculator for premium colour, 32 pages; rebuild the wrap if it differs.
5. Kindle Previewer and Ghostscript were not run (not installed here); KDP's own previewer runs at G7.

---

## Review: lantern-picture-books-illustrator (done by Claude Duet acting as lantern-picture-books-illustrator), 2026-12-18

```
reviewer: lantern-picture-books-illustrator
verdict: APPROVED WITH CONDITIONS
changes required: none
reason: I compared every built page in the contact sheet and the spread previews with the 19 kept pictures. No character, face or tell-tale feature is cut by the 0.25 in lost at each outside edge (0.125 in from fitting 2:1 art to the 17.25 in spread, 0.125 in trim). No word sits on a face. The S13 shift keeps the monkey whole. The colour-matched spots show no edge on the cream pages.
```
Notes: Minor: on page 17 the top-right ibis's beak tip comes within about 0.2 in of the top trim; acceptable, it is not a face. Conditions: the S12 and BACK tiptoe stays with Mr P; on S12 the tail curls up, which the G4 log called wrong for a hippo on BACK v1, so Mr P's choice there should cover the tail as well as the feet.

## Review: lantern-picture-books-subject-expert (done by Claude Duet acting as lantern-picture-books-subject-expert), 2026-12-18

```
reviewer: lantern-picture-books-subject-expert
verdict: APPROVED
changes required: none
reason: I re-ran the manuscript match on the final build myself: all 14 spreads match manuscript v3 line for line in reading order (S04's repeated noise word is the spec's). The Real hippos page matches manuscript p. 32 word for word, Stay safe line included. I read all 33 alt texts against the pictures: the S11 shapes behind Hippo are described as earlier shapes of her, not other hippos, and nothing in the alt text claims a fact the G1 brief does not support.
```

## Review: lantern-picture-books-head-of-operations (done by Claude Duet acting as lantern-picture-books-head-of-operations), 2026-12-18

```
reviewer: lantern-picture-books-head-of-operations
verdict: APPROVED FOR HQ
changes required: none
reason: Both co-approvers approve. I checked the outputs against the gate list: 32-page interior at 8.625 x 8.75 in, wrap at 17.3251 x 8.75 in, Kindle cover 2560 px, both EPUBs 0 errors in epubcheck, phone and A4 PDFs, contact sheet. The Drive copy is complete except the single-file interior, which is too big for the connector and is honestly reported with its location. Spend: $0.
```

## Review: HQ Chief Book Designer (done by Claude Duet acting as HQ Chief Book Designer), 2026-12-18

```
reviewer: HQ Chief Book Designer
verdict: APPROVED WITH CONDITIONS
changes required: none at G5
reason: The build is scripted and repeatable, every text block has a measured contrast, and the gutter and reading-order checks are built in, which the Faith and Big Love builds lacked. The lockup on Paper and the colour-matched spots follow house rules.
```
Notes: Conditions carried to G7: (1) check the spine on KDP's live calculator and rebuild the wrap if it differs; (2) run KDP's previewer on both interior and cover and fix anything it flags; (3) Mr P's decisions on the tiptoe, the creator credit, the dedication and the age band; (4) Mr P's human review of the built pages.

G5: APPROVED at HQ with conditions, 2026-12-18.
