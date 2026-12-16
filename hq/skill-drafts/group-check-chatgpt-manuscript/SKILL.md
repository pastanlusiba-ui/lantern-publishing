---
name: group-check-chatgpt-manuscript
description: Use at G3 (and on any ChatGPT revision) to check a ChatGPT-drafted manuscript by script against the brief, the concept limits and the creation policy.
---
owner: hq-chief-subject-expert (with hq-chief-writer)
level: group (draft)
version: 0.1
last_tested: not yet
status: draft

(done by Claude Duet acting as lantern-group-head-of-operations, 2026-12-16) DRAFT ONLY: not installed, not in skills/REGISTRY.md. Needs the owner chief's craft review and the HQ People & Skills Lead's review before use.

Sources: hq/lessons/chief-subject-expert.md (15 Dec A06; 16 Dec Solar System, Big Lantern, Tam), chief-writer.md (15 Dec Big Love; 16 Dec Big Lantern), chief-researcher.md (13 Dec).

# Steps
1. Treat every ChatGPT output as a lead: record the check in ai-log.md.
2. Number match: script every number in the manuscript against the G1 brief; list unmatched numbers.
3. Limits: script the concept's limits (word counts per page/spread, sentence length, difficulty counts, decodable words) and list breaches.
4. Kept lines: script exact-sentence matches against v0 per spread (apply the Chief Writer's ruling on ChatGPT v0 once issued).
5. Speech list: one table of quoted-speech pages and speakers, carried into G4/G5 art checks.
6. Read any "How we made this book" or AI note against the creation policy (all parts AI-created, Mr P reviews); no claim of human makers or checkers.
7. Return breaches as numbered changes; substantial rewrites go to chatgpt-tasks.md, not to Claude.

# Checklist before submitting
- [ ] Scripts run by the reviewer, outputs saved
- [ ] All numbers matched or explained
- [ ] Limits breaches listed
- [ ] AI note matches policy

# Good example / bad example (figures illustrative; check real ones)
- Good: "110 numbers matched; 3 page numbers unmatched (not facts). Limits: 4 of 12 puzzles over the grid size."
- Bad: "Facts look right."

# Test cases
1. Input: AI note saying "our team of editors checked every page". Good output: flagged against the creation policy with a corrected line.
2. Input: activity draft with mazes above the concept size. Good output: each breach listed by page.
