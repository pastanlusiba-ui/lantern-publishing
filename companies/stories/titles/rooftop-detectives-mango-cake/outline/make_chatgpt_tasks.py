import re, sys
T = "/home/claude/lantern-publishing/companies/stories/titles/rooftop-detectives-mango-cake/"
outline = open(T + "outline/outline-v1.md").read()
beats_sec = outline.split("## 5. Chapter beats")[1].split("## 6.")[0]
beats = {}
for m in re.finditer(r"\*\*Ch(\d+) ([^*]+)\.\*\* (.+)", beats_sec):
    beats[int(m.group(1))] = (m.group(2), m.group(3).strip())
clue = re.search(r"\*\*Clue page: Can You Solve It Before Zee\?\*\* (.+)", beats_sec).group(1)
targets = {1:2700,2:2400,3:2500,4:2300,5:2200,6:2200,7:2200,8:2300,9:2300,10:2200,11:2300,12:2100,13:2200}

BIBLE = """SERIES BIBLE (keep every fact)
Book: The Rooftop Detectives: The Case of the Missing Mango Cake. Middle-grade mystery for ages 8-12, about 30,000 words in 13 chapters. Published in UK spelling.
Place: Jacaranda Court, an older six-storey block of 42 flats (seven a floor) in Kilimani, Nairobi, Kenya, turning 50 this weekend. It is a Friday and Saturday in late August, the school holidays: cool, often cloudy, people in cardigans; the jacaranda tree is green with no flowers in August. A gatehouse at the compound gate holds Mr Kamau's desk and the visitor book; it faces the gate and cannot see the building's lift lobby. A courtyard with parked cars, a rubbish store and a tall old jacaranda whose leafy top is level with the roof. Ground-floor lift lobby: a small key box and a clipboard sign-out sheet headed "ROOF KEY: Name / Flat / Out / In" (residents use the roof for washing lines; everyone else writes a full name and flat number, e.g. "Wambui 5A"). The lift sighs, thinks about it and sometimes comes; it often stops on the fourth floor for nobody. The lift's top button, R, goes to a small top landing; six steps lead up to the roof door, which is kept locked and has a small window in it. Stairs run from the ground to that landing. The roof: a low cream wall round the edge, washing lines, three big round black water tanks with white pipes down their sides, and a small concrete tank shed with a bolt (no lock). Only from the roof can you see the jacaranda's top beside a tank.
People:
- Zawadi "Zee" Mwangi, 11 and three-quarters, the narrator. Lives in Flat 6B (top floor) with her grandmother Cucu; her dad (Cucu's son) is away in Mombasa for work this week. Keeps a green notebook with a rubber band round it titled THE RULES OF DETECTING; adds one numbered Rule after each mistake. Precise, formal, over-prepared, too quick to accuse. Box braids tied back in one ponytail, pencil behind her ear.
- Tom Mwangi-Hart, 10, Zee's cousin from Birmingham, England, on his first visit to Kenya. His mum is Auntie Wanjiru (Zee's dad's sister), who is staying too but is mostly out seeing old friends. Carries a toy dinosaur called Dennis. Chatty, British words ("Mum", "brilliant", "rubbish"), always hungry, notices things locals stop seeing. Zee's Provisional Assistant Detective.
- Cucu, their grandmother. Wears two cardigans (brown over blue). Few words, dry, final. The only adult who takes the children onto the roof.
- Mrs Achieng', Flat 3A, who baked the mango cake for the 50th party. Chicken apron. Says "Eh!" Proud, warm, generous with leftovers.
- Mr Odhiambo, Flat 5C, her bake-off rival. Jumper, precise, competitive, secretly kind.
- Kevin Mutua, 14, Flat 2B, who makes food videos as "FoodieKev". Ring light on a small tripod with a clip-on battery that comes off easily. White trainers with red laces. Starts every video "What's up, food people? Welcome back to my kitchen," wherever he is. Influencer patter that cracks when he is scared. His mum helps run the channel and checks his posts; she works evening shifts.
- Mr Kamau, the block's security guard at the gate. Courteous, observant, writes times clearly in the visitor book, wears a ring of keys on his belt including his own master key, so he never uses the roof-key sheet. Always "Mr Kamau" in the narration. Never a suspect for long, never a joke.
- Residents: Beatrice (4th floor; brings chairs; the chat comedian), Mrs Wambui (5A; chairs; a bake-off judge), Mr Patel (4A; retired engineer; chat pedant; a bake-off judge), Mama Njeri (2A; first to blame the monkeys).
- Monkeys: vervet monkeys from the big trees, with black faces ringed with white, grey-olive fur and long black-tipped tails. In the story they are just "the monkeys". Never fed, chased or harmed. Adults keep food inside and windows shut because of them.

VOICE AND STYLE RULES
- First person, past tense, Zee narrating. UK spelling. Curly single quotation marks for dialogue (‘like this’), double inside single.
- Sentences between 4 and 25 words, averaging 10-12. Use the build-and-drop: two or three longer, careful sentences, then a short flat one that lands the joke.
- Zee is precise and over-prepared; the humour comes from the gap between her seriousness and what happens. Up to three bracketed asides from Zee per chapter (for example about the lift).
- Dialogue tags: "said" and "asked" almost always. At most one em dash in the whole chapter.
- End the chapter on a clue, a question, an interruption or a line of dialogue. Never end on a reflection, a feeling or a lesson.
- Zee never states a lesson or summarises her feelings. She writes a new numbered Rule after a mistake, shown as a short notebook line.
- Residents' chat messages appear as short lines set apart from the prose: name, colon, message in capitals for adults; emojis described in words in brackets; no app names.
- Swahili only where people would really use it (Cucu, karibu, asante, sawa, pole, keki for cake, embe for mango), not in italics and never translated in the same sentence. No Sheng except, at most, one "poa" from Kevin.
- No real brands, shops, apps or websites. No tourist-guide descriptions of Nairobi: describe only what Zee would notice, in one sentence at most.
- Show feelings through action and dialogue. Every child and adult is treated with respect. The joke is on Zee or Tom, never on Kenya, never on Mr Kamau.
- Avoid these words and phrases completely: suddenly, little did, couldn't help but, heart swelled/sank, smile spread across, eyes sparkled/twinkled/widened, journey, adventure, quest, embark, vibrant, bustling, nestled, tapestry, testament, symphony, kaleidoscope, magic, whimsical, cherish, truly, unique, newfound, a sense of, filled with, realised that, learned that, from that day, emotions.
SAFETY RULES
- The children go on the roof only with Cucu, in daylight, and stay in the middle, away from the edge wall.
- They never go into a neighbour's flat without an adult's permission; shared corridors and landings are fine.
- Adults handle hot ovens. Nobody eats the cake that was in the shed.
- Kevin is never humiliated. Mr Kamau keeps his full dignity. The monkeys are never harmed or fed."""

SUMMARY = {
1: "Chapter 1, The Rules of Detecting (Friday morning). Zee introduces herself, her notebook and Rule 1 (Observe before you touch, after the cardigan-cupboard case). Tom and Auntie Wanjiru arrive; Mr Kamau writes them in the visitor book with times and car registration, and Zee notices the master key on his belt. The lobby key box and roof-key sheet are explained; the roof is adults-only. Monkeys sit on the compound wall (Tom: ‘Can I give it a biscuit?’ Cucu: ‘No.’). In the corridor Kevin films a mandazi with his ring light, starting ‘What's up, food people? Welcome back to my kitchen’ even though he is in a corridor; he shows them the clip-on battery; his white trainers have red laces. Tom becomes Provisional Assistant Detective. The residents' chat argues about the party and the homemade-cakes rule; Mr Odhiambo insists the bake-off be ‘fair’. Mrs Achieng' calls the children down to Flat 3A.",
2: "Chapter 2, The Cake (Friday midday to evening). Mrs Achieng' reveals the three-layer mango cake for the 50th, with a mango flower on top; she will pipe little white icing flowers round the base ‘this evening’. Kevin films it in her kitchen with permission and asks to take it somewhere with golden light ‘just after six’; she refuses: the cake stays here. Rule 2. Mr Odhiambo inspects it and says to keep it cool. Decorating in the courtyard; Mr Kamau explains the monkeys. At about six Zee and Tom deliver chairs to 3A and watch Mrs Achieng' pipe the white flowers; they leave by lift at 6.02. At 6.45 Kevin posts a new clip: a perfect cake in deep yellow light, a low cream wall, a leafy treetop and the curved black side of a tank with a white pipe behind it, and white flowers round the base, opening ‘Welcome back to my kitchen’. Zee notices only the three layers. Tom asks how Kevin got it ‘so yellow’.",
3: "Chapter 3, Gone (Friday 7.00 to 7.40pm). At 7.00 Mrs Achieng' posts MY CAKE IS GONE. The chat shows her 6.03 message (going up to Mrs Wambui for chairs, back in 5 min). She left the door pulled shut but unlocked, came back at about 6.22, found the stand and cake gone, and spent half an hour checking fridges and neighbours. Panic in the chat; Mama Njeri blames the monkeys; Cucu tells everyone to stop sending banana messages. At 7.08 Kevin writes that he has been editing in his room all evening. Mrs Wambui says nobody answered at Mr Odhiambo's door at about half past six. At 7.20 Mr Odhiambo turns up with a bag of sugar and asks if the cake was definitely there. Zee examines the kitchen: the window latch is fastened from inside. Rule 3.",
}
for n in range(4, 14):
    title, b = beats[n]
    SUMMARY[n] = f"Chapter {n}, {title}. " + b

def story_so_far(n):
    lines = [clean(SUMMARY[i]) for i in range(1, n)]
    return "STORY SO FAR (everything the reader already knows; do not contradict it)\n" + "\n".join("- " + l for l in lines)

SOLUTION = re.sub(r"\(ch(\d+)\)", r"(chapter \1)", outline.split("## 2. What really happened (the solution)")[1].split("## 3.")[0].strip())
def clean(b):
    b = b.replace("(plants C8 without comment)", "(nobody comments on this view)")
    b = b.replace("He tells it all (section 2)", "He tells it all (as in WHAT REALLY HAPPENED below)")
    b = b.replace("(see section 6)", "")
    b = re.sub(r"\(ch(\d+)\)", r"(chapter \1)", b)
    return b
def chapter_task(n):
    title, b = beats[n]
    b = clean(b)
    sol = ("\n\nWHAT REALLY HAPPENED (the solution; Zee and the reader learn it in chapters 10-11; nothing here may contradict it)\n" + SOLUTION) if n >= 10 else ""
    return f"""## Task {n-3 if n<=10 else n-2}: Chapter {n}, {title} (target {targets[n]:,} words)

Copy everything between the lines into ChatGPT.

---
You are drafting one chapter of a middle-grade mystery novel. Read the bible, the rules and the story so far, then write Chapter {n} only.

{BIBLE}

{story_so_far(n)}{sol}

CHAPTER {n} TO WRITE: {title}
Beats, in order (keep every clue and event exactly as given; you may add small scenes, jokes and dialogue between them, but no new clues, suspects or solutions):
{b}

Word target: {targets[n]:,} words (within 10 per cent). Start with the heading "Chapter {n}: {title}". The chapter's new Rule appears as a short notebook line near the end, before the final hook line. The last line must be the hook given in the beats.

Return only the chapter text. No notes, no summary, no questions.
---
"""

TASK0 = f"""## Task 0: Revise chapters 1-3 (targets 2,700 / 2,400 / 2,500 words)

Paste the prompt, then paste the full text of `drafts/v0-chatgpt.md` (the current chapters 1-3) where marked.

---
You are revising the first three chapters of a middle-grade mystery novel so that they fit the rules below and set up the mystery fairly. Keep the scenes, jokes and lines that already work. Rewrite the rest.

{BIBLE}

WHAT THE REVISED CHAPTERS MUST CONTAIN (after the changes below)
{chr(10).join('- ' + SUMMARY[i] for i in (1,2,3))}

CHANGES TO MAKE
1. Zee and Cucu live on the 6th floor, Flat 6B, the top floor. Mrs Achieng' lives in 3A, so at the end of chapter 1 her message should say "COME DOWNSTAIRS", not upstairs.
2. Mangoes: it is August, out of season in Kenya. Mrs Achieng' made the filling from mango pulp she froze in February and hunted down the last fresh mangoes she could find. Say this once, lightly.
3. The jacaranda is green in August (no purple flowers). Do not say it is always sunny: August in Nairobi is cool and often cloudy.
4. Chapter 3 timeline: Mrs Achieng' leaves at 6.03 (show her chat message "back in 5 min"), pulls the door shut without locking it, comes back at about 6.22, searches fridges and neighbours for half an hour, and posts at 7.00. Kevin filmed the cake in her kitchen this morning, not "this afternoon".
5. Cut the scene where Zee and Tom pass Kevin in the corridor at about six, cut his unanswered phone calls, and cut anyone asking "Has anyone seen Kevin?". Zee and Tom must not see Kevin between his morning filming and 7.00.
6. End chapter 2 on Tom asking how Kevin made the video look "so yellow". The 6.45 video must show, plainly: deep yellow light, a low cream wall, the leafy top of a tall tree, the curved black side of a tank with a white pipe, and the little white icing flowers round the base. Zee notices only the three layers; nobody comments on the background.
7. In chapter 1, Kevin's corridor clip opens "What's up, food people? Welcome back to my kitchen" though he is in the corridor (Tom points this out), he shows the clip-on battery, and his white trainers with red laces are noticed.
8. In chapter 1, show the lobby key box and the roof-key sign-out sheet, and Mr Kamau's own key ring with a master key on his belt.
9. In chapter 3's chat: Kevin writes at 7.08 that he has been editing in his room all evening; Mrs Wambui says nobody answered at Mr Odhiambo's door at about half past six.
10. Rhythm: sentences of 4 to 25 words, average 10 to 12 (the current draft averages 5 to 6, with too many one-line paragraphs). Join short lines into fuller paragraphs; split every sentence over 25 words.
11. Give Zee one or two bracketed asides per chapter (one about the lift). Give Tom one sharp observation per chapter, not only food jokes (keep two food jokes in the whole of chapters 1-3).
12. Dad is away in Mombasa for work; Cucu is in charge; Tom's mum is Auntie Wanjiru, Dad's sister.
13. Use Sawa, Pole and Karibu once or twice where natural. No Sheng in these chapters.
14. Kevin's mum helps run his channel and checks his posts; mention once.
15. Narration calls him "Mr Kamau", never "the askari". Chat names: "Beatrice 4th Flr", "Mama Njeri", "Mr Patel", "Mrs Wambui", "Cucu". Mr Patel is a retired engineer; no jokes about shops or accents.
16. Curly single quotation marks throughout. At most one em dash per chapter. No real brands or apps.

Word targets: chapter 1 about 2,700, chapter 2 about 2,400, chapter 3 about 2,500.

Return only the three revised chapters, each starting "Chapter N: Title" (Chapter 1: The Rules of Detecting, Chapter 2: The Cake, Chapter 3: Gone). No notes.

[PASTE THE FULL TEXT OF drafts/v0-chatgpt.md HERE]
---
"""

CLUE = f"""## Task 8: The clue page, "Can You Solve It Before Zee?" (target 250 words; goes between chapters 10 and 11)

Copy everything between the lines into ChatGPT.

---
Write one page of a middle-grade mystery novel: Zee's notebook page headed CAN YOU SOLVE IT BEFORE ZEE? It sits after chapter 10 (the squashed cake has just been found in the tank shed on the roof, and Kevin has appeared) and before the confession.

{BIBLE}

{story_so_far(11)}

WHAT THE PAGE CONTAINS: {clean(clue)}
List these, as short numbered notebook lines in Zee's precise voice, with no conclusions and no names joined to clues: the visitor book shows no outsiders; the R button had yellow icing on it; the roof-key sheet says only "K. Out 5.50. In 6.20."; someone in white trainers with red laces carried a round light up towards the roof at about 5.50; Mrs Achieng' posted at 6.03 that she would be back in five minutes; the white icing flowers were piped at about six; the 6.45 video shows the white flowers, deep yellow light, a treetop and a black tank with a white pipe; the view through the roof-door window and from the roof matches the video; a clip-on ring-light battery was under the handrail on the top landing; a message at 7.08 said "editing in my room all evening"; Mr Odhiambo's receipt says 6.12pm; Mr Kamau has his own master key and was at the gate. End with: "Turn the page when you have decided."

Word target: 250. Return only the page text.
---
"""

head = """# ChatGPT tasks: The Rooftop Detectives: The Case of the Missing Mango Cake

Done by Claude Duet acting as lantern-stories-writer (prompts only; no chapter prose written by Claude). Date: 2026-12-16. Generated from `outline/outline-v1.md` (approved by the Subject Expert in `reviews/outline-subject-expert-review.md`) so the beats are word for word the outline's.

How to run (coordinator): run Task 0 first and save the result as `manuscript/ch1-3-v2.md`. Then run Tasks 1-11 in order (Task 8 is the clue page), one per fresh chat or in one chat, and save each result as `manuscript/chNN-v1.md` (clue page as `manuscript/clue-page-v1.md`). Each prompt carries the whole bible, so each can be pasted on its own. Log each run in `ai-log.md`. When all are in, the Writer assembles the full draft for G3 (blacklist grep and sentence-shape script from voice lanes 2.6, then the Subject Expert check).

| Task | What | Target words |
|---|---|---|
| 0 | Revise chapters 1-3 | 7,600 |
"""
order = [(n, chapter_task(n)) for n in range(4, 11)]
rows = "".join(f"| {n-3} | Chapter {n}, {beats[n][0]} | {targets[n]:,} |\n" for n in range(4, 11))
rows += "| 8 | Clue page | 250 |\n"
rows += "".join(f"| {n-2} | Chapter {n}, {beats[n][0]} | {targets[n]:,} |\n" for n in range(11, 14))
rows += "| | **Total** | **30,150** |\n\n"
body = TASK0 + "\n" + "\n".join(t for _, t in order) + "\n" + CLUE
for n in range(11, 14):
    body += "\n" + chapter_task(n)
open(T + "chatgpt-tasks.md", "w").write(head + rows + body)
print("ok")
