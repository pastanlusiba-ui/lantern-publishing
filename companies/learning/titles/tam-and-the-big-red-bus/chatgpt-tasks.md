# ChatGPT tasks: Tam and the Big Red Bus

(done by Claude Duet acting as lantern-learning-head-of-operations, 2026-12-16)

For the coordinator, in Mr P's Chrome, in one ChatGPT chat for this book only ("Tam and the Big Red Bus - Acacia Lantern"). ChatGPT is not yet vetted by the CSO or Chief IT Officer (security.md rule 5): open item, carried, not blocking. Paste nothing from other books into this chat.

| # | Task | Why | Blocks | Save answers as |
|---|---|---|---|---|
| 1 | Art: run `art/prompts/chatgpt-image-prompts.md` in order, STYLE first, then the model sheets, the face test, the head-swap test and the style frame SF-45. Stop there for Mr P's look before the cover and pages | G4 v2 is held until these images exist (HQ-2, HQ-6) | G4 v2 to HQ, then all G5 art | `art/images/<prompt id>-v1.png` (e.g. `art/images/MS-TAM-v1.png`), one ai-log row each with the pixel size it came at |
| 2 | Art, after Mr P approves task 1: COVER-FRONT, COVER-BACK-SPOT, then P01 to P48 and the spots, in file order | Page art for G5 | G5 | same naming |

**No prose tasks.** The manuscript passed G3 v3 with no rewrite needed. The decodable story text in `manuscript/story1-6.txt` must never be changed by ChatGPT: any change goes back through the Writer and `tools/decodable_check.py`.

**Rules for both tasks**
- Paste each prompt exactly as written (the text inside each `text` block). Do not add words.
- If an image has any letter, number or sign in it, or a hen with the wrong number of legs or toes, or a yellow comb, ask once: "Same image, but remove all letters and signs" (or fix the hen), then log both tries.
- If ChatGPT refuses or changes the style, start the STYLE message again in the same chat before the next prompt.
- Do not upload any reference photo or any other book's art to ChatGPT.
