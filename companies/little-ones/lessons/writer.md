# Lessons: lantern-little-ones-writer

## 2026-12-13 Big Love, Little One, manuscript v1 (G3) from a ChatGPT v0
- Worked: writing a beat sheet from v0, then closing it and drafting from the beats. Only 4 v0 lines survived word for word. Calling to the baby animal ("Little joey, little joey, where do you ride?") gave the lane's call-and-response that v0's third-person questions lacked. Giving each spread one fresh, true, book-only detail (Auntie and Grandma elephants, the parent who waddles too) passed the swap test where v0's "splish, splash" did not. Running the 2.6 grep on the story lines only (lines starting `>`) keeps art notes out of the count.
- Returned / went wrong: no reviewer changes yet. My first word count (231) was a hand estimate and wrong; `wc -w` gave 252. v0 kept "Can you float?" although the Head of Ops' G0 note had already ruled it out: ChatGPT only knows what the prompt gives it. I cannot do the human read-aloud the lane asks for.
- Next time: count words with a tool, never by hand. Check every G0/G1 condition against v0 before mining it. Add any new fact v1 brings in (here: elephant aunts, rumbles, male swan) to the G1 Researcher's list straight away. Put "a person reads it aloud" in open issues from the start, and ask the Head of Ops who will do it.

### 2026-12-13 G3 RETURNED by Subject Expert (copied per gate-submission skill; full review: titles/big-love-little-one/reviews/G3-subject-expert-v1.md)
1. 8-9: "who stays close?" -> "who keeps you close?" (kept v0 line no longer answered the question).
2. 14-15: singular "Little cygnet, little cygnet ... Papa does." to match the refrain.
3. 10-11: "Can you lie on your back?" not "lie back".
4. 12-13: "Can you hold on tight to me?" (safety in the words).
5. 20-21: replace the arms-wide measuring device (Guess How Much I Love You echo; "wider still").
6. 18-19: "I keep you close." if 5 makes the hug the high point.
7. 22-23: replace "All done now. / Into bed you go." (swap test).
8. Art notes: toddler vignettes on every action spread, actions on floor not bed, rumble note. Fix refrain count (10, not 11) and add "Holding on to Mama." to kept lines.
- Next time (reviewer's note): when a kept v0 line moves under a new question, read the pair aloud to check it still answers; run the swap test on every line of the last two spreads.

## 2026-12-13 Big Love, Little One, manuscript v2 (G3 resubmission)
- Worked: making a change-log table with one row per numbered change before editing, then ticking each off. Reading the fact check before applying change 2 meant the swan line went straight to the fallback ("Mama does.") instead of a second round. Re-counting each spread with a tool (awk on `>` lines) caught my own hand-count errors again (I wrote 249 and 21; the tool said 250 and 22).
- Returned / went wrong: G3 v1 RETURNED with 8 changes (listed in the entry above). The root causes were: a kept v0 line moved under a new question, a plural that broke the singular refrain, an adult phrase ("lie back"), safety carried only by the art, a famous comparable's device (arms-wide measuring), and two stock bedtime lines on the most important spread. Also: putting the 2.6 banned-word list in my own check notes makes the whole-file grep hit itself.
- Next time: before G3, for every action prompt ask "is it safe heard without the picture?"; swap-test every line of the last two spreads; check the high point against the top 5 comparables' central devices; check refrain agreement (singular/plural) on every spread; count words per spread with a tool after every edit. When a fact fix swaps a parent, check the Mama/Papa balance across the book and flag it.

## 2026-12-15 Big Love, Little One: manuscript v3 and the ChatGPT read-aloud critique (done by Claude Duet acting as Writer)
- Worked: asking ChatGPT for a critique only (no rewrite), then checking each point against the text by script; one claim was wrong (14-15 pattern), one already fixed, one useful (seated grown-up).
- Returned / went wrong: the v2 ai-log missed 'I do.', a kept v0 line and a near-keep; tracing each line back to v0 line numbers found them.
- Next time: when a reviewer suggests a line, grep v0 for it before crediting it, and keep v0 line numbers in the ai-log.

## 2026-12-16 Title pipeline v1 (50+ titles)
- Worked: Titling books 1-3 and leaving later books as premises kept the list honest and quick.
- Returned / went wrong: Several first titles clashed with existing books once searched.
- Next time: Search each working title before it goes in the table, not after.
