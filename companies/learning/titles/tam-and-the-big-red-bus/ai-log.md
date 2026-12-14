# AI log: Tam and the Big Red Bus

Per `hq/policies/ai-and-rights.md`. One line per tool use or human change. Newest at the bottom.

| Date | Part | Tool / who | What it produced | What a person changed |
|---|---|---|---|---|
| 2026-12-13 | Concept sample lines (story 1, story 6 opening) | lantern-learning-subject-expert (AI agent) | Sample text in `concept.md` and `tools/samples/` | Not yet reviewed by a person |
| 2026-12-13 | Manuscript v1, all six stories, art notes, "Read it again" pages, sound chart text (`manuscript/`) | lantern-learning-writer (AI agent, Claude) | All story text, written directly from the concept outline and a beat sheet. Checked with `tools/decodable_check.py` (all six PASS). | Not yet reviewed by a person |
| 2026-12-13 | Manuscript v2 (`manuscript/manuscript-v2.md`, `story1.txt`-`story6.txt`): all 11 required changes and optional 1, 2, 3, 5 from `reviews/G3-subject-expert-v1.md` (an AI review by lantern-learning-subject-expert) | lantern-learning-writer (AI agent, Claude) | New or changed lines: "Dad is mad!" (s1), "Is it a dog?" (s2), "Ken pops Peg into his cap." (s6, the Subject Expert's wording, used as given), line splits and moves in s1, s4, s5, s6; art-note and grown-up text fixes. Checker re-run: all six PASS; word lists and chart PASS. | Not yet reviewed by a person (the review that drove these changes is AI, not a human edit; the disclosure line stands as drafted) |
| 2026-12-13 | G4 art package in words: `art/character-sheets.md`, `art/storyboard.md`, `art/art-briefs.md`, `art/references.md` | lantern-learning-illustrator (AI agent, Claude) | Written character specs, storyboard, art briefs and reference list. **No images generated, no app opened** (PhotoCraft 0.24.6 / VectorCraft 0.25.3 pinned but not used). Web search used for references only; nothing traced or fed to a tool. | Not yet reviewed by a person |

## ChatGPT
No ChatGPT (or other outside model) was used for this book. There is no `drafts/v0-chatgpt.md`: the Learning voice lane (4.7) says a v0 would break the sound sets, so the Writer wrote v1 without one.

## Kept lines from earlier text
From the Subject Expert's concept sample (also AI-agent text), these survive word for word into v1:
- Story 1: "Tam naps." "Dad taps a pan." "Tap! Tap! Tap!" "Tam is mad." "Dad sits." "Dad naps." (The story structure follows the concept outline.)
- Story 6: "Nan gets on." "Tam gets on." "Peg the hen gets on!" "Peg hops up." "Peg hops on to Ken." "Ken is not mad." "No, Peg! Get off the bus!" (shortened from the sample).
At this phonics stage many short lines are bound to coincide; the voice lane names "Nan gets on. Tam gets on. Peg the hen gets on!" as the model device.

## Draft KDP disclosure line (for the Head of Operations; Mr P decides)
"Text: AI-generated (written by an AI writing agent and checked by a phonics script), then reviewed and edited by [person, role] before publication."
As things stand no person has written or edited the text, so under KDP's rules the text must be disclosed as AI-generated. KDP says text stays AI-generated even if a person substantially edits it afterwards; only a text a person writes afresh (with AI as a helper) avoids disclosure. That is Mr P's call. Art disclosure is not yet decided (G0 open issue 5).
