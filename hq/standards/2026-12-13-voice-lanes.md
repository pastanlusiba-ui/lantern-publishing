# Voice lanes for the first eight books

Owner: Group Chief Writer. Date: 2026-12-13. Status: group standard, in force from today for every G3 manuscript in the first-book sprint.
Applies to: Little Ones, Picture Books, Heart, Comics, Play, Discover, Learning, Stories. Faith A06 is out of scope (text exists; Mr P approves it).
Read with: `hq/policies/voice-and-messaging.md` (tone), `hq/policies/child-safety.md` (G3 checks), `hq/policies/ai-and-rights.md` (disclosure), each title's `concept.md`.

## Why this exists

Mr P's brief (13 Dec): draft the books now, avoid monotonous AI output, and every employee does their real job.
The v0 of each manuscript comes from ChatGPT. Left alone, eight v0s will sound like one book: same sentence length, same warm adjectives, same lesson in the last line.
This standard gives each book a **lane**: a voice it must stay inside and that no other first book uses. The company Writer rewrites v0 into that lane. The Subject Expert and Head of Operations check it at G3 with section 4.

## Contents
1. How to use v0 (the rewrite rule)
2. The AI-prose blacklist and the find-and-check method
3. Spelling: one standard per edition
4. The eight voice lanes
5. G3 checklist for the company Subject Expert and Head of Operations

---

## 1. How to use v0 (the rewrite rule)

1. **Log it.** Save the ChatGPT v0 as `companies/<slug>/titles/<title-slug>/drafts/v0-chatgpt.md` and log it in `ai-log.md` (tool, date, prompt summary). Text that started as ChatGPT output counts as AI-generated for KDP even after heavy editing (`ai-and-rights.md`), so disclosure applies. See the note at the end of this section.
2. **Mine it, don't polish it.** Read v0 once for structure: beats, page breaks, any good image. Write those beats as a one-line-per-spread beat sheet. Then **close v0** and write v1 from the beat sheet in the lane voice. Editing v0 line by line keeps its rhythm, and the rhythm is the tell.
3. **Keep a "kept lines" list.** If a v0 line survives word for word into v1, list it in `ai-log.md`. Find them by an exact sentence match of the final story text against v0 (by script, not by memory: all three first-book logs missed some). Lines that match only because both copy the concept or the prompt are not counted; say which those are. Count per spread as well as in total: three kept sentences on one spread mean that spread was not rewritten, even if the book average is fine. More than about one kept line per spread (or per 500 words in Stories) means it was not rewritten. Rewrite again.
4. **Run section 2** on v1 before anyone else sees it.
5. **Read it aloud** (section 2, step 3) and fix every stumble.

Note for Little Ones and Discover: both concepts planned a person-written, AI-assisted text with no KDP text disclosure. A ChatGPT v0 changes that. Those Heads of Operations must update the AI-use plan and `ai-log.md` and tell the Group Head of Operations. Using ChatGPT as an outside tool also needs the Chief Security Officer's vetting under `security.md` if that has not happened; I have raised both points in my report.

---

## 2. The AI-prose blacklist

These are tells: patterns that make a children's book read as machine-made or as greeting-card copy. A tell is not always banned (a lane may allow one on purpose, and says so). If it is not allowed by the lane, cut it or rewrite it.

### 2.1 Endings and morals
| Tell | Example | Fix |
|---|---|---|
| Moral stated at the end | "And Hippo learned that sharing the river is the best thing of all." | End on an image, a joke, or a line of dialogue. The reader works out the meaning. |
| Ending on a lesson line | "Because being brave means trying, even when you're scared." | Cut the last sentence. Usually the one before it is the real ending. |
| "From that day on..." / "...ever after" summary | "From that day on, Kinyo was never afraid again." | Show one small changed action instead. |
| Narrator says what the story meant | "It was a day they would never forget." | Delete. |
| "Together" as the final beat | "Together, they could do anything." | Give them one specific thing they do together. |

### 2.2 Feelings
| Tell | Example | Fix |
|---|---|---|
| "And that's okay" / "It's okay to feel..." | "Sometimes we feel worried, and that's okay." | Show an adult staying calm and doing something. No reassurance slogans. |
| Therapy-speak in a character's mouth | "Your feelings are valid." "Let's process this big emotion." | Characters talk like people of their age and place. Grandpa says "Your tummy looks busy." |
| Named emotion plus explanation | "Sami felt anxious because the play was tomorrow." | Body and action: "Sami's hands would not keep still." |
| "Heart swelled / soared / filled with" | "Her heart swelled with pride." | Cut, or use a physical action the picture can show. |
| "A smile spread across her face" | | "She grinned." Or let the art smile. |
| Eyes doing the work | "His eyes sparkled / twinkled / widened with wonder." | Cut. |
| "Couldn't help but..." | "She couldn't help but giggle." | "She giggled." |
| "Filled with joy / wonder / a sense of" | | Name the thing that happened instead. |

### 2.3 Stock phrases and AI vocabulary
- "In a world where..." / "Once upon a time, in a land far away" as a default opener. ("Once upon a time" is fine only where a lane chooses the folk-tale register; none of the eight does.)
- "Little did she know..."
- "Magical", "magic of", "enchanted", "whimsical", "wondrous", "marvellous/marvelous" as filler praise.
- "Journey", "adventure awaits", "embark", "quest" for ordinary events. (A bus ride is a bus ride.)
- "Vibrant", "bustling", "nestled", "tapestry", "testament", "symphony of", "kaleidoscope of", "a dance of".
- "Cherish", "treasure" (as a verb), "special", "unique", "truly", "the most important thing".
- "Suddenly" more than once per book. "As the sun set / rose" as a scene opener more than once.
- "Newfound", "with renewed", "a sense of belonging".
- "Realised/realized that..." and "learned that..." followed by a lesson.

### 2.4 Shape and rhythm
| Tell | How to spot it | Fix |
|---|---|---|
| Every sentence the same length | Sentence-length check (2.5) shows a low spread. | Mix: one long, two short, one very short. Lanes give targets. |
| Tidy triplets | "Kind, brave and true." Three items, three clauses, three examples, again and again. | Use two, or four, or one. Keep a triplet only where it builds to a surprise (the rule of surprise: two normal, third odd). |
| Adjective stacks | "The soft, warm, gentle water." | One exact noun or verb beats three adjectives. Maximum one adjective before a noun, except where the lane allows a deliberate stack for comedy. |
| Sing-song forced rhyme with padded words | "On Papa's warm feet, a snug little fit!" (the line exists to rhyme). | Rhyme only if the rhyme word is the word you would use anyway. Otherwise use repetition or a refrain. |
| Tum-ti-tum metre with wrong stresses | Read aloud: you have to say "a-DVEN-ture" wrong to make the beat. | Re-stress or go to prose. |
| Em dash overuse | More than one per spread or page. | Default: none. Use a full stop, a comma or an ellipsis (ellipses are for page-turns). Stories may use one per chapter for interrupted speech. |
| Exclamation marks on every line | | Maximum one per spread or page, outside sound effects and dialogue shouts. |
| Every paragraph opens the same way | "Hippo...", "Hippo...", "Hippo..." or "Then...", "Then..." | Vary openers unless it is a deliberate refrain. |
| Mirror sentences ("It wasn't X. It was Y.") | Once is a joke. Three times is a tic. | Maximum once per book. |

### 2.5 Names and generic content
- **Generic names:** Lily, Max, Mia, Leo, Luna, Ollie, Sam, Timmy, Zoe; alliterative animal names (Gerry the Giraffe, Benny the Bunny); title-names (Professor Hoot, Mr Wise Owl, Sparkle). Our first books already have specific names; keep them and do not let v0 rename anyone.
- **Generic places:** "a small village", "a magical forest", "a faraway land". Every lane below names its real setting or its unnamed-but-specific one.
- **Generic sensory detail:** "the smell of fresh flowers", "birds singing". Replace with the species, the food, the sound from the concept (hadada ibis, sukuma wiki, a lift that sighs).
- **The swap test:** take a sentence and put it in another of the eight books. If it still fits, it is generic. Rewrite it so it could only belong to this book.

### 2.6 Find-and-check method (Writer runs it; Subject Expert repeats it at G3)

**Step 1. Grep for phrases.** From the repo root, on the draft file:
```
grep -n -i -E "that's okay|it's okay to|in a world|little did|heart (swelled|soared|filled|sank)|smile spread|spread across|eyes (sparkled|twinkled|widened|shone)|couldn't help but|magic|enchant|whimsical|wondrous|journey|adventure|embark|quest|vibrant|bustling|nestled|tapestry|testament|symphony|kaleidoscope|cherish|special|unique|truly|most important|newfound|renewed|sense of|filled with|realis|realiz|learned that|from that day|ever after|together,|valid|big feelings|emotions|suddenly|—" <draft.md>
```
Every hit needs a decision: cut, rewrite, or keep with a reason the lane allows. Paste the hit list and decisions into the G3 submission.

**Step 2. Count the shape.** Read-only, writes nothing:
```
python3 -I -c 'import re,sys,statistics as s; t=open(sys.argv[1]).read(); L=[len(x.split()) for x in re.split(r"[.!?]+[\"”’]*\s+",t) if x.strip()]; print(len(L),"sentences | mean",round(s.mean(L),1),"| stdev",round(s.pstdev(L),1),"| longest",max(L))' <draft.md>
```
Run it on story text only (strip headings and art notes first). Compare with the lane's targets. As a rule of thumb for prose lanes, a stdev under a third of the mean means the rhythm is flat. Little Ones and Learning are exempt: their sameness is deliberate.
Also count by hand: em dashes, exclamation marks, triplets ("X, Y and Z"), and adjectives before nouns. `grep -c "—"` and `grep -o "!" <file> | wc -l` help.

**Step 3. Read-aloud test.** Out loud, at the pace of a real reading (bedtime pace for picture books), with a timer:
- Mark every place you stumble, run out of breath, or have to stress a word wrongly. Rewrite each one.
- Mark every place you would naturally do a voice, pause or turn a page. If there are none on a spread, the spread is flat.
- Read only the **last line of every spread or chapter** in a row. If it sounds like a greeting card or a poster, rewrite those lines.
- Read only the **first word of every sentence** down a page. If it is the same word over and over without being a refrain, vary it.
- Record the time and who read it in the submission. A person reads the final text aloud before G3 approval where the concept says so (Picture Books, Heart, Comics, Stories).

---

## 3. Spelling: one standard per edition

**Rule.** Each edition uses one spelling standard, start to finish, including back matter, captions, speech bubbles and metadata. Never mix.
- **UK (Commonwealth) English**: British spelling with -ise endings (colour, realise, centre, grey, metre, Mum). This is the standard taught in Kenya, Tanzania, Nigeria, South Africa, the UK, Australia and India.
- **US English**: Merriam-Webster spelling (color, realize, center, gray, meter, Mom).
- **Edition-neutral**: wording chosen so no word has a UK/US split. Required where one text must serve every market and cannot be edited per market.

**How I decided.** A book whose story world is a named Commonwealth place, or whose narrator comes from one, uses UK (Commonwealth) English: the spelling should match the voice and the place. A book with no named place uses US English, because the US is the largest English-language market for these formats. Short texts are written edition-neutral wherever possible anyway, so the tiebreak rarely shows. Learning and Play must be fully neutral.

| Book | Standard | Why |
|---|---|---|
| Little Ones, *Big Love, Little One* | US English, written edition-neutral | No named home; about 230-260 words, so avoid split words entirely (no "colour", no "Mum/Mom"; Mama and Papa are neutral). |
| Picture Books, *Hippo Goes to Bed at Breakfast* | UK (Commonwealth) English | Set on the Mara River (Kenya-Tanzania), named in the back matter. Few split words in the story anyway. |
| Heart, *Worry Came Too* | US English | Unnamed city. Use US vocabulary too: "apartment" not "flat", "pajamas" (or "PJs"), and in back matter "doctor or nurse", not "health visitor". |
| Comics, *Kinyo and Haraka* | UK (Commonwealth) English | Nairobi-like garden, Swahili names and proverb. "Colour" is the book's key word, so decide once: colour. |
| Play, *Big Lantern Activity Book* | Edition-neutral; US as tiebreak | The concept already requires puzzle words with no split. Avoid "colour/color" in instructions ("Use your crayons", "Crayon page"); call the colouring pages "Calm pages". |
| Discover, *Our Solar System* | US English; metric first | No home place; space is a global school topic. Write "kilometers" with miles in brackets on first use per spread; Celsius with Fahrenheit in brackets. |
| Learning, *Tam and the Big Red Bus* | Edition-neutral (enforced) | Concept rule 6 and the checker: no UK/US splits, no "mum/mom", no bath-vowel words. |
| Stories, *Rooftop Detectives* | UK (Commonwealth) English | Narrator is Kenyan, set in Nairobi; Tom is from Birmingham. Kenyan readers will expect it, and Tom says "Mum". |

A US or UK edition of any title can be made later as a separate edition with its own check. That is a later decision for each Head of Operations, not part of the first books.

---

## 4. The eight voice lanes

**At a glance (no two books share a row):**

| Book | Stance and tense | Typical sentence | Main device | Humour |
|---|---|---|---|---|
| Little Ones | 2nd person, present; adult speaks to child | 3-7 words | Call-and-response question, 3-word refrain, action | Body comedy (waddle, hop) |
| Picture Books | 3rd person, past; deadpan narrator | 3-12 words, one long run per spread | Running gag refrain "Exactly." and a noise build | Deadpan, role reversal, noise |
| Heart | Close 3rd on Sami, past; quiet | 5-12 words, shorter when Fizz is loud | Typographic worry (Fizz's bubbles), a breathing refrain | Gentle, where-is-Fizz-now |
| Comics | Script: dialogue and captions, present | Balloons up to 15 words | Panel beat: setup, beat, punch; page-turn reveals | Character comedy, deadpan fact caption |
| Play | Imperative, 2nd person; Glim's hints | Instructions up to 12 words | Same verb for the same task; riddling hints | Light wordplay from Glim |
| Discover | 2nd person, present; curious explainer | 8-14 words average | Surprise hook, everyday comparison, "How do we know?" | Wow and absurd comparison |
| Learning | 3rd person, present; plain | 2-6 words | Decodable repetition with a turn on the last page | Slapstick and turnabout |
| Stories | 1st person (Zee), past; confident | 4-25 words, wide spread | Rules list, bracketed asides, chapter-end hooks | Character, irony, outsider questions |

### 4.1 Little Ones: *Big Love, Little One* (18 months to 3 years)

**Lane: the call-and-response lullaby.** An adult asks, the picture answers, the child joins in.

- **Stance and tense:** second person, present. The reader speaks to the child ("Little penguin, where do you sit?"). No narrator telling a story.
- **Rhythm and length:** 20-30 words per spread; about 230-260 words in all (amended 2026-12-13, see the change note at the end). The per-spread range governs; the total follows from it. A spread may fall outside 20-30, or a spread may drop the refrain, only as a **named exception** with a reason, written in the manuscript and accepted by the Subject Expert (for example, the high-point hug spread kept short so the action has room). Lines of 3-7 words, two strong beats per line. Every spread has the same skeleton (question, answer, refrain, action), but vary the **middle** of three or four spreads so the pattern breathes: one with a sound word, one with a count ("one, two, three hops"), one with a whisper.
- **Read-aloud devices:** the refrain "Big love, little one." is identical on every spread; never paraphrase it. The action prompt ("Can you waddle?") is the page-turn hook: the child does it, then the adult turns. Spread 18-19 is the rule of surprise: after seven animals, the question turns to the child.
- **Rhyme:** allowed, not required. Keep a rhyme only if both rhyme words are the words you would use in plain speech. "On Papa's warm feet, a snug little fit!" fails (padding). "Like a furry boat" passes because it is a real picture. Where a rhyme fails, use repetition instead ("Up on his feet. Up, up, up.").
- **Humour:** physical and shared: a waddle, a big yawn, the parent and child copying the animal. Nothing ironic.
- **Vocabulary:** first-words lists plus "joey" and "cygnet", which the pictures carry. One-syllable verbs a toddler can do. No abstract love words.
- **Dialogue:** none in quotation marks. The text is itself the adult's speech.
- **From oral tradition:** nursery action rhymes and finger-plays (body movement on the beat), and the call-and-response lullaby found across many cultures: a question sung, an answer given, a line repeated. The final spread works like the last verse of a lullaby: slower, softer, shorter lines.
- **Spelling:** US English, written edition-neutral.
- **Never:**
  1. Never use cosmic superlatives or measuring-love clichés ("more than all the stars", "to the moon and back", "bigger than the sky"). The concept rightly avoids "moon and back".
  2. Never pad a line to make it rhyme or scan.
  3. Never use abstract words a toddler cannot point at: cherish, adore, precious, forever, special.

### 4.2 Picture Books: *Hippo Goes to Bed at Breakfast* (3-7)

**Lane: the deadpan bedtime comedy.** A calm narrator, a noisy world, a hippo who is right.

- **Stance and tense:** third person, past tense. The narrator is dry and slightly understated and never comments on Hippo's feelings; Hippo's actions and her one-word replies do the work.
- **Rhythm and length:** 350-450 words. Mostly 3-12-word sentences. Each spread may have **one** longer, rolling sentence (the noise build, the river waking) followed by a very short one. Spreads 1-7 speed up; spreads 8-14 slow down, with longer lines and softer sounds, so the book winds down.
- **Read-aloud devices:**
  - The refrain is a three-line exchange, kept identical each time: "Shh! It's my bedtime." / "But it's morning!" / "Exactly." The joke grows because nothing changes.
  - Noise words in italics as live text, never drawn into art. Each noise appears first alone, then stacks on spread 7 (cumulative build).
  - Page-turn hooks: end the right-hand page on a held breath ("For one moment.", "...and stops."). The reveal is on the next spread.
  - Spread 11 is the rule of surprise: we expect the biggest honk, and she stops.
- **Humour:** deadpan understatement, role reversal (bedtime at breakfast), the noise stack, the tiptoeing hippo. The joke is the true fact.
- **Vocabulary:** concrete and exact: name the species (hadada ibis, weaver, vervet monkey). Up to two "delicious" big words per spread for read-aloud pleasure (enormous, tremendous); everything else plain.
- **Dialogue:** short, tagged with "said" or no tag. Animals speak in one line each. No speeches.
- **From oral tradition:** the cumulative tale (each new noise adds to the last, like "The House That Jack Built", public domain) and the goodnight litany: naming each creature in turn, slowing down.
- **Spelling:** UK (Commonwealth) English.
- **Never:**
  1. Never let Hippo, the narrator or any animal say what she learned. The kindness on spread 11-12 is shown by tiptoeing and whispering, nothing more.
  2. Never explain the joke ("Hippo was funny because hippos sleep in the day"). The back matter carries the facts.
  3. Never rhyme. The concept chose prose; keep it.

### 4.3 Heart: *Worry Came Too* (4-7)

**Lane: the quiet close-third.** We stay at Sami's height, in her body, and nobody gives a lecture.

- **Stance and tense:** close third person on Sami, past tense. We know what she feels from what her body and hands do and from what she says; the narrator does not name or explain her emotions.
- **Rhythm and length:** 650-750 words. Sentences 5-12 words, with real variety. When Fizz is loud, the lines get short and broken; when Sami breathes, they get longer and slower. Leave white space: some spreads should have 20 words or fewer.
- **Read-aloud devices:**
  - Fizz's speech bubbles change size with how loud the worry is. In the text, Fizz's lines are short questions starting "What if...". Size is set in layout, so mark it in the manuscript as `[Fizz: bigger]`.
  - The breathing refrain is the concrete action, kept identical each time: "Smell the flower. Blow out the candle." The reader and child can do it together.
  - Running gag: where is Fizz now? (shoe, snack bowl, mirror foam, pocket). Each spot is a page-turn reveal.
  - Small-step ladder on spread 9: Teddy, Grandpa, Mama. Three steps, each a little bigger, the third with a wobble and a giggle.
- **Humour:** gentle and domestic: Fizz turning up in odd places, Grandpa being a bit silly (he says hello to a worry as if it were a visitor). Never laugh at Sami.
- **Vocabulary:** everyday words a 5-year-old uses. "Worry" is the only feelings word that needs to appear often. No clinical words.
- **Dialogue:** Grandpa speaks like a grandfather, not a counsellor: short, warm, concrete, sometimes funny ("Your tummy looks busy." "Tell me."). He asks more than he tells. The key idea ("You can feel worried and be brave") may be said **once**, in his own words, and is never repeated by the narrator or at the end.
- **From oral tradition:** naming the creature. In many folk tales, knowing a thing's name takes away its power (the name-guessing tale of the Rumpelstiltskin type, public domain). Spread 6, where Sami names Fizz, uses that old shape: once named, Fizz goes quieter.
- **Spelling:** US English, US vocabulary (apartment, pajamas).
- **Never:**
  1. Never put therapy-speak in anyone's mouth: no "valid", "big feelings", "process", "it's okay to feel", "and that's okay".
  2. Never let the worry vanish or promise it will not come back.
  3. Never end on a lesson line. The current outline's last line ("Now Sami knows how to say hello.") leans that way: end on the image of Fizz asleep in her pocket, or on a line of dialogue.

### 4.4 Comics: *Kinyo and Haraka: The Big Hide* (6-8)

**Lane: the double act.** Two voices that could never be swapped, and a caption that plays the straight man.

- **Stance and tense:** comic script. Panel descriptions in present tense for the Illustrator; story told through dialogue, sound effects and a few captions. No narrator voice beyond the captions.
- **Rhythm and length:** 1,600-2,000 words. At most 2 balloons per panel and 15 words per balloon; most balloons 3-8 words. Every page has a beat shape: setup, beat (often a silent panel), punch.
- **Read-aloud devices (for independent readers):**
  - **Page-turn reveals:** the setup on a right-hand (odd) page, the payoff on the next left-hand page.
  - **Silent panels:** at least one per chapter. "Absolutely nothing has changed" is funnier drawn than said.
  - **Running gags:** the three gossiping ants (the one place a triplet is allowed: they always speak in threes and the third gets it wrong); Haraka's rock skills; Kinyo's colour giving him away.
- **Two voices:**
  - **Kinyo:** careful, precise, hedges, talks himself through things, full sentences, small words in a small font when embarrassed ("...Nobody.").
  - **Haraka:** short, loud, imperative, invents grand titles in capitals ("Haraka's Hurry-Up Hiding Academy. Starts NOW."), never finishes a plan before starting it.
  - Test: cover the names. You should know who is talking from the words alone.
- **Captions:** deadpan, factual, one line. The caption is the straight man to the gag ("Chameleons do not turn pink to hide."). It never explains the joke.
- **Humour:** character comedy, visual gags, sound effects, the true fact as the punchline. No toilet humour, no insults, no name-calling (the one argument is repaired on the page).
- **Vocabulary:** mostly one- and two-syllable words a 6-year-old reads alone. One "big word" per page at most, used as a joke by the character who would say it (Kinyo says "technically" and "camouflage"; Haraka never does). Sound effects in letters a child can sound out.
- **Swahili:** names and the proverb used naturally, not in italics, not explained in a balloon. The translation sits in a small caption or the back matter. All checked by a Swahili speaker [TO VERIFY, per concept].
- **From oral tradition:** the East African and wider African trickster and tortoise-tale flavour (the slow one who is clever, the boaster who is caught out) without retelling any specific folktale; and the proverb as a closing turn. To keep the proverb from becoming a moral at the end, give it to a character as a joke callback (for example, the ants say "Haraka haraka haina baraka" and Haraka hurries past without hearing it), not to a narrator caption.
- **Spelling:** UK (Commonwealth) English: colour.
- **Never:**
  1. Never let a balloon go over 15 words, or a panel over 2 balloons.
  2. Never let a character state the moral ("I guess being yourself is the best camouflage of all!").
  3. Never let a caption or a character explain why a joke is funny.

### 4.5 Play: *The Big Lantern Activity Book* (4-8)

**Lane: the clear instruction plus one small friend.** Instructions are boring on purpose; Glim is not.

- **Stance and tense:** imperative, second person, present ("Help Glim fly to the sandcastle."). Glim's hints are Glim speaking, in first person, in a bubble.
- **Rhythm and length:** instructions up to 12 words, one sentence where possible. Glim's hints up to 12 words (concept rule). Level 1 instructions must be readable aloud by an adult in one breath and understood by a 4-year-old.
- **Consistency over variety (the opposite of the other lanes):** the same task always uses the same verb and pattern. Build a short instruction table before writing and keep to it, for example:
  | Puzzle | Instruction pattern |
  |---|---|
  | Maze | "Help [who] get to [where]." |
  | Dot-to-dot | "Join the dots from 1 to [n]." |
  | Spot the difference | "Find [n] differences." |
  | Word search | "Find the words. They go across and down." (Level 3: "...and corner to corner.") |
  | Picture sudoku | "Every row, column and box has each [thing] once." |
  | Find and count | "How many [things] can you find?" |
  | Shadow match | "Which shadow matches [thing]? Circle it." |
  | Calm page | "Use your crayons. Take your time." |
  Elegant variation here confuses children and parents; it is not a style choice.
- **Glim's voice (the devices):** one hint per stop, framed as a light riddle or nudge, never the answer ("I glow brightest near the water. Start there."). Glim may make one pun per stop, about light or flying, and no more. Glim is curious and pleased with the child, never gushing.
- **Humour:** small surprises in Glim's hints and in the spot art. No sarcasm, no "you can't do this one!" challenges.
- **Vocabulary:** Level 1 words a 5-year-old knows; puzzle words chosen from the habitat, all edition-neutral (no colour/color, grey/gray, mum/mom). Every word in a word search is also in its picture word bank.
- **Dialogue:** Glim only.
- **From oral tradition:** the riddle. Riddling games are found in almost every culture ("What has...?", and the East African "Kitendawili? Tega!" call-and-reply). Glim's hint can use the riddle shape. If Glim uses a named tradition's call, the Subject Expert checks it.
- **Spelling:** edition-neutral; US as tiebreak if a split is unavoidable.
- **Never:**
  1. Never write promotional or "journey" copy in the book ("Embark on an amazing puzzle adventure around our magical world!"). "How to use this book" is plain instructions.
  2. Never word the same task two different ways.
  3. Never use more than one exclamation mark per page, or put a hint that gives the answer away.

### 4.6 Discover: *Our Solar System, Planet by Planet* (5-8)

**Lane: the curious explainer who shows how we know.** Every spread has a fact you can picture and a way to check it.

- **Stance and tense:** second person, present, talking to the reader ("If you stood on Mars, you would weigh less than half what you weigh now."). Facts in present tense; missions and discoveries in past tense with a date.
- **Rhythm and length:** 60-110 words per planet spread. Sentences average 8-14 words; read-aloud at 5-6, read alone at 7-8. Each spread follows the template but **varies its opening**: one spread opens with a question, one with a number, one with a "you" scene, one with a surprising comparison. No two spreads in a row open the same way.
- **Spread template:**
  1. Hook sentence: the most surprising true thing, in plain words.
  2. Two or three facts, each with an **everyday comparison** (rust like an old bike; a day a little longer than ours; twice as tall as Everest).
  3. A "you" line: what it would be like for the reader.
  4. Fact box (numbers exactly as in the G1 fact table).
  5. "How do we know?": one mission or telescope, one sentence of what it did.
- **Read-aloud devices:** "Yes, really." or "Yes, rust." (used at most three times in the book, as in the Mars sample). Rounded numbers in the body, exact ones only in fact boxes. One bold glossary word per spread, defined in the same sentence.
- **Humour:** wow and absurd comparison (birthdays every two Earth years, a day longer than a year on Venus). Never jokes that make a fact less accurate.
- **Vocabulary:** one new science word per spread, bold, defined in context and in the glossary. No hedging filler ("it is believed that"). If scientists are unsure, say so plainly and say who is finding out.
- **Dialogue:** none.
- **From oral and traditional knowledge:** spread 18 tells sky-watching traditions (Polynesian wayfinding, Islamic-world astronomers, Timbuktu manuscripts, Aboriginal Australian astronomy) as **knowledge**, in the same confident voice as the NASA facts, naming the people and place. Never "ancient myths" or "legends say".
- **Spelling:** US English, metric first with US customary in brackets.
- **Never:**
  1. Never write a number, date, moon count or mission status that is not in the G1 fact table with two sources.
  2. Never give planets faces, feelings or speech, or use "majestic", "mysterious", "amazing" or "Did you know?" as filler.
  3. Never write "scientists believe" without saying which scientists or how they know.

### 4.7 Learning: *Tam and the Big Red Bus* (4-6, decodable)

**Lane: the tiny comic chant.** Every word decodes, and every story still has a joke.

- **Stance and tense:** third person, present ("Tam naps."). Plain and direct.
- **Rhythm and length:** 30-90 words per story, 2-6 words per sentence, one sentence per line (design rule). Repetition is the decoding engine: a pattern repeats two or three times, then turns.
- **The hard constraint:** every word must pass `companies/learning/titles/tam-and-the-big-red-bus/tools/decodable_check.py` for its story number:
  ```
  python3 -I companies/learning/titles/tam-and-the-big-red-bus/tools/decodable_check.py <story 1-6> <story-text-file>
  ```
  PASS is necessary, not enough. The script cannot hear irregular words or odd stress; a person reads every story aloud too (concept, "How decodability is checked"). Re-run after every edit.
- **v0 warning:** ChatGPT v0 will almost certainly break the sound sets (it uses "said", "was", "he", blends like "stop" and "Gran", and possessives like "Nan's"). For this book, treat v0 as a plot idea only. Write every line from the allowed sets, then check.
- **Read-aloud devices:** the turn on the last page (rule of surprise: Dad taps, Tam taps back); sound words built from taught letters ("Tap! Tap! Tap!"); the repeated frame ("Nan gets on. Tam gets on. Peg the hen gets on!") where the third breaks the pattern.
- **Humour:** slapstick and turnabout. Peg the hen is the running gag across all six stories.
- **Vocabulary:** only the graphemes taught so far, the shapes in concept rule 2, the taught exceptions and tricky words in the table, and the five names. Nothing else, however tempting.
- **Dialogue:** in quotation marks or bubbles, never with "said" (concept rule 7). Short shouts work best ("No, Peg!").
- **From oral tradition:** the turnabout tale (the trickster tricked) and the chain story where one creature follows another (Peg turns up everywhere). Both work in very few words.
- **Spelling:** edition-neutral, enforced by the checker's rule 6.
- **Never:**
  1. Never let a word through that fails the script for that story, including in titles, signs and speech bubbles.
  2. Never write filler lines that exist only to use a letter ("Sam sat on a mat.") with no story purpose. Every line moves the joke.
  3. Never end a story with a lesson or a "nice" line in place of the joke ("Tam and Dad are happy."). End on the turn.

### 4.8 Stories: *The Rooftop Detectives: The Case of the Missing Mango Cake* (8-12)

**Lane: the over-prepared narrator.** Zee tells it, Zee is sure she is right, and the reader can see a little further than Zee.

- **Stance and tense:** first person, past tense, Zee narrating. Her certainty is the comic engine: the reader enjoys the gap between what Zee says and what is happening.
- **Rhythm and length:** ~30,000 words, 13 chapters of ~2,300. Wide sentence spread: 4-25 words, with a 10-12-word average for a reading age of 8-10. Zee's signature pattern is the build-and-drop: a long, careful sentence, then a very short one ("Then, sometimes, it comes.").
- **Read-aloud and page devices:**
  - **Numbered lists and rules:** Zee's "Rules of Detecting" grow through the book; each new rule comes from a mistake (Rule 8, "evidence before accusations", after Chapter 8). Use lists where Zee would use them; not as a default way to present information.
  - **Bracketed asides:** Zee's comic commentary (the sighing lift). Up to about three per chapter.
  - **Chapter-end hooks:** every chapter ends on a clue, a question, an interruption or a line of dialogue. Never on a reflection.
  - **Block-chat pages:** a separate voice. Adults in all caps, emoji wars shown as text descriptions, no real app brand. These pages are where the comic chorus lives; they do not repeat Zee's narration.
  - **"Can you solve it before Zee?" page:** plain, fair, every real clue listed.
- **Humour:** character and irony. Zee's seriousness against real life; Tom's outsider questions (the joke is on Tom, never on Kenya); the lift as a running gag; Cucu's dry one-liners.
- **Voices (cover the names; you should still know who speaks):**
  - **Zee:** precise, formal for her age, corrects people.
  - **Tom:** chatty, distracted, British idiom ("Mum", "brilliant"), asks what readers wonder.
  - **Cucu:** few words, dry, final.
  - **Mr Kamau:** courteous and observant; treated with full dignity; never the culprit, never a joke.
  - **Kevin:** influencer patter that cracks when he is scared.
- **Vocabulary:** rich but clear for 8-10. Swahili and Sheng words used where these characters would really use them, sparingly, **not italicised**, meaning clear from context; no in-line translations. A Kenyan reader checks every one at G3 [cost decision for Mr P, per concept].
- **Dialogue:** carries most of the humour and all of the clues. Tag mostly with "said"; no "she exclaimed excitedly". Interruptions may use one em dash per chapter at most.
- **From oral and traditional storytelling:**
  - The fair-play detective tradition of the 1920s and 1930s: every clue is shown to the reader before the solution, the culprit appears early, no secret twins, no last-minute stranger.
  - Kenyan riddling: Cucu can open a hard moment with "Kitendawili?" and the children answer "Tega!" (riddle call-and-reply). Use only if the Kenyan reader confirms it fits Cucu's community and age; it gives her a voice no AI default would.
- **Spelling:** UK (Commonwealth) English.
- **Never:**
  1. Never write tourist-guide description of Nairobi (no "the bustling, vibrant city"). Show the block through what Zee notices and takes for granted.
  2. Never let Zee summarise her feelings or the lesson ("I realised that friendship was more important than winning."). Her change shows in a new rule and a choice.
  3. Never hide a clue from the reader or solve the case with something not shown on the page.

---

## 5. G3 checklist for the company Subject Expert and Head of Operations

Copy this into the G3 review. Tick each line or write what fails. The Subject Expert checks content and voice; the Head of Operations checks that every line is ticked, every company approver has approved, and the files are complete before writing `APPROVED FOR HQ`. I will return, unread, any G3 manuscript that reaches me without that line (gate-submission skill).

### A. Files present (Head of Operations)
- [ ] `G3-submission-v<k>.md` uses the form in `hq/policies/gates.md`, with open issues listed honestly.
- [ ] Final manuscript file, and the beat sheet the Writer wrote from.
- [ ] `drafts/v0-chatgpt.md` saved, and `ai-log.md` updated: tool, date, what v0 supplied, what the Writer rewrote, and the "kept lines" list (section 1).
- [ ] AI-use plan and KDP disclosure note updated if the concept had assumed a person-written text (Little Ones, Discover).
- [ ] Grep hit list with a decision for each hit (section 2.6, step 1).
- [ ] Sentence-length output (section 2.6, step 2) with the lane's target beside it.
- [ ] Read-aloud record: who, when, how long, and what was changed.
- [ ] Learning only: `decodable_check.py` output for all six stories, each showing PASS, run on the final text.
- [ ] Discover only: every number matched to a line in the G1 fact table.
- [ ] Play only: the instruction table, and a count of words per instruction and per Glim hint.

### B. Lane (Subject Expert)
- [ ] Stance and tense match the lane, with no drift (for example, Heart does not slip into a narrator explaining feelings; Stories stays in Zee's first person).
- [ ] Sentence length and word count within the lane's targets and the concept's word count.
- [ ] Every device the lane requires is there and consistent (refrain identical each time; page-turn hooks fall on the turn; Comics reveals on odd-to-even pages).
- [ ] Humour is the lane's type and never at a child's, a culture's or a worker's expense.
- [ ] Vocabulary within the lane's limits; new words carried by pictures or defined.
- [ ] Dialogue: the cover-the-names test passes for every speaking character (Comics, Heart, Stories, Picture Books).
- [ ] Spelling standard as set in section 3, applied everywhere, including back matter and captions. One spot check per spread or chapter.
- [ ] None of the lane's three "never do" lines is broken.

### C. Blacklist (Subject Expert)
- [ ] No moral stated and no lesson line at the end. Read the last line of the book on its own: it is an image, a joke or dialogue.
- [ ] No therapy-speak, "and that's okay" or named-and-explained emotions, unless the lane allows it.
- [ ] No stock phrases from 2.3 left without a reason.
- [ ] Triplets: only where they build to a surprise. Adjective stacks: none, unless a lane allows one for comedy.
- [ ] Em dashes and exclamation marks within the limits in 2.4.
- [ ] Rhyme (Little Ones only): every rhyme word is a word you would use anyway; no wrong stresses.
- [ ] Swap test on five random sentences: none would fit another of the eight books.
- [ ] No generic names, places or sensory details; no character renamed by v0.

### D. Safety, culture and facts (Subject Expert, per `child-safety.md`)
- [ ] Fear level, themes and length suit the age band.
- [ ] No unsafe behaviour shown without context (bus scenes, roof scenes, Sun-viewing, wild animals).
- [ ] People and cultures shown accurately; place names, languages and words correct; Swahili, Sheng and riddle forms checked by the named reader or marked `[TO VERIFY]` in open issues.
- [ ] Every factual claim (Discover; Picture Books and Comics back matter; Little Ones animal behaviours; Heart grown-ups note) has a source from G1, or is marked `[TO VERIFY]`.
- [ ] No living author's or illustrator's name used as a model in the manuscript, art notes or prompts.
- [ ] No links, QR codes, real children's names or personal data.

### E. Sign-off
- [ ] Subject Expert: APPROVED, or RETURNED with numbered changes copied to the Writer's lessons log.
- [ ] Head of Operations: every company approver has approved; `APPROVED FOR HQ` added; sent to the Chief Writer and the Chief Subject Expert.
- [ ] Anything that would cost money (outside readers, expert readers, family read-alouds) is listed as a request for Mr P via the Group Head of Operations, not arranged.

---

*Review date: after the first eight G3 reviews. I will update the blacklist with any new tells the reviews find and promote anything that works into a group skill (`group-write-voice-lane`).*

## Change notes

- **2026-12-13, lane 4.1 word count (Group Chief Writer).** Was "~220 total"; now "about 230-260". Reason: ~220 did not fit the lane's own per-spread range. Ten text spreads at 20-30 words, plus the opener and the last page, give roughly 215-315 words, and a spread at the middle of the range (about 25) gives about 260. The Little Ones Subject Expert and Head of Operations set 230-260 at G3 for *Big Love, Little One* (v2 is 250), and I agree. Named exceptions are now allowed in the lane text (see 4.1), so a short high-point spread is not read as a miss. Section 3 table updated to match. The 20-30 per spread, 3-7 words per line and identical refrain rules are unchanged.
- **2026-12-13, section 1 (Group Chief Writer).** Kept lines are now found by exact sentence match and counted per spread too (first G3 reviews: Little Ones, Picture Books and Heart each under-logged one to four v0 sentences). v0 location: Little Ones and Heart keep `manuscript/v0-chatgpt.md` because every record cites it; accepted for those two. New titles use `drafts/v0-chatgpt.md`.
- **2026-12-13, blacklist watch list (Group Chief Writer).** Not banned yet, watched at every G3: the fragment build "And in." / "And up." (found in two of the first four books); three-beat "third one breaks" in every lane; more than one book per launch ending asleep. Decide at the review after the remaining four G3s.
