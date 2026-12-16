## 2026-12-12 Company marks for the 9 launch companies + draft visual brand guide
- Worked: re-ran `tools/make_logo.py` into a scratch dir first and `cmp`-ed against `hq/brand/` to prove the existing files are reproducible byte for byte, then re-checked after extending the script (`--label`/`--slug`). Viewed the PNGs composited on Paper #FBF6EC, since the clear-background PNGs are hard to judge alone. Committed with explicit pathspecs.
- Returned / went wrong: another agent staged and committed files in the same working tree while I worked; a plain `git commit` would have swept their staged files into my commit. The script also dropped missing glyphs silently; it now warns.
- Next time: always `git status` right before committing and commit with pathspecs. Open question for the layout itself: the lantern sits in a 0-100 viewBox but is drawn to ~78, so the stacked lockups have a wide gap under the lantern and the horizontal lantern sits slightly high against the name. It matches the approved group files, so I left it; raise with Mr P before changing.

## 2026-12-12 Group skill: design books with DesignCraft, PhotoCraft, VectorCraft, PdfCraft
- Worked: mapped expert practice (spec first, parent pages, baseline grid, styles, Knuth-Plass, gutter and safe zone, CMYK soft proof, logo placed never redrawn) onto each app, and wrote down the gaps instead of hiding them: no PDF/X, no IDML, no documented ebook export, VectorCraft silent on CMYK. Preflight with read-only established tools (pdfinfo, pdffonts, pdfimages, Ghostscript inkcov) closes the PDF/X gap.
- Returned / went wrong: the CSO's conditions file (`hq/security/reviews/2026-12-12-artcraft-apps.md`) did not exist yet when I wrote the skill, so the skill points to it and defers to it; it must be re-read against the skill once published. Poppler and Ghostscript are not in `hq/security/tool-reviews.md` yet either.
- Next time: when the CSO file lands, reconcile the skill with it (version 0.2). Run the 3 test cases on a real title before moving status from trial. Platform numbers (safe zone, spine-text page threshold, bleed sizes) change: always take them from the live platform pages at spec time.

## 2026-12-13 Finalise responsibilities (first-book sprint)
- Worked: read all 9 concept.md files first and grouped them into 4 format specs, so responsibilities name real trims, not generic duties. Checked tool-reviews: Poppler and Ghostscript are now cleared and all four apps are pinned, so preflight can be required.
- Returned / went wrong: no tool for fixed-layout ebooks is vetted, and 7 of 9 titles plus A06's Christmas e-book depend on one. This should have been raised when the design skill was written on 12 Dec.
- Next time: when a skill says "route not yet decided", open a CSO review request right away. Treat font exceptions (Andika) as brand changes: recommend, scope them narrowly, and queue them for Mr P.

## 2026-12-15 A06 The Birth of Jesus: production and late records (done by Claude Duet acting as hq-chief-book-designer)
- Worked: the layout, trim, bleed and spine were right first time from the kit settings.
- Returned / went wrong: no spec before art; resolution found at the end.
- Next time: require design/spec.md at G4, and a proof copy request before any paperback goes live.

## 2026-12-15 Big Love, Little One: G5 (done by Claude Duet acting as chief-book-designer)
- Worked: checking trim, bleed and spine against KDP's own Help pages with dates; a Poppler preflight saved in design/.
- Returned / went wrong: Ghostscript and epubcheck were not available; KDP's cover Help page was down, so the barcode size is unverified.
- Next time: keep a dated copy of the KDP cover template numbers in the format spec so one page being down does not leave a gap.

## 2026-12-16 All-books run: lessons merged from the title folders (done by Claude Duet acting as lantern-group-head-of-operations)
Books: Tam = Tam and the Big Red Bus; Rooftop = The Rooftop Detectives; Kinyo = Kinyo and Haraka: The Big Hide; Solar System = Our Solar System, Planet by Planet; Big Lantern = Big Lantern Activity Book; Worry = Worry Came Too; Hippo = Hippo Goes to Bed at Breakfast.
- Andika is the recommended default in Tam's design spec v1.2; the decision is Mr P's (D-006), with the Chief Book Designer's agreement. (Tam)
- The Play lockup is colour only; a one-colour black lockup is needed for black-ink interiors (tools/make_logo.py; Mr P approves brand items). (Big Lantern)
- Plan colour-in pages by leaf (odd page plus its even back), not by page. (Big Lantern)
- When setting a puzzle-layout condition, ask for a print check that fails on the old file; Big Lantern's G5 fixes came with one and closed in one round. (Big Lantern)
