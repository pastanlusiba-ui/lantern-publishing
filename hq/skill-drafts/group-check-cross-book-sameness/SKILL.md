---
name: group-check-cross-book-sameness
description: Use at G0 concept, G3 and every G4 batch to check that books across companies do not share a look, creature, gag, ending or device.
---
owner: hq-chief-illustrator (with hq-chief-writer)
level: group (draft)
version: 0.1
last_tested: not yet
status: draft

(done by Claude Duet acting as lantern-group-head-of-operations, 2026-12-16) DRAFT ONLY: not installed, not in skills/REGISTRY.md. Needs the owner chief's craft review and the HQ People & Skills Lead's review before use.

Sources: hq/lessons/chief-illustrator.md (13 Dec x2, 16 Dec Hippo, Worry), chief-writer.md (13 Dec G3, 16 Dec Worry), chief-subject-expert.md (13 Dec G3).

# Steps
1. List every title in the run with its lead character(s), creature species and colour, hair and skin, family pattern, landmark, ending, running gag and main device.
2. Record each lane's reserved lead colour as hex plus CIELAB L and chroma; compute every derived colour (tints, overprints).
3. Flag any pair that shares a species, a lead colour within a set L/chroma distance, a silhouette, a gag, an ending or a device.
4. For a shared animal, write numeric differences into both character sheets (hue, L, chroma, pose, family layout).
5. Run the head-swap test across the batch: swap leads between books; if nobody would notice, flag it.
6. Send flags to both companies' Heads of Operations at G0, while colour and shape are cheap to change.

# Checklist before submitting
- [ ] Every title in the run is in the table
- [ ] Colours checked by numbers, not labels
- [ ] Text sameness (endings, gags, devices) checked as well as art
- [ ] Each flag names both books and a proposed fix

# Good example / bad example (figures illustrative; check real ones)
- Good: "Fizz (Worry) and the hippo (Hippo) are both round purple leads: Fizz moves to L 72, chroma 18; Hippo keeps L 45; Fizz gets a pointed silhouette."
- Bad: "The two creatures look a bit alike."

# Test cases
1. Input: two books with elephants. Good output: numeric colour and composition differences written into both character sheets.
2. Input: three books ending with the child asleep. Good output: flags the shared ending and asks at least one to change before G3.
3. Input: two lead colours labelled differently but within the L/chroma limit. Good output: flags them despite the labels.
