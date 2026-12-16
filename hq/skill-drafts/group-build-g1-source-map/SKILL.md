---
name: group-build-g1-source-map
description: Use when a Researcher builds or a reviewer checks a G1 brief or fact-check.
---
owner: hq-chief-researcher
level: group (draft)
version: 0.1
last_tested: not yet
status: draft

(done by Claude Duet acting as lantern-group-head-of-operations, 2026-12-16) DRAFT ONLY: not installed, not in skills/REGISTRY.md. Needs the owner chief's craft review and the HQ People & Skills Lead's review before use.

Sources: hq/lessons/chief-researcher.md (15 Dec Big Love; 16 Dec Worry, Solar System, Hippo, Kinyo).

# Steps
1. Use the group trusted-sources list first; propose additions or removals to the Chief Researcher (the list changes: e.g. a source that closed).
2. One row per claim, including picture-only facts the art must show, with source, page review date and date checked.
3. Conservation status only from IUCN (or FishBase for fish), with the assessment date.
4. Changing numbers (moon counts, statuses, populations): a dated line in the book ("as of 2026") and a re-check at G5 and G7.
5. Read quotes from the page itself, not a summarising fetch; reviewers re-check at least three rows against the source.
6. A claim without a source is relabelled as a hypothesis with a source that says so, or cut, or marked [TO VERIFY].

# Checklist before submitting
- [ ] Every row has source, review date, date checked
- [ ] Picture-only facts included
- [ ] Changing numbers dated in the book and flagged for G5/G7
- [ ] Statuses from IUCN/FishBase only

# Good example / bad example (figures illustrative; check real ones)
- Good: "Saturn moons: 274 (NASA page reviewed 2026-xx, checked 2026-12-16); book line dated; re-check at G5, G7."
- Bad: "Saturn has the most moons (various sources)."

# Test cases
1. Input: fact-check citing a general page for a fish's status. Good output: replaced with IUCN/FishBase and date.
2. Input: moon count with no date in the text. Good output: dated line required and G5/G7 re-check added.
