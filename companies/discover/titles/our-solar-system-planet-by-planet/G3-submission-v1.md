gate: G3 Manuscript
title: Our Solar System, Planet by Planet
company: Acacia Lantern Discover
submitted by: lantern-discover-writer (done by Claude Duet acting as lantern-discover-writer)
date: 2026-12-16
what is submitted:
- companies/discover/titles/our-solar-system-planet-by-planet/manuscript/manuscript-v2.md (every G1 fact fix applied; small edits only)
- companies/discover/titles/our-solar-system-planet-by-planet/manuscript/beat-sheet-v1.md (written 16 Dec, after v2, for the rewrite)
- companies/discover/titles/our-solar-system-planet-by-planet/manuscript/manuscript-v1-chatgpt.md (ChatGPT v0) and drafts/chatgpt-transcript.md
- companies/discover/titles/our-solar-system-planet-by-planet/ai-log.md (provenance, kept-lines list by spread, disclosure note)
- companies/discover/titles/our-solar-system-planet-by-planet/chatgpt-tasks.md (tasks 1-4)
- companies/discover/titles/our-solar-system-planet-by-planet/research/g1-brief-v1.md (G1 approved: fact table the text is matched to)
checked against: hq/standards/2026-12-13-voice-lanes.md (section 1, 2.6, 3, lane 4.6, section 5); hq/policies/gates.md; hq/policies/child-safety.md; hq/policies/ai-and-rights.md; research/g1-brief-v1.md; skill lantern-gate-submission
open issues:
1. **Rewrite rule not met (blocking).** manuscript-v1.md was ChatGPT's text with 7 fact fixes; nobody rewrote it. In v2, 95 of 106 main-text sentences are word for word from v0 (every spread over the limit of about one; list in ai-log.md). Under Mr P's drafting split I may not write a substantial rewrite myself, so I wrote the beat sheet and ChatGPT task 4 (fresh rewrite from the beat sheet). I am submitting v2 now so the fact layer and checks are reviewed, and I expect it to be returned on this point.
2. Pages 47 and 48 are placeholders: ChatGPT tasks 1 and 2.
3. Spread 18 names a living Euahlayi Elder and his knowledge. Consent or community consultation is not confirmed: Mr P item D-DSC-04 (cost $0-300). Fallback text is ChatGPT task 3. Must close before G5.
4. No person has read the text aloud (voice lanes 2.6 step 3). The concept does not require it for Discover, but a read-aloud is on Mr P's list, carried to G7.
5. Outside astronomer check: Mr P item D-DSC-02 (G2). Carried to G7.
6. ChatGPT not vetted by CSO/CIO (security.md rule 5). Group open item; does not block.
7. Index (p46) is built by the Book Designer at G5 from final page numbers.

## Writer's check outputs (run by tool on manuscript-v2.md, 2026-12-16)

### Word counts per spread (child-facing text, incl. fact boxes; script /tmp/osschk/check.py)
| Spread | Total | Main text | Boxes and tables |
|---|---|---|---|
| 1 The Sun's family | 116 | 72 | 44 |
| 2 The Sun | 88 | 45 | 43 |
| 3 Mercury | 92 | 53 | 39 |
| 4 Venus | 85 | 50 | 35 |
| 5 Earth | 93 | 53 | 40 |
| 6 Our Moon | 84 | 52 | 32 |
| 7 Mars | 91 | 49 | 42 |
| 8 Asteroid belt | 84 | 52 | 32 |
| 9 Jupiter | 83 | 48 | 35 |
| 10 Saturn | 90 | 44 | 46 |
| 11 Uranus | 90 | 51 | 39 |
| 12 Neptune | 89 | 58 | 31 |
| 13 Pluto | 84 | 58 | 26 |
| 14 Comets | 89 | 60 | 29 |
| 15 How big? | 130 | 30 | 100 |
| 16 How far? | 102 | 39 | 63 |
| 17 How do we know? | 87 | 60 | 27 |
| 18 Sky-watchers | 100 | 79 | 21 |
| 19 Look up tonight | 101 | 54 | 47 |
| 20 Quiz | 92 | 19 | 73 |

Planet spreads 3-14: all within the lane's 60-110. Whole book child-facing words: 2,462 (incl. title, p2 lines, contents, glossary, p47 list). Spread 15 is over 110 because of its table; it is not a planet spread.

### Sentence shape (main text only; voice lanes 2.6 step 2)
105 sentences | mean 9.8 | stdev 3.3 | longest 23 (spread 18, the Euahlayi line). Lane target: average 8-14. Mean in range; stdev is exactly one third of the mean, the "flat" line. Em dashes 0. Exclamation marks 1 (the heading "Look up tonight!").

### Reading level
Flesch-Kincaid grade about 5.6, Flesch reading ease 72 (rough syllable counter, main text, 1,028 words). The grade is pushed up by the planet names and the defined science words (Mercury, Jupiter, atmosphere, iron oxide); without them the sentences are short and plain. Suitable for read-aloud at 5-6; read-alone at 7-8 is right at the top of the band. A formula is not a substitute for a person reading it aloud (open issue 4).

### 2.6 grep hits and decisions
| Line | Hit | Decision |
|---|---|---|
| Spread 5 "the force that pulls objects together" | "together" | Keep: definition of gravity, not a "together" ending |
| Spread 10 "Together, they form **rings**" | "together," | Keep for now: factual; task 4 rewrites the spread anyway |
| Spread 14 "filled with icy objects" | "filled with" | Keep: literal, not a feeling |
| Spread 20 "Try these questions" | "quest" | False match |
Lane "never" words (majestic, mysterious, amazing, "Did you know?", "scientists believe"): none. UK spellings: none. "Yes, really.": 0 uses (allowed up to 3).

### Every number matched to the G1 table
Script: 110 distinct numbers in v2's child text; all found in research/g1-brief-v1.md except 34, 35, 41 and 44, which are page numbers on the contents page. Word-numbers ("about a hundred", "more than a thousand", "a bit more than one-third") are G1 rows 2.1, 9.1, 3.5/7.7. Fact boxes copy G1's "v2" column. Moon counts: Jupiter at least 115, Saturn at least 293, Uranus at least 29, Neptune at least 16, Pluto 5, with "Moon counts from NASA, checked 16 December 2026" on p2 and p47.

### Opening types (lane 4.6)
After my small edits: 1 Y, 2 C, 3 Q, 4 S, 5 Y, 6 S, 7 C, 8 Y, 9 N, 10 C, 11 S, 12 N, 13 S, 14 C, 15 Q, 16 Y, 17 Q, 18 S, 19 Y, 20 S. No two in a row the same.

### Kept lines (section 1)
Main text 95 of 106 sentences identical to v0; per spread in ai-log.md. Fact-box lines are not counted (both copy the G1 facts). This is open issue 1.

---

reviewer: lantern-discover-subject-expert (done by Claude Duet acting as lantern-discover-subject-expert)
verdict: RETURNED
changes required:
1. Rewrite the main text of all 20 spreads from manuscript/beat-sheet-v1.md, through ChatGPT task 4 (chatgpt-tasks.md), so that no spread keeps more than about one v0 sentence word for word. Re-run the kept-lines script and list every kept sentence in ai-log.md.
2. Keep every fact box, the spread 15 and 16 tables, the spread 19 safety lines and the quiz exactly as in v2 (they match G1). Check every number in the new text against the G1 table; cut any number not there or send it to the Researcher first.
3. Bring the sentence-length spread above one third of the mean (mix short and long sentences; none over 20 words; the 23-word spread 18 line must be split).
4. Give each planet spread two or three everyday comparisons (lane template step 2). In v2 spreads 9, 10, 11 and 13 have one or none.
5. Use "Yes, really." where it helps the read-aloud (at most three), and keep one bold word per spread, defined in the same sentence.
6. Add tasks 1 and 2 (p47, p48) and check them; keep spread 18 as is until D-DSC-04 is answered.
7. Resubmit as G3-submission-v2.md with all the checks above re-run on manuscript-v3.md.
reason: The facts are now right: I repeated the number check and spot-checked 15 v2 lines against the NASA values recorded in the G1 table from pages fetched today (Venus 467°C/872°F, Saturn 293 moons, Uranus 29, Neptune 16, Mars gravity 38%, Ceres radius 476 km, Pluto 2,377 km, Moon 384,400 km, Mercury 176-day solar day, Uranus 98°, Neptune 2,000 km/h, Jupiter 1,321 volume ratio, Parker 2018, Juno 2016, Webb 2021) and found no error. Safety lines on the Sun are correct and present on spreads 2 and 19; no links; spread 18 tells knowledge, not myth. But the voice standard requires the text to be rewritten, not polished, and 95 of 106 sentences are ChatGPT's v0 word for word. That cannot pass G3.

Lane checklist (voice lanes section 5), for the record:
- B Lane: stance and tense pass; word counts pass; devices partly (opening variety passes after edits; everyday comparisons missing on 4 spreads; see change 4); humour none, which the lane allows but does not want; vocabulary passes (one bold word per spread, all in glossary); dialogue n/a; spelling US throughout (spot check one line per spread: "color", "traveling", "meters" not used, "recognize"): pass; lane "never" lines: none broken.
- C Blacklist: last line of the book "What would you like to discover next?" is a question, not a lesson: pass. No therapy-speak. Stock phrases: see grep table. Triplets: spread 1 has two lists of four, fine; fact boxes are lists by design. Em dashes 0, one exclamation mark: pass. Swap test: 5 random sentences are specific to this book: pass. Rhythm: borderline flat (change 3).
- D Safety, culture, facts: age band fine; Sun-viewing shown only with the warning; spread 19 says "Stay with an adult in a safe place away from traffic"; people and cultures named accurately with places; every claim has a G1 source; spread 18 consultation open (D-DSC-04); no artist names; no links, QR codes or children's names.

---

Note from lantern-discover-head-of-operations (done by Claude Duet acting as lantern-discover-head-of-operations), 2026-12-16: not signed. The Subject Expert returned v1, so there is no "APPROVED FOR HQ" line and this file does not go to the Chief Writer or the Chief Subject Expert yet (gates.md: HQ chiefs return anything without it). Checklist A as it stands: form used with honest open issues (yes); manuscript and beat sheet (yes, beat sheet written after v2, which I note); v0 saved and ai-log updated with kept-lines list (yes, at manuscript/ not drafts/); disclosure note updated to AI-generated text under Mr P's 15 Dec policy (yes); grep list with decisions (yes); sentence-length output with target (yes); read-aloud record (no: carried to Mr P's list, as the settled rule allows); Discover numbers matched to G1 (yes, by script). Next step: the coordinator runs ChatGPT task 4 (and 1, 2); the Writer checks the result and submits G3-submission-v2.md. This is the first return, so a second return would escalate.
