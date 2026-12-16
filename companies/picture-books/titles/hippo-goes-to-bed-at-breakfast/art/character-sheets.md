# Character sheets: Hippo Goes to Bed at Breakfast

- Illustrator: lantern-picture-books-illustrator (AI agent). Date: 2026-12-13. Version: v2, 2026-12-16 (done by Claude Duet acting as lantern-picture-books-illustrator): G4 v1 written conditions closed, see section 10.
- Lane: **Lane 2, opaque gouache with visible brush and dry-brush marks** (`hq/standards/2026-12-13-visual-lanes.md`). No lane change requested.
- Made from: `manuscript/manuscript-v2.md`, `concept.md`, `research/fact-check-v1.md`, `reviews/G3-subject-expert-v1.md`, the lane standard, and the reference research in `references.md` (R-numbers below).
- Status: DRAFT for G4. **No image has been made.** Art method settled by Mr P, 15 Dec 2026: all parts are AI-created and Mr P reviews everything. Pictures are made by the coordinator in ChatGPT image generation from `prompts/chatgpt-image-prompts.md` (model sheets first). VectorCraft references below are superseded by that method; the hex swatches stay the reference for checking each picture.
- Disclosure: this text is AI-agent work. Any art made from it by an agent counts as AI-generated (`hq/policies/ai-and-rights.md`).

---

## 0. Book-wide rules for every character

### 0.1 Palette (hard limit, lane 2)

| Name on sheet | Hex | Role |
|---|---|---|
| RIVER MUD | #8A5A3B | banks, ground, Hippo shading, dust |
| HIPPO MAUVE | #8C7A8F | Hippo's body **only** |
| PAPYRUS | #7A9A3A | reeds, grass, fig leaves, fish back |
| DAWN CORAL | #E9825A | sunrise, sunset, Hippo's pink inner mouth and ears, figs |
| NIGHT INDIGO | #2E3159 | night sky, deep water, **the book's dark** (all shades) |
| SUN CREAM | #F4E3B5 | daylight sky, highlights, **the book's light** (all tints) |

- **Tint** = a palette colour mixed with SUN CREAM. **Shade** = a palette colour mixed with NIGHT INDIGO. Nothing else.
- **Broken colour, not new mixes.** Where a creature needs an in-between colour (grey-brown ibis, grizzled vervet, grey elephant), paint one palette colour (or its tint/shade) and dry-brush a second over it so both show. An eyedropper then lands on palette values, and the in-between colour happens in the eye. This is also how gouache really looks, and it stops the smooth "blended" AI finish (B2, B13).
- Each character gets a **locked swatch set** below, with tint/shade steps named T0 (the pure palette colour), T1-T3 (25, 50, 75% SUN CREAM) and S1-S3 (25, 50, 75% NIGHT INDIGO). The hex values for each step are to be computed and pasted into the VectorCraft swatch library once, then never typed by hand again.
- Skin set (lane rule 3): **N/A**. There are no people in this book.
- HIPPO MAUVE is used on Hippo and nowhere else, so she always reads as herself. It is a grey-mauve, never lilac (lilac belongs to Heart, lane 3).
- **Distinct from Fizz (HQ Chief Writer W3).** Fizz lilac #B7A3D6 is a light, cool blue-violet (hue about 264, value 84%, luma 175). HIPPO MAUVE #8C7A8F is a dull, darker red-violet grey (hue about 291, saturation 15%, luma 130): 45 grey levels darker and much greyer, close to the real hippo's "purple-gray or slate brown" (G1 section 2). Rules: Hippo is never lighter than T1 (#A69498) except on the light top edge; her shadow side is S1 with RIVER MUD dry-brush over it, never a clean violet; the words in every prompt are "dusky grey-mauve, like wet slate with a hint of plum; never lilac, lavender or bright purple". Check: next to Fizz in greyscale, Hippo must read clearly darker.

### 0.2 Line and marks
- **No outlines.** Every edge is a brush edge. Small dark accents (eyes, nostrils, nest entrances, monkey fingers, ibis bill line) are a dry, broken stroke in NIGHT INDIGO S2-S3 or RIVER MUD S2.
- **Eyes:** a solid dark shape, no iris rendering, **no catchlight**, or at most one tiny SUN CREAM dot on Hippo only in close-ups. Never a star or multiple highlights (B3).
- **No sheen anywhere:** no white "shine" on Hippo's skin, ibis wing, fish, elephant tusk or wet fur. Wet = darker flat value plus drip shapes, never a specular highlight (B2).

### 0.3 Head-swap line-up (B4 test)
Draw all heads side by side on one sheet at the same height, in side view. They must differ in skull shape, not just colour:

```
 HIPPO            IBIS          WEAVER       VERVET        ELEPHANT          FISH
 ______           __            _            ,-.           ___               __
/      \__     __/  \____      / \>        ( o_)~        /   \___          /  \___
|  o   ___)   (__ o  ____\     \_/          `-'          | o  ___ \        >  o   _)
\______/          \_/  (long   (cone       (black face   \___/   \ \       \__/
 boxy muzzle,      curved bill) bill)       in pale ring) ears+trunk \_\    (terminal-ish
 eyes on top)                                                               mouth, flat sides)
```
Pass condition: no two heads share an outline. Hippo's is a box-on-a-barrel; nobody else's head is a box.

### 0.4 Proportion grid
Each model sheet carries a grid in **Hippo head-lengths (HL)**. One HL = Hippo's head from back of skull to front of muzzle. Every other creature's size is given in HL so scale never drifts (B12):

| Character | Overall size (side view) |
|---|---|
| Hippo (adult female) | body 3 HL long excluding head, total about 4 HL; shoulder height about 1.6 HL |
| Elephant cow (adult female) | shoulder height about 3 HL (she towers over Hippo) |
| Elephant calf | shoulder height about 1.1 HL (shorter than Hippo) |
| Hadada ibis | about 0.75 HL long (bill tip to tail) |
| Vervet monkey (adult) | head and body about 0.5 HL, tail longer than body |
| Small marked vervet | about 0.35 HL head and body |
| Village weaver | about 0.17 HL long (a small bird; never bigger than a fig leaf) |
| Fish (small, young) | about 0.2-0.25 HL long (G4 SE condition 4) |

Real-world basis: female hippo 290-430 cm long (R10); hadada about 76 cm (R13); weaver 15-17 cm (R15); vervet head and body about 45-49 cm (R17); Labeo up to 41 cm (R20; FishBase); ours is a young one. Elephant cow height: not checked at G1, carried to the G5 art check (relative grid only).

---

## 1. HIPPO (she), the hero

### 1.1 Construction (shapes)
1. **Barrel:** one long horizontal capsule, slightly heavier at the back (her weight sits low). Length 3 HL, height about 1.4 HL. The belly line sags in a shallow curve; the back line is almost straight.
2. **Head:** a rounded **box**, as long as 1 HL, set low on the front of the barrel with almost no neck (a single fold line marks it). Skull top is flat. The **muzzle is wider than the skull** when seen from the front (a wide, soft rectangle with two raised nostril bumps on top).
3. **Periscope features on top of the head** (R10, R11): eyes on two small raised bumps near the back of the head; tiny rounded ears behind them; nostrils on top of the muzzle. All three sit on **one line** across the top of the head, so the "waterline pose" shows exactly ears, eyes and nostrils above the water (manuscript spread 2).
4. **Legs:** four short columns, about 0.6 HL tall, thick as a third of the leg length. Each foot ends in **four toes with rounded nail-hooves, splayed** (R10). Front view shows four toe bumps per foot; side view shows two or three. Count them every time (B10).
5. **Tail:** short (about 0.3 HL), flattened like a small paddle, with a little dry-brush bristle tuft at the tip.
6. **Mouth:** the jaw hinge sits far back, almost under the ear, which is why she can open so wide (R10: up to 150 degrees). In this book the widest gape we draw is **about 100 degrees** (spread 7): funny, not frightening.
7. **Teeth:** two small, blunt lower tusks (canines) and two tiny peg incisors, in SUN CREAM (T0; HQ-1), only visible when the mouth is fully open. Females' are shorter than males' (R10). Never sharp, never long, never glinting.

**Head-to-body ratio:** head = 1/3 of body length (lane 2). Head-to-total-length = 1:4.

```
Proportion grid, side view (1 square = 0.5 HL)

  . . . . . . . . . .
  . . o_ . . . . . .      o = eye bump, ^ = ear, n = nostril
  . .^ __n_______ . .
  . ( HEAD|  BARREL  ) .
  . .\___/|__________\
  . . . || || . || ||      four legs, 4 toes each
  . . . " " . . " "
  |--1HL--|----3HL----|
```

### 1.2 Palette (locked set)
| Part | Swatch |
|---|---|
| Body, flat | HIPPO MAUVE #8C7A8F |
| Body shadow side, belly underside, under the jaw | HIPPO MAUVE S1, with RIVER MUD dry-brushed over the lowest part (mud, not shading gradient) |
| Light top of back and head (daylight spreads) | HIPPO MAUVE T1 as a flat shape with a broken edge, never a highlight spot |
| Around eyes, inner ears, lower jaw edge, skin creases on neck | DAWN CORAL T2 (real hippos are brownish-pink here, R10) |
| Inside mouth | DAWN CORAL, tongue DAWN CORAL S1 |
| Teeth | SUN CREAM T0 (flat; HQ-1: a tint of Sun cream is Sun cream) |
| Eyes, nostrils, toe-nail separations | NIGHT INDIGO S2, dry broken stroke |
| Wet skin (spreads 6, 10, 12) | one value darker (HIPPO MAUVE S2) in flat patches plus drip shapes; no sheen |

Do not paint the red "blood sweat" secretion (R10): children would read it as blood. Recorded as a deliberate accuracy omission.

### 1.3 Turnaround notes
- **Front:** muzzle reads as a wide soft rectangle; eyes and ears stand up above the skull top like four small knobs; legs splay slightly; eight front-and-back toe bumps not all visible (front feet show 4 + 4).
- **Three-quarter (the main acting view):** barrel foreshortens; the head box shows two planes (side and front) with a clear corner; far eye bump just visible over the skull.
- **Side:** the classic silhouette: box head, barrel, short legs, tiny tail. Eye bump and ear bump break the top line.
- **Back:** a big rounded rump, tiny tail, two ears just visible. Used on spread 12 (tiptoe exit) as an option.
- **Extra key view, WATERLINE:** only ears, eye bumps and nostril bumps above a flat water band, in four states: drowsy half-open (spread 2-right), eyes shut content (spread 3), eyes shut grumpy with flat lids (spreads 4-6), one eye open (cover). This is the most-used view in the book (spreads 2-6, cover).
- **Extra key view, TIPTOE:** side view, all four feet on the very tips of the toes, legs straight, barrel lifted, tail up, head held level. Balanced, not leaning (she must look plausible-heavy, not floaty).

### 1.4 Expressions (lane: eyelids and mouth only; no eyebrows, no blush circles)
1. **Asleep / content:** eyelids closed in a heavy downward curve; mouth line soft and slightly up at the back corner.
2. **One eye open:** one lid fully up (eye a small dark oval), other lid shut. Mouth flat. Used on spreads 7 and 10 as the echo.
3. **Grumpy, dead-pan, eyes shut (spreads 4-6):** both eyes **closed** with a flat, straight lid line (not the soft curve of 1; she is trying to sleep and is unbothered, not angry); mouth corner turned slightly down; ears flicked back. (G4 SE condition 1: the text has her eyes shut from spread 3 to spread 7.)
4. **"SHHH":** mouth open as wide as the book allows (about 100 degrees), pink interior, small blunt tusks, **eyes open wide** with effort if they are in the crop (text: "Hippo opened one eye. Then the other."; HoO E2). Comic, never fierce: no lowered head, no visible throat depth, no drool.
5. **Breath held (swelling):** cheeks and whole barrel puffed rounder, lips pressed shut, eyes wide (lids fully up), ears pricked.
6. **Tender:** lids half down and soft (curved, not flat), head tilted down towards the monkey, mouth closing gently.
7. **Whisper:** mouth a small "o" at the front of the muzzle; lids relaxed.
8. **Munching:** cheeks lumpy with grass, grass ends sticking out of the mouth corners, lids half down, blissful.

### 1.5 Distinguishing marks (continuity)
- One small extra crease (a "smile line") at the back corner of the mouth, left side only. Keep on every left-side view.
- A notch in her **right** ear (tiny, rounded) is **not** used: injury marks are not wanted in a bedtime book.
- No props, no clothes (lane 2). The fig "hat" (spread 5) and the dropped weaver grass (spread 4) are story objects; the continuity list tracks when they are on and off.

### 1.6 Accuracy notes
- Eyes, ears and nostrils on top of the head: R10, R11, fact-check #4.
- Four splayed toes with nail-like hooves, partial webbing: R10. Draw partial webbing only on the underwater spreads (8-10) where the feet are seen from below.
- Colour: "purple-gray or slate brown", pinkish around eyes, ears and underside: R10. Lane 2 HIPPO MAUVE is close to "purple-gray".
- She sinks and pushes off the bottom; she does not float or swim: fact-check #7, #8; spread 9 brief.
- Waterline resting pose is her usual daytime posture: fact-check #4, #9.

### 1.7 How she avoids the blacklist
- B1: flat painted barrel with brush edges; no modelled sphere lighting, no ambient-occlusion creases.
- B2: no shine on skin, ever; wet skin is a darker flat value.
- B3: eyes are small dark ovals on bumps, under one-tenth of head height, no catchlights.
- B4: box-shaped muzzle and on-top features make her head impossible to swap.
- B8: skin is three or four flat values with dry-brush texture, no wrinkle rendering beyond 3-4 creases at the neck and legs.
- B10: four toes per foot, counted on every page.

---

## 2. HADADA IBISES (three of them, "the ibises")

### 2.1 Construction
- Body: a long teardrop tilted forward, about 0.75 HL from bill tip to tail.
- Neck: short and thick for an ibis; head small and rounded.
- **Bill: long, down-curved like a scimitar** (R13), as long as the head plus neck. This curve is the hadada's whole silhouette.
- Legs: medium length, blackish; four toes (three forward, one back). Count: B10.
- Wings: broad and rounded in flight; at rest folded to the tail.
- Head-to-body ratio: head about 1/6 of body length excluding bill.
- Three ibises are **individuals**: one larger and longer-billed (the loudest, mid-call), one mid-size, one with a slightly shorter bill and rounder body. Differences in size and pose only; same species colours.

### 2.2 Palette
| Part | Swatch |
|---|---|
| Body (grey-brown, R13) | RIVER MUD S1 base with NIGHT INDIGO T2 dry-brushed over it (broken grey-brown). Not HIPPO MAUVE: that is Hippo's only |
| Wing-covert patch (green/purple sheen in life, R13) | a flat patch of PAPYRUS S1. **Painted flat. No iridescence, no sheen** (B2) |
| White cheek stripe ("moustache") | SUN CREAM, one short dry stroke under the eye, not reaching the bill corner (R13) |
| Bill | NIGHT INDIGO S2, with a DAWN CORAL ridge on the top of the upper bill's base half (breeding season, R13) |
| Legs | NIGHT INDIGO S3 |
| Eye | NIGHT INDIGO S3 dot, no catchlight |

### 2.3 Expressions (beak and posture only)
1. Calling: bill open wide, head thrown up and forward, neck stretched (spread 3, 7).
2. Probing: head down, bill in the grass (spread 9).
3. Indignant "But it's morning!": head tilted, bill half open, one leg lifted.
4. Frozen mid-call: bill open, body rigid (spread 7).
5. Asleep at roost: head turned back, bill tucked along the back (spreads 1, 10, 12, 13).

### 2.4 Turnaround
Side (main), three-quarter, front (bill foreshortened: show it as a short curved wedge), back (tail and folded wings), plus **flight** (broad wings, neck forward, legs trailing) for spreads 3 and 10.

### 2.5 Accuracy and blacklist
- Species: *Bostrychia hagedash*; on the Masai Mara list (fact-check #15, #19). Call "haa-haa-haa" in flight, at dawn and dusk (R13; fact-check #15). Roost in trees (fact-check #16).
- B4: the long curved bill makes swapping impossible. B2: wing patch flat. B10: three forward toes + one back.

---

## 3. WEAVER BIRDS (village weaver, *Ploceus cucullatus*)

Choice: **village weaver**, because the male's black face mask gives a clear, different face from every other character (B4) and it is on the Masai Mara list (fact-check #19, [ONE SOURCE]: Subject Expert to confirm with a second list). The Kenyan race has a black head edged with chestnut and a dark reddish eye (R15).

### 3.1 Construction
- Body: a small round-bellied oval, 0.17 HL long. Head round; **bill a short thick cone** (seed-eater).
- Tail short. Legs short, four toes (three forward, one back).
- Head-to-body: head about 1/3 of body.
- Several weavers in a colony; **one "knotter"** (spread 4) with grass in its beak. Females (spread 4 background only) are olive-streaked and paler (R15).

### 3.2 Palette
| Part | Swatch |
|---|---|
| Male body and underparts (yellow in life) | DAWN CORAL T3 (a warm pale gold, as the lane says: "Sun cream shaded towards Dawn coral") with SUN CREAM dry-brush on the belly. Not SUN CREAM S1: indigo shading turns it green-grey |
| Wings | DAWN CORAL T3 with NIGHT INDIGO S2 broken strokes for the black wing markings |
| Face mask (black head) | NIGHT INDIGO S2, edged with a RIVER MUD stroke at the nape (chestnut edge) |
| Bill | NIGHT INDIGO S3 |
| Eye | DAWN CORAL S1 dot (dark reddish eye, R15), no catchlight |
| Females | PAPYRUS T2 with RIVER MUD streaks, DAWN CORAL T3 belly |
| Nests | PAPYRUS T1 woven strokes over RIVER MUD T2, entrance a dark NIGHT INDIGO S2 tube at the bottom |

### 3.3 Nest construction (R15)
Roofed oval or kidney shape, hanging below a fork in a branch, **entrance at the bottom extending into a short downward tube**. 8-20 nests in our tree (real colonies hold up to 100, but B8: fewer is clearer). Painted as overlapping dry-brush strokes, not individual blades of grass.

### 3.4 Expressions
1. Mid-knot: beak full of grass, head cocked. 2. Chattering: beak open, wings half out. 3. Looking down at Hippo (spread 4, "But it's morning!"). 4. Asleep: puffed round, head sunk into shoulders (spreads 12, 13). 5. Frozen (spread 7): wings out, grass strand hanging.

### 3.5 Accuracy and blacklist
- Knotting grass: fact-check #17. Colonies noisy: R15, fact-check #18.
- B4: cone bill + black mask. B9: nest weave must not form letter-like marks (check at 300%).

---

## 4. VERVET MONKEYS, and the SMALL MARKED MONKEY

### 4.1 Construction
- Body: slim, long-limbed, a bean-shaped torso; **tail longer than head and body** (R17), carried in a loose curve.
- Head: round skull, short muzzle; **black face framed by a pale ring** of cheek whiskers and brow fur (R17). Ears small, black, round.
- **Hands and feet black** (R17). Five fingers and five toes each, thumbs opposable (B10: count every hand).
- Head-to-body (adult): head about 1/4 of head-and-body length. **Small monkey:** head about 1/3 (younger, rounder, shorter muzzle), so it reads as young, not as a shrunken adult.
- 4-6 monkeys in the fig tree; each different in size and pose.

### 4.2 Palette
| Part | Swatch |
|---|---|
| Back and sides (grizzled grey-olive-tawny, R17) | PAPYRUS T2 base with RIVER MUD T1 broken dry-brush on top (grizzle) |
| Belly, inner limbs, face ring | SUN CREAM |
| Face, ears, hands, feet, tail tip | NIGHT INDIGO S2 (black-ish) |
| Eyelids (pinkish, R17) | DAWN CORAL T2, a single small stroke above each eye |
| Adult males | **no genital colouring** (bright blue and red in life): plain SUN CREAM belly like the others (G4 SE condition 5) |
| Figs | DAWN CORAL T1 (ripe) and PAPYRUS T1 (unripe) |

### 4.3 The small marked monkey (spreads 5, 12, 13)
- **Mark: a pale SUN CREAM tuft of fur sticking straight up on the crown** (like a cowlick), visible from front, side and back and still readable when the monkey is tiny (about 1 in tall on spread 13). **Visible on spreads 5, 12 and 13 every time.** The monkey is **not shown at all on spread 11** (the reveal is after the turn), and no other monkey has a tuft. Chosen over an ear notch (reads as injury, and is only visible from one side).
- In spread 5 it has its mouth full (cheeks bulging, fig in hand). In spreads 12 and 13 it is curled asleep holding **half a fig** in both hands, the cut face of the fig showing (DAWN CORAL T1 with SUN CREAM seed flecks). The half fig is the same size in 12 and 13.

### 4.4 Expressions
1. Cheeky, mouth full. 2. Dropping a fig, looking down at Hippo. 3. "But it's morning!": mouth full, eyes wide. 4. Frozen mid-throw (spread 7). 5. Asleep, curled, tail wrapped round, holding half a fig. Plus, adults grooming (spread 9).

### 4.5 Accuracy and blacklist
- Fruit-eating, mornings feeding, sleeping in trees: fact-check #20 (R17 also).
- **Open fact issue:** vervets on the Mara are [TO VERIFY] (fact-check #25). If G1 cannot clear them, the Subject Expert decides whether the art keeps vervets (the story needs a monkey) or the species is changed; the art briefs would change with it.
- B4: black face in a pale ring is unique in the cast. B10: five digits, black hands. No human hand poses (no thumbs-up, no waving).

---

## 5. ELEPHANT FAMILY (grandmother, two aunts, mother, small calf)

### 5.1 Construction
- Body: a tall barrel on four pillar legs; **back profile clearly concave** (dips behind the shoulder) (R18).
- **Ears: large, roughly triangular, pointed at the lower tip**, covering the shoulder (R18).
- Trunk: long, wrinkled in 6-8 broad bands only (B8), ending in **two finger-like tips** (R18).
- **Tusks: both sexes have them; cows' are slim** (R18). Grandmother: longest, slightly worn; aunts and mother: short and slim; **calf: none visible**.
- Feet: round pads; toenails as small pale bumps, **4 on each front foot, 3 on each hind foot** (the common count; real elephants vary, G1 section 2).
- Head-to-body: adult head about 1/3 of body length (without trunk). **Calf**: bigger head relative to body (about 2/5), shorter legs, ears smaller, a little tuft of hair on the head.
- Individuals: grandmother tallest with a sagging skin fold at the knees; aunts different ear shapes (one ear with a ragged edge **not** used: injury); mother with the calf always touching her leg.

### 5.2 Palette
| Part | Swatch |
|---|---|
| Body (grey, R18) | NIGHT INDIGO T2 #918A87 (neutral grey), shadow side NIGHT INDIGO T1 #605E70. Corrected 2026-12-13 after computing the steps: T3 is beige, not grey. T2 sits close in value to HIPPO MAUVE, so on spread 6 the elephants stay on the bank (light, dusty) and Hippo is wet (HIPPO MAUVE S2, darker); check the pair in greyscale |
| Dust and mud on legs and back | RIVER MUD T1 dry-brush |
| Wet skin after spraying | NIGHT INDIGO T1 flat patches, no sheen |
| Inside ears | DAWN CORAL T3 thin flat edge; never a glow or backlight (B5) |
| Tusks | SUN CREAM S1 (ivory toned down), flat |
| Eyes | NIGHT INDIGO S3, no catchlight, small, with 2-3 lash strokes on the calf only |
| Spray | SUN CREAM T0 and NIGHT INDIGO T2 in stylised drop and band shapes (water as pattern, lane 2), never photographic spray or mist (B5) |

### 5.3 Expressions
Calf: 1. delighted, trunk up spraying, mouth open; 2. curious, trunk reaching to water; 3. "But it's morning!", trunk curled, ears out. Adults: 4. calm drinking, trunk to mouth; 5. dozing standing up (spread 13, eyes shut, trunk hanging, one hind foot resting on its toe tip).

### 5.3a Unlike the *Big Love, Little One* elephant family (HQ Chief Subject Expert condition 5)
Both books launch together and both show a savanna elephant family. Ours must not look like theirs:
| | *Big Love* (Lane 1, cut paper) | **Ours (Lane 2, gouache)** |
|---|---|---|
| Colour | cool blue-grey (#7F828F, hue about 229), pale herd behind | **warm dusty grey** NIGHT INDIGO T2 #918A87 (hue about 18) with RIVER MUD T1 dust on legs and back, wet patches after spraying |
| Grouping | four close together as one mass, mother's trunk resting on the calf's back | **five strung out along the bank in a line, drinking**, trunks down to the water; the calf a little apart, spraying; nobody rests a trunk on the calf |
| Grandmother's marks | torn ear notch, temple hollow, longer worn tusk | **sagging skin folds at the knees, longest tusk, head held high**; no ear notch, no temple hollow |
| Calf | tuskless, back fuzz, trunk raised a little ("rumble") | tuskless, **tuft on the head**, trunk straight up mid-spray, delighted |
| Mood | tender hug | **busy, splashy, comic** |
Never pose ours as a tender huddle. Prompts carry "strung out along the bank" and "warm dusty grey".

### 5.4 Accuracy and blacklist
- Multi-generation family led by a grandmother: fact-check #23. Calves learn trunk use: fact-check #22. Sleep standing: fact-check #24 [ONE SOURCE].
- Savanna (bush) elephant, *Loxodonta africana*: concave back and big pointed ears (R18), not the rounded-back Asian elephant.
- B4: trunk and ear shapes. B10: count legs (four), tusks (two or none), trunk tips (two).

---

## 6. SMALL FISH (Labeo, one individual)

### 6.1 Construction
- *Labeo victorianus* (ningu), one of the two dominant Mara fish (fact-check #26). Body **fusiform** (spindle-shaped), about 0.4 HL; mouth low on the head with a fleshy flap in front of the upper lip (R20). Barbels hidden: draw none.
- Fins: dorsal, pelvic, anal, forked tail. Count: one dorsal, two pelvic (one visible in side view), one anal, one tail (B10).
- Eye on the side of the head, round, no catchlight.

### 6.2 Palette
| Part | Swatch |
|---|---|
| Back (olive, R20) | PAPYRUS S1 |
| Belly (creamy) | SUN CREAM T0 |
| Fin tips (often orange, R20) | DAWN CORAL |
| Eye | NIGHT INDIGO S3 |
| Scales | **not drawn**: two or three dry-brush strokes along the lateral line only (B8) |

### 6.3 Expressions
Fish do not act. Only: curious approach (nose to Hippo, spread 8); just below the surface (spread 13). One fish in the book; the same fish both times.

### 6.4 Accuracy
- **Correction (G1, 16 Dec):** FishBase lists *Labeo victorianus* as IUCN Least Concern (assessed 2023), not critically endangered as fact-check #26 said. No status claim anywhere in the book. Fins orange-tipped, back olive, belly cream (FishBase; G1 section 2).

---

## 7. SETTING (recurring "characters": fig tree, river, bank)

- **Sycamore fig (*Ficus sycomorus*)** (fact-check #27, [TO VERIFY] species on the Mara banks; R21): dense, round spreading crown; **bark yellow-green to orange, peeling in papery strips**; leaves **heart-shaped with a rounded tip**, rough; figs **in thick clusters on branchlets** (R21). Paint leaves as clumps of PAPYRUS dry-brush with only edge leaves showing the heart shape. Bark: DAWN CORAL T3 and PAPYRUS T2 broken. The same tree, same position on the bank, in spreads 1, 5, 10, 11, 12, 13 (continuity anchor).
- **Flat-topped acacias** (*Vachellia*): a flat dry-brush crown on a thin trunk, in the far distance only. **Never as black silhouettes against a sunset** (lane 2 must-not; B15 "generic Africa"). Painted in colour: PAPYRUS S2 crown, RIVER MUD S1 trunk. Where: a line of several on spread 10 (text: "behind the acacias"), and two or three tiny distant ones in night colour on spread 1 (G4 SE condition 6). **Never on the cover**, and never the cover's silhouette (HQ Chief Subject Expert; the flat-topped acacia is also Tam's landmark in another book).
- **No people, and no children anywhere near the river** (HQ Chief Subject Expert condition 5). The cast is animals only; nothing suggests the river is safe to swim in.
- **River:** a horizontal band across most spreads. Water drawn as **patterned bands and ripples** in the Egyptian-tomb and woodblock traditions (R1-R4, R6): parallel wavy lines, zig-zag bands, small ripple rings around Hippo's features. **No reflections, no mirror images, no glare.** The Mara is silty: surface water is RIVER MUD T2-T3 with SUN CREAM ripple lines by day, NIGHT INDIGO with SUN CREAM T1 lines by night (fact-check #26 note; manuscript spread 8).
- **Bank:** RIVER MUD with dry-brush scumble, short PAPYRUS grass strokes, hippo footprints (four-toed) where she has walked.
- **Papyrus/reeds:** a few clumps only, painted in vertical PAPYRUS strokes with fan heads. Not every spread.

---

## 8. Continuity list (start; full list in `art/02-characters/continuity.md` once the art folder structure is made)

| Spread | Hippo state | Props on Hippo | Who is awake | Light |
|---|---|---|---|---|
| 1 | on bank, munching | grass in mouth corners | Hippo only | night |
| 2 | yawn (L, eyes squeezed shut in the yawn), waterline **eyes drowsy half-open** (R) | none | Hippo | dawn |
| 3 | waterline, eyes shut, mouth just open | none | ibises (3) | early day |
| 4 | waterline, **eyes shut, flat grumpy lids** | weaver grass strand on nose | weavers + ibises in background | day |
| 5 | waterline, **eyes shut, flat grumpy lids** | grass strand gone; fig on top of head ("hat") | monkeys (marked monkey's tuft visible) | day |
| 6 | waterline, **eyes shut**, ears folded flat, dripping | fig gone (washed off; show it floating away) | elephants (5) | day |
| 7 | mouth open (SHHH), **eyes open wide** if in crop | none | everyone, frozen | full day |
| 8 | lying on riverbed, asleep | none | fish | underwater, day |
| 9 | up-breathe-down x3, asleep | none | day animals small above | day to afternoon |
| 10 | eye opens (L/R), walking up slope | none | animals settling | dusk |
| 11 | in shallows, swelling, eyes wide | none | **monkey not shown at all** | dusk |
| 12 | mouth closing (L), tiptoe (R) | none | small monkey asleep (half fig) | dusk to night |
| 13 | tiptoeing past each creature | none | all asleep | night |
| 14 | small, munching | grass in mouth corners (echo of 1) | Hippo | night, round moon low and rising (spread 1: same moon low on the other side, setting) |

Small monkey's tuft: spreads 5, 12, 13. Half fig: spreads 12, 13. Fig tree position: bank, right of the river bend, every time it appears.

---

## 9. Finishing notes (added 2026-12-13, second session)

### 9.1 Turnarounds for the supporting cast
Every recurring creature gets front, three-quarter, side and back on its sheet (lane rule 5):
- **Vervets:** side (walking on all fours, tail arc), three-quarter sitting (main acting view), front (face ring reads as a pale oval), back (tail rising from the base of the spine, never mid-back: B10). Small monkey: same four views, tuft visible in all.
- **Elephants:** side (concave back, ear over shoulder), three-quarter (both tusks visible on adults), front (ears spread, trunk centred; used small only), back (rump, tail with tuft, ear edges showing). Calf: same four views, always overlapping an adult's leg.
- **Weaver:** side perched, three-quarter perched, front (mask and cone bill), back, plus hanging-upside-down at nest entrance.
- **Fish:** side and three-quarter only (front and back are not used in the book); recorded as N/A.

### 9.2 Five expressions rule
Hippo 8, ibises 5, weavers 5, vervets 5, elephants 5. Fish: N/A by design (fish do not act; two poses only). Subject Expert to confirm the N/A.

### 9.3 Head-swap test (B4), on paper
Result on the line-up in 0.3: **Pass in plan.** Box head (Hippo), scimitar bill (ibis), cone bill plus mask (weaver), black face in pale ring (vervet), ears plus trunk (elephant), spindle with low mouth (fish). To be repeated on the drawn sheet.

### 9.4 Avoid-list check
The concept names no specific characters to avoid. Rule kept: Hippo must not resemble any published or animated hippo character. Our identifiers (grey-mauve, box muzzle, lid-only acting, no clothes, no props, female, smile crease on left only) are chosen to be our own. Subject Expert to run a resemblance check on the drawn sheet; names of other characters are kept out of every brief and prompt (lane rule 1).

### 9.5 What is still missing (open for G4)
1. The **drawn** model sheet (VectorCraft 0.25.3, pinned and notarized per the CSO install record) with turnarounds, expressions and proportion grid. Not started: today is words only.
2. Swatch steps below were computed by straight sRGB mixing (script, 2026-12-13). Load them into the VectorCraft swatch library once and check them on screen there; the app's values win if they differ. (SUN CREAM tints and NIGHT INDIGO shades are the colour itself; NIGHT INDIGO T3 and SUN CREAM S3 meet in the middle.)

| Colour | S3 | S2 | S1 | T0 | T1 | T2 | T3 |
|---|---|---|---|---|---|---|---|
| RIVER MUD | #453B52 | #5C464A | #735042 | #8A5A3B | #A47C5A | #BF9E78 | #DAC196 |
| HIPPO MAUVE | #464366 | #5D5674 | #746882 | #8C7A8F | #A69498 | #C0AEA2 | #DAC9AC |
| PAPYRUS | #414B51 | #54664A | #678042 | #7A9A3A | #98AC59 | #B7BE78 | #D6D196 |
| DAWN CORAL | #5D4559 | #8C5A5A | #BA6E5A | #E9825A | #EC9A71 | #EEB288 | #F1CB9E |
| NIGHT INDIGO | #2E3159 | #2E3159 | #2E3159 | #2E3159 | #605E70 | #918A87 | #C2B69E |
| SUN CREAM | #605E70 | #918A87 | #C2B69E | #F4E3B5 | #F4E3B5 | #F4E3B5 | #F4E3B5 |
3. Second sources marked [TO VERIFY] / [ONE SOURCE] above and in `references.md` section C.

---

## 10. G4 v1 written conditions closed (2026-12-16)

(done by Claude Duet acting as lantern-picture-books-illustrator.) Word edits made in this file, `storyboard.md`, `art-briefs.md` and `../design/design-spec.md`. Drawn checks wait for the pictures (G4 v2).

| Condition | Where closed |
|---|---|
| HQ CSE 5: no children in or near the river | 7 (setting); every prompt's "not" list; storyboard section 4 |
| HQ CSE 5: elephants unlike *Big Love*'s family | 5.3a; prompts MS-ELEPHANTS and S06 |
| HQ CW W3: Hippo distinct from Fizz lilac #B7A3D6 | 0.1 (numbers and prompt wording); every Hippo prompt |
| HQ CSE: acacia not the cover silhouette | 7; cover brief; cover prompt |
| SE 1 + HoO E2: eyes follow the text (2-R drowsy open; 3 shut; 4-6 shut, flat lids; 7 open wide; 9 shut) | 1.3 waterline states; 1.4 expressions 3-4; 8; storyboard rows 2-7; briefs S2, S4-S7 |
| SE 2 + HQ D2 ruling + HoO E3: underwater brown-gold (RIVER MUD S1-S2 lead, T2 flat horizontal bands, PAPYRUS accent only, sparse silt flecks, text patches RIVER MUD S2-S3) | storyboard rows 8-10; briefs S8-S9; design spec row 8, item 13.1 |
| SE 3: moon round and low, rising on 14, setting on 1 | 8; storyboard rows 1, 14; briefs S1, S14 |
| SE 4: fish small (0.2-0.25 HL) | 0.4; storyboard row 8; prompts |
| SE 5: no vervet genital colouring | 4.2 |
| SE 6: spread 10 a line of acacias; spread 1 distant ones | 7; storyboard row 10 |
| G3 dependency: monkey's mark visible on 5, 12, 13; monkey not on 11 | 4.3; 8; prompts S05, S11, S12, S13 |
| HQ-1: teeth SUN CREAM T0 | 1.1 item 7; 1.2 |
| HQ-2/HQ-3: style frame (spread 6 with underwater strip); one brush set and paper grain | Style frame prompt in `prompts/chatgpt-image-prompts.md`. Under Mr P's all-AI decision the texture comes from the image generator, as in *Big Love* G4 v2; the Chief Illustrator records whether that meets HQ-3. |
| G1 accuracy: four hippo toes; elephant toenails 4 front / 3 hind; Labeo fins orange-tipped; fish status | 1.1, 5.1, 6.2, 6.4 |
| Avoid list: Hippo must not resemble the real-zoo hippo character of a published bedtime series found in the title check (`../research/title-check-2026-12-16.md`), or any other published or animated hippo | 9.4 (rule kept; names stay out of prompts) |
