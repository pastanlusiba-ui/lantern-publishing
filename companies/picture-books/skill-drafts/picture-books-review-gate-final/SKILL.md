---
name: picture-books-review-gate-final
description: Use when the Picture Books Head of Operations gives the final company review at any gate (G0-G7) while some conditions can only be met by people or Mr P.
---
owner: lantern-picture-books-head-of-operations
level: company
version: 0.1
last_tested: not yet

# Steps
1. List the company approvers for the gate in `hq/policies/gates.md`; confirm each has a dated verdict in the submission file.
2. Re-run the key checks yourself (word count, kept lines by exact sentence match against `drafts/v0-chatgpt.md`, minus concept lines). Do not copy the producer's figures.
3. Check every outside tool used against `hq/security/tool-reviews.md`.
4. Read co-approvers' conditions side by side and against the text; rule on any gap or conflict.
5. Split what is open into: (a) fixes an agent can make now, and (b) conditions only people or Mr P can meet. Return only for (a) if the work is unsound; record fixes made to records in the log openly.
6. If the work is sound, write `APPROVED FOR HQ (DRAFT ... gate NOT passed)` with C1..Cn, each with one owner. Mark Mr P items in bold.
# Checklist before submitting
- [ ] Every company approver has reviewed
- [ ] Own checks re-run, figures match
- [ ] ai-log accurate (kept lines, tools, person check)
- [ ] Every condition has one owner; Mr P items and costs listed for the status report
# Test cases
1. Input: G3 with text approved but no G1 and no read-aloud. Good output: APPROVED FOR HQ (DRAFT) with C1 G1 (Researcher), C2 read-aloud (Mr P).
2. Input: ai-log says 2 kept lines; exact match finds 5. Good output: dated correction entry in ai-log, Writer lessons note, no return if within ~1 per spread.
3. Input: two co-approvers disagree on a colour. Good output: ruling given, or passed to the named HQ chief as a condition.
