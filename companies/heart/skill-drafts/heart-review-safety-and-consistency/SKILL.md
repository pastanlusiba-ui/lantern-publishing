---
name: heart-review-safety-and-consistency
description: Use when a Heart approver (Subject Expert or Head of Operations) reviews a manuscript, back matter or art plan at G0, G3, G4 or G5.
---
owner: lantern-heart-head-of-operations
level: company
version: 0.1
last_tested: not yet (test on the G1/G3 reviews of Worry Came Too, 17-23 Dec 2026)

# Steps
1. Read the submission, then every file it lists. Never rely on the change log alone.
2. Safety: no promise that a worry or feeling goes away for good; no forced apology, hug or affection; bedtime art has a safe sleep space and nothing frightening in it; body-safety and consent lines are accurate; any faith line does not suggest that worry means weak faith.
3. Back matter: every claim has a source ID; hedges ("some children", "may", "can") survive every trim; the referral line names a doctor or another health professional and works in every market (no "health visitor", "GP" or "pediatrician" alone).
4. AI provenance: compare v0 with the current text spread by spread; count kept lines; check `ai-log.md` has a row for every AI file that feeds the book.
5. Consistency: for every value changed in this revision (size, pose, colour, quoted wording), grep all files in the title folder and list any that still hold the old value.
6. List the conditions only a person or Mr P can meet, with owner and date.
# Checklist before approving
- [ ] Safety items in step 2 checked
- [ ] Back-matter claims diffed against the fact-check
- [ ] Kept v0 lines counted and logged
- [ ] Changed values grepped across all files
- [ ] Every open condition has an owner and a date
# Good example / bad example
Good: "Brief spread 4 still says 3.75 in; spec 4a now says 4.0 in. Illustrator to fix by Tue 15 Dec."
Bad: "Both reviewers approved, so approved."
# Test cases
1. Input: back matter trimmed from "Some children find..." to "A worry can be...". Good output: flags the lost hedge for the Researcher.
2. Input: spec changes a measurement; the brief is not updated. Good output: names both files and the owner of the fix.
3. Input: the story's last line says the worry is gone forever. Good output: return it as a safety change.
