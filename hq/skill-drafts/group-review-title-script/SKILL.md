---
name: group-review-title-script
description: Use when a title folder brings a script (checker, generator, build tool) that must be reviewed before it runs on book files.
---
owner: hq-chief-security-officer (with hq-chief-it-officer)
level: group (draft)
version: 0.1
last_tested: not yet
status: draft

(done by Claude Duet acting as lantern-group-head-of-operations, 2026-12-16) DRAFT ONLY: not installed, not in skills/REGISTRY.md. Needs the owner chief's craft review and the HQ People & Skills Lead's review before use.
This skill is about reviewing code, so it also needs the Chief IT Officer's and Chief Security Officer's approval; neither may approve it alone if they wrote it.

Sources: hq/lessons/chief-security-officer.md (13 Dec, 16 Dec), chief-it-officer.md (13 Dec, 16 Dec Tam, Big Lantern), chief-book-designer.md (16 Dec Big Lantern).

# Steps
1. Order: review, freeze hashes (SHA-256), then run. A script that ran before review is logged as a process miss.
2. Read the whole script: imports, network use, file opens and writes, subprocess, secrets. Run only as python3 -I on local files.
3. Tests: each checker has negative tests (a deliberately broken input it must catch); any helper that feeds a checker has its own small test; layout checks also run on the rendered PDF, and a print check must fail on the old file.
4. Write reviews/script-review-YYYY-MM-DD.md in the title folder: verdict, hashes, conditions (any edit means a new review; re-review before group use).
5. Record the verdict in hq/security/tool-reviews.md and a copy in hq/security/reviews/.
6. Note any downloaded asset (fonts) with its licence and hash.

# Checklist before submitting
- [ ] Hashes frozen before first run
- [ ] Negative tests present and passing
- [ ] After-layout check on the PDF
- [ ] tool-reviews.md updated

# Good example / bad example (figures illustrative; check real ones)
- Good: "decodable_check.py, hash recorded; python3 -I; negative test with a non-decodable word fails as expected; APPROVED WITH CONDITIONS."
- Bad: "Script looks fine, ran it."

# Test cases
1. Input: puzzle checker with no broken-puzzle test. Good output: RETURNED with a required negative test.
2. Input: script that calls the network. Good output: blocked until the call is removed or separately cleared.
