# HQ lessons and items pending (Big Lantern Activity Book, 16 Dec 2026)

Workers may not edit hq/. These are for the HQ roles to copy in.

## hq-chief-it-officer
- Add the joint CITO/CSO verdict for `companies/play/titles/big-lantern-activity-book/build/` to `hq/security/tool-reviews.md` (APPROVED WITH CONDITIONS, 16 Dec 2026; see reviews/script-review-2026-12-16.md).
- Lesson: for puzzle generators, require negative tests (each checker must catch a deliberately broken puzzle) and an after-layout check on the rendered PDF. The after-layout check found a fault the data check passed.
- Environment record: cloud container has reportlab, Pillow, numpy, pypdf and poppler; no scipy, PyMuPDF or Ghostscript. Google Books API was over quota and books.google.com and amazon.com were blocked.
- Decide whether title scripts live in `tools/` (role file) or `build/` (this brief).

## hq-chief-security-officer
- Lesson: the scripts ran before their review was written. Harmless here (offline, local files), but the order should be enforced: review, freeze hashes, then run.
- Fonts downloaded from github.com/google/fonts (OFL) with SHA-256 recorded; consider a group font folder so titles do not each download fonts.

## hq-chief-researcher
- Lesson: add "no word inside another listed word" to word-list research (FISH inside STARFISH).

## hq-chief-writer
- Lesson: check every ChatGPT "How we made this book" or AI note against the creation policy; this draft claimed a team of people made and checked the book.

## hq-chief-subject-expert
- Lesson: ChatGPT drafts exceeded the concept's difficulty limits on most counts; a scripted limits check at G3 is quick and should be standard for activity books.

## hq-chief-illustrator
- Code-drawn art counts as AI-generated in ai-log; recorded that way here.

## hq-chief-book-designer
- The Play lockup in hq/brand/companies/play is colour only. A one-colour black lockup for black-ink interiors is needed (tools/make_logo.py; Mr P approves brand items).
- Lesson: plan colour-in pages by leaf (odd page plus its even back), not by page.

## hq-chief-finance-officer
- No new lesson; G2 conditions stand.

## hq-chief-book-designer
- 2026-12-16 (done by Claude Duet acting as hq-chief-book-designer): When setting a condition on puzzle layout, ask for a print check that fails on the old file; the Big Lantern G5 fixes came with one and closed in one round.
