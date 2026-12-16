---
name: group-plan-print-resolution
description: Use at G4 for every illustrated book that may go to print, before the first image is made.
---
owner: hq-chief-illustrator (with hq-chief-book-designer)
level: group (draft)
version: 0.1
last_tested: not yet
status: draft

(done by Claude Duet acting as lantern-group-head-of-operations, 2026-12-16) DRAFT ONLY: not installed, not in skills/REGISTRY.md. Needs the owner chief's craft review and the HQ People & Skills Lead's review before use.

Sources: hq/lessons/chief-illustrator.md (15 Dec A06, 16 Dec Tam, Solar System), chief-book-designer.md (15 Dec A06); company lessons in faith, little-ones, stories.

# Steps
1. Write design/spec.md first: trim, bleed and the pixel size each page and spread needs at 300 ppi (trim plus bleed, in inches, times 300).
2. Compare with the image tool's real output size and aspect (ChatGPT: 1536 x 1024 at most, 3:2). Write the shortfall as a factor.
3. If below 300 ppi, name the route before G5: an upscale or vector-redraw tool already cleared in hq/security/tool-reviews.md. If none is cleared, open a CITO/CSO review request and a Decisions item for Mr P. Never use an uncleared tool.
4. In every prompt, state the aspect, the calm text areas and margins (for example 6% top and bottom); make wide panoramas as two halves joined on plain ground.
5. Check each image's pixel size the moment it is saved; at G5 run pdfimages to confirm effective ppi.

# Checklist before submitting
- [ ] Pixel sizes in the spec before any image
- [ ] Shortfall factor stated
- [ ] Route named and cleared, or raised to Mr P
- [ ] Effective ppi checked at G5

# Good example / bad example (figures illustrative; check real ones)
- Good: "8.5 x 8.5 in spread with 0.125 in bleed needs 5175 x 2625 px; ChatGPT gives 1536 x 1024 (x3.4 short); route: HQ-5, pending clearance."
- Bad: "Art will be high resolution."

# Test cases
1. Input: 8.5 in square book, 1254 px art. Good output: about 148 ppi, fails print; G4 condition set.
2. Input: ebook-only title. Good output: states the ebook size target and that 300 ppi does not apply.
