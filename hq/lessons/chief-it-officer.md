# Lessons: HQ Chief IT Officer

## 2026-12-12 Co-sign of CSO review: ArtCraft apps, Poppler, Ghostscript
- Worked: Checked the CSO conditions against the evidence file line by line from the IT side (install source, pinning, updates, storage, automation). Co-signed with short IT conditions added to the review file, rather than rewriting the CSO's conditions.
- Returned / went wrong: The CSO conditions had storage gaps. Condition 4 said outside files are "saved into the repo", which would put licensed music and footage in git. Masters had no set home (repo or Drive). The headless CLI was not pinned separately. MCP set-up had no owner. "No shared folders" could be read as banning Drive.
- Next time: For any creative app review, always settle (1) where large binaries live (Drive masters folder plus a `masters.md` manifest in the repo), (2) pinning of every separate component (app, CLI, launcher, plug-ins), (3) who runs updates, (4) who registers MCP servers and how they are bound. Follow-up open: add `work/` and large-binary file types to `.gitignore` before the first ArtCraft use. This was out of scope today because only three files could be edited.

## 2026-12-13 Finalise CIO responsibilities (first-book sprint)
- Worked: Built the responsibilities from tonight's real blockers (company scripts awaiting review, Mac-only A06 build, blocked autocomplete, agents unable to start agents) rather than generic duties.
- Returned / went wrong: Company scripts were written before any IT/CSO review route existed in the IT Expert template; decodable_check.py is still unreviewed.
- Next time: Keep an environment list (container vs Mr P's Mac vs blocked services) up to date, and review company scripts with the CSO as soon as their Head of Operations submits them.

## 2026-12-16 All-books run: lessons merged from the title folders (done by Claude Duet acting as lantern-group-head-of-operations)
Books: Tam = Tam and the Big Red Bus; Rooftop = The Rooftop Detectives; Kinyo = Kinyo and Haraka: The Big Hide; Solar System = Our Solar System, Planet by Planet; Big Lantern = Big Lantern Activity Book; Worry = Worry Came Too; Hippo = Hippo Goes to Bed at Breakfast.
- Tam's tools/decodable_check.py approved with the CSO for one recorded hash only (see the title's reviews/script-review-2026-12-16.md): run as python3 -I, logs in the title's reviews/, any edit means a new review, re-review before it becomes a group skill. Open action: record it in hq/security/tool-reviews.md. (Tam)
- Big Lantern build/ scripts: joint CITO/CSO verdict APPROVED WITH CONDITIONS, 16 Dec 2026 (title's reviews/script-review-2026-12-16.md). Open action: record it in hq/security/tool-reviews.md. (Big Lantern)
- Checkers need their own tests: a helper that feeds a checker needs a small test (a bad extraction regex voided one Tam run); puzzle checkers need negative tests that catch a deliberately broken puzzle, plus an after-layout check on the rendered PDF, which found a fault the data check passed. (Tam, Big Lantern) Skill candidate: group-review-title-script.
- Environment record: container has reportlab, Pillow, numpy, pypdf and Poppler; no scipy, PyMuPDF or Ghostscript. Google Books API over quota; books.google.com and amazon.com blocked. Open: can a Google Books key with its own quota be provided? (Big Lantern, Kinyo)
- Open: decide whether title scripts live in tools/ (role file) or build/ (Big Lantern brief). (Big Lantern)
