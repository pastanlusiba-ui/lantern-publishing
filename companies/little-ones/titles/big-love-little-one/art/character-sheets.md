# Character sheets: Big Love, Little One

- Illustrator: lantern-little-ones-illustrator (AI agent). Date: 2026-12-13. Version: v1 (words and diagrams only; no image has been made).
- Lane: **Lane 1, cut-paper collage** (`hq/standards/2026-12-13-visual-lanes.md`, section 2). No lane change requested.
- Text source: `manuscript/manuscript-v2.md` (art notes), `research/fact-check-v1.md`, `concept.md`, `reviews/G3-subject-expert-v1.md`.
- Status of the manuscript: G3 v2 is submitted, not yet approved. If G3 changes the text, these sheets change with it.
- These sheets are the written source of truth for the VectorCraft model sheets that a person (or an agent, once Mr P decides) will build. When the drawn sheets exist, they replace this file as the source of truth and this file becomes their spec.

## 0. Rules for every character (lane 1, applied)

| Rule | What it means on the model sheet |
|---|---|
| Medium | Flat shapes cut or torn from hand-coloured paper, layered with small offsets. No outlines, no line art at all. |
| Shape count | Each animal is 5-12 shapes (count listed per character; small eye and nose dots counted). Humans 10-14 (hands and hair need more pieces; flagged in section 10). |
| Edges | Cut edge (clean, slightly irregular scissor curve) for bodies; torn edge (soft fibre fringe) for fur, down, snow and grass only. Each character lists which. |
| Overlap shadow | Where one piece lies on another: a hard 1-2 px offset in a darker tint of the lower piece (at 300 ppi print size). Never a soft drop shadow, never a glow. |
| Colour inside a piece | Slight brush variation inside each piece (as if painted with a broad brush before cutting). No gradients. |
| Eyes | Solid Midnight #1B2340 dot or small oval. No catchlight, or one tiny Chalk dot at most (we use **none** on animals and **none** on humans, so there is nothing to drift). Closed eyes: a curved cut sliver. |
| Expressions (animals) | Only: eyes open, eyes closed, mouth open, head tilt. No eyebrows, no smiles drawn on, no human acting (lane 1 characters rule). |
| Size | Baby clearly smaller than parent: at least 1:3 by area. |
| Clothes | Animals: none, no props. Humans: plain clothes, no logos, no letters, no prints that look like letters (B9). |
| Eye level | Every spread is drawn from the baby's eye level, close up. So the "front" view on each sheet is drawn at the baby's eye height. |
| Turnaround | Front, three-quarter, side, back, as flat cut silhouettes. Cut-paper turnarounds are a set of silhouettes, not a rotating 3D model: each view is redesigned as flat shapes, keeping the same piece list and colours. |

## 1. Palette file (lane hex values, named tints and shades, skin set)

Base six (lane 1, fixed): Midnight #1B2340 · Chalk #FAF7F0 · Marigold #F2A900 · Fern #4C9A2A · Coral #F07F6B · Sky #8FC1E3.

Named mixes. Tint = mixed with Chalk; shade = mixed with Midnight; never anything else. "T55" means 55% Chalk; "S30" means 30% Midnight. Grey value is the luminance (0 black, 255 white) used for the greyscale test.

| Swatch name | Recipe | Hex | Grey | Used for |
|---|---|---|---|---|
| Midnight | base | #1B2340 | 36 | penguin back, eyes, noses, night ground |
| Chalk | base | #FAF7F0 | 247 | snow, ice, swan, polar bear, penguin belly, text areas |
| Marigold | base | #F2A900 | 172 | penguin neck patch, warmth, pictogram rug edge |
| Fern | base | #4C9A2A | 118 | leaves, river bank |
| Coral | base | #F07F6B | 159 | swan bill, quilt, human lips and inner mouth |
| Sky | base | #8FC1E3 | 182 | sky, water |
| Elephant | Midnight T55 | #7F828F* | 131 | Mama elephant |
| Calf grey | Midnight T62 | #A5A6AD | 166 | elephant calf, penguin chick down (T60 #A1A2AA) |
| Herd pale | Midnight T72 | #BCBCBF | 188 | Auntie and Grandma (background family) |
| Cygnet grey | Midnight T50 | #8A8D98 | 141 | cygnet down |
| Roo blue-grey | Sky S45 | #5B7A9A | 116 | Mama kangaroo |
| Joey grey | Sky S20 | #78A1C2 | 153 | joey |
| Sand | Marigold T50 | #F6D078 | 209 | desert ground (kangaroo) |
| Grass gold | Marigold T45 | #F6CC6C | 206 | dry savanna grass |
| Red earth | Coral S35 | #A55F5C | 116 | thin red-earth band (kangaroo) |
| Orangutan | Coral S30 | #B0635E | 121 | orangutan body |
| Orangutan hair | Marigold S40 | #9C731A | 117 | layered torn hair strips over the body |
| Ape face | Midnight T15 | #3C435A | 68 | orangutan face skin |
| Infant face | Coral T45 | #F4B5A7 | 198 | infant orangutan eye rings and muzzle |
| Otter brown | Coral S62 | #6C4650 | 83 | Mama sea otter body |
| Otter pale | Chalk S18 | #D2D1D0 | 209 | Mama sea otter head and face |
| Pup buff | Marigold S30 | #B18113 | 131 | sea otter pup natal fur |
| Deep water | Sky S40 | #6182A2 | 124 | water behind the swan, open sea band |
| Den shadow | Sky S65 | #445A79 | 87 | polar bear den interior |
| Leaf pale | Fern T60 | #B4D2A1 | 195 | rainforest leaves behind the orangutans |
| Leaf dark | Fern S45 | #366434 | 81 | tree trunk and a few deep leaves |
| Bear shade | Chalk S10 | #E4E2DE | 226 | the shadow side pieces of the polar bears |
| Night wall | Chalk S15 | #D9D7D6 | 215 | bedroom wall at night (text sits on it) |
| Floor | Marigold T60 | #F7D890 | 217 | home floor |
| Quilt light | Coral T40 | #F4AFA0 | 194 | quilt patches |
| Paper shadow | darker tint of the piece below, 1-2 px | per piece | | overlap edges |

\* Exact hex values are recipes computed by me from the lane colours. The person or agent who paints the paper may land a few points off; the eyedropper check at G5 allows lane colours plus their tints and shades, so a value is fine if it sits on a Chalk or Midnight mixing line from a lane colour.

**Skin and hair set (lane rule 3: drawn from life references, not from the palette; at least four tones, warm, to sit with Marigold and Coral).** PROPOSED: needs the Subject Expert's and the sensitivity reader's approval.

| Swatch | Hex | Used for |
|---|---|---|
| Skin 1 (deepest) | #3B2219 | spare (other family members in series titles) |
| Skin 2 | #5C3A28 | parent |
| Skin 3 | #7A4E33 | toddler |
| Skin 4 | #A06C4A | palms and soles of parent and toddler (real lighter palms on dark skin); spare tone |
| Skin 5 | #C99A72 | spare |
| Hair | #1F1714 | parent and toddler hair base |
| Hair shade | Midnight #1B2340 | inner pieces of coils and puffs, so hair has layered depth without shine |

Brand furniture (Paper #FBF6EC text panels, Ink #2F2A25 text) is outside the lane count and is the Book Designer's (lane rule 7).

## 2. Proportion grid and head-swap sheet (B4)

All characters drawn on one grid, parent-height = 10 units, so relative size is checkable:

```
units  PENG  ROO   ELE    OTTER  ORANG  SWAN  BEAR   PARENT TODDLER
10 -         ..    ____                              (o)
 9 -        (  )  /    \                             |  |
 8 -        |  |  | E  |~                            |  |
 7 -  (^)   |  |  \____/          (O)   _            |  |
 6 -  | |   | j|   |  |    ~~~    /|\  ( )~           |  |   (o)
 5 -  | |   |__|   c  |   =OTP=   |b|   \_/\         |  |   [ ]
 4 -  |c|    / \  (c)|            / \   ===         |  |   / \
     PENG/ROO/ELE/OTTER/ORANG/SWAN/BEAR are not to the same scale as the people:
     each spread is a close-up; this grid only fixes parent:baby ratios.
```

Baby-to-parent area ratios (area of the cut silhouette as drawn on its spread):

| Pair | Ratio target | Lane minimum 1:3 |
|---|---|---|
| Emperor penguin Papa : chick | about 1:10 (chick mostly tucked; head and upper body show) | pass |
| Red kangaroo Mama : joey (visible part) | about 1:8 | pass |
| African elephant Mama : calf | about 1:5 | pass |
| Sea otter Mama : pup | about 1:3.5 | pass, close: keep pup no bigger |
| Orangutan Mama : infant | about 1:5 | pass |
| Mute swan pen : each cygnet | about 1:12 | pass |
| Polar bear Mama : cub | about 1:4 | pass |
| Parent : toddler | about 1:3 (toddler about half the parent's standing height) | pass |

**Head-swap test (B4), done in words now and to be redone on the drawn sheet:** every head below has a different skull silhouette, nose or bill, ear form and eye position. No two share the round-head, button-nose, small-smile, blush-circle face. Blush circles are banned on everyone (see section 10, note 3).

| Character | Skull silhouette | Nose / bill / muzzle | Ears | Eye position |
|---|---|---|---|---|
| Emperor penguin | small, smooth, flows into neck, no forehead | long slim slightly down-curved bill | none visible | high, just behind the bill base, inside the black cap |
| Penguin chick | rounder, black cap with white face mask | short dark bill | none | inside the black cap edge |
| Red kangaroo | long wedge, deer-like | long muzzle, white muzzle stripe | tall, pointed, upright | mid-head, side-placed |
| African elephant | high domed head, big sloping forehead | trunk with two finger tips at the end | huge, shape like a rounded continent, lower edge pointed | small, low, near trunk base |
| Sea otter | flat broad head, blunt | short blunt muzzle, black nose pad, whisker slivers | tiny round nubs | forward-facing, wide apart |
| Bornean orangutan | high-crowned, small face in a big head of hair; female has **no cheek pads** | protruding muzzle, small nose | small, hidden in hair | close-set, deep under the brow ridge |
| Mute swan | small wedge on an S-curved neck | orange-red bill with black knob at the base (small knob on the pen) | none | in the black facial patch |
| Polar bear | long, low, Roman-nosed profile, long neck | long muzzle, black nose | small, round, set low | small, far forward on the head |
| Parent | adult oval, longer face, jaw | adult nose, short beard (if father; see section 9) | adult ear | at half head height |
| Toddler | round, big cranium, small lower face | small nose | small | below half head height (toddler proportion) |

## 3. Emperor penguin: Papa and chick (pages 4-5; also p2 map, p3, quilt)

**Construction.** Papa, side view: 9 shapes. (1) body: long teardrop, back in Midnight; (2) belly: Chalk long oval overlapping the front; (3) head cap: Midnight, flows into the back; (4) neck patch: Marigold comma behind the cheek, fading into a pale Marigold tint piece (5) on the upper breast (real: bright yellow-orange ear patch fading to pale yellow); (6) bill: slim, slightly down-curved, Midnight, with (7) a Coral strip on the lower mandible (real: pinkish-orange plate); (8) flipper: Midnight blade, hanging close to the body; (9) feet: Midnight, flat, toes forward, the chick standing on them. Eye: Midnight dot inside the cap (shape 10 counted with the cap). Brood fold: the lower belly piece overlaps the chick's back as a separate Chalk flap with a Chalk S12 paper-shadow edge.
- Height: Papa about 4.3 head-heights tall (head = cap plus bill base).
- Chick (newly hatched to a few weeks old): 5 shapes. (1) down body, Calf grey (Midnight T60 #A1A2AA), torn edge for fluff; (2) black cap Midnight; (3) white face mask Chalk (real: emperor chicks have a black head with white face patches); (4) short dark bill; (5) eye dot. Chick head about 1/2 of its body height.
- Edges: cut edges on adults; torn edge on chick down only.

**Palette.** Midnight, Chalk, Marigold (and Marigold T50 for the breast fade), Coral (bill strip), Calf grey. Ground: Chalk ice, Sky sky.

**Expressions (5, lane-limited).** 1 eyes open, head level; 2 head tilted down towards the chick; 3 bill open (calling); 4 eyes closed (resting); 5 chick: head up out of the fold, bill open.

**Turnaround notes.** Front: belly is a tall Chalk oval with Midnight edges, Marigold patches showing on both sides of the neck. Three-quarter: the main storyboard view is **side**, not front (B7). Back: all Midnight except the Marigold patch edges; chick hidden. Feet always flat on the ice; Papa never lifts the chick into the air.

**Distinguishing marks.** Marigold neck patch (never orange-red all over); Coral strip only on the lower bill; chick always grey down with a black-and-white head, never yellow.

**Accuracy notes.** The male broods the newly hatched chick on his feet under a skin fold until the female returns (`fact-check-v1.md` #1; Australian Antarctic Program; Animal Diversity Web). A newly hatched chick is small and sparsely downed; show only head and upper body out of the fold. No mother, no predator, no blizzard (manuscript art note). References: section 13 and `references.md` R20-R23.

**How it avoids the blacklist.** B1/B2: flat cut pieces, no light falloff, no specular spot on the belly or bill. B3: eye dot is about 1/12 of head height, no catchlight. B4: bill and cap silhouette are unique in the book. B8: no feather texture; the only texture is the shared paper fibre. B10: two feet, one flipper visible per side, no extra toes (three forward toes as one cut foot shape).

## 4. Red kangaroo: Mama and joey (pages 6-7; p2, p3, quilt)

**Construction.** Mama, side view: 11 shapes. (1) torso: upright pear; (2) tail: long thick taper, as long as the torso, touching the ground; (3) big hind leg: long thigh shape; (4) long hind foot flat on the ground; (5) small forearm with a paw (five-digit paw read as a small mitten at this scale: see section 10 note 1); (6) head: long wedge; (7) ears: two tall pointed ears (one shape each, count 7a and 7b); (8) white muzzle stripe: Chalk sliver from mouth corner towards the eye (real: red kangaroos have black and white patches on the sides of the muzzle); (9) small Midnight muzzle patch above the stripe; (10) pouch opening: one curved cut line in Roo blue-grey S20 (a darker sliver, not a drawn line); (11) eye dot.
- Mama about 4 head-heights to the shoulder, about 5.5 with ears.
- Joey (6-8 months, old enough to look out): 5 shapes visible: head with ears (one piece), muzzle stripe, one forepaw over the rim, the other forepaw, eye dot. Joey head about 2/5 of Mama's head length.

**Palette.** Mama: Roo blue-grey (Sky S45 #5B7A9A). Joey: Joey grey (Sky S20 #78A1C2). Muzzle stripe Chalk, muzzle patch Midnight. Ground: Sand (Marigold T50) with a thin Red earth band (Coral S35) at the base of the spread.

**Why blue-grey, not red:** in red kangaroos the males are usually red-brown and many females are blue-grey (Australian Museum, R30). Our Mama is a female, so she is blue-grey. This also keeps her apart from the orangutan's warm coat. If the Subject Expert prefers a red female (some are), use Coral S35 and lighten the ground so the greyscale test still passes.

**Expressions.** 1 eyes open, ears up; 2 head bent down to the joey; 3 ears turned (one forward, one back); 4 eyes closed; 5 joey: peeking (head out) and tucked (only ear tips showing) for the "Peek out, tuck in" beat.

**Turnaround notes.** Side is the hero view; three-quarter shows both ears and the pouch rim; front shows the pouch as a central curve, ears in a V; back shows the tail and the thick base. Mama's tail always touches the ground (her tripod).

**Distinguishing marks.** Chalk muzzle stripe; long tail resting on the ground; joey only from the chest up.

**Accuracy notes.** Older joeys have heads and feet poking out; pouch exit for good around 235 days (`fact-check-v1.md` #2; Australian Museum; SDZWA). Arid and semi-arid mainland Australia: sand and red earth, a low saltbush shape at most. No eucalyptus forest, no koala.

**Blacklist.** B3: eye dot small, set at the side of the long head. B4: deer-like wedge head, not a round cute face. B10: two hind feet, two forearms, two ears, one tail; joey shows two forepaws.

## 5. African savanna elephant: Mama, calf, Auntie and Grandma (pages 8-9; p2, p3, quilt)

**Construction.** Mama, side view: 10 shapes. (1) body: big rounded block, back dips slightly in the middle (real: African savanna elephants have a concave back); (2) head: high dome; (3) ear: large, shaped like a rounded continent with a pointed lower lobe; (4) trunk: long taper ending in two "fingers" (two small cut points at the tip, real African trait); (5) tusk: short, slim, Chalk (females have thinner tusks); (6-9) four legs as columns, two near (full tone) and two far (one paper-shadow step darker); (10) tail: thin, with a torn-edge tuft. Eye: small dot low near the trunk base.
- Calf (young, under a year): 9 shapes; no tusks showing (tusks erupt later), bigger ears relative to head, rounder forehead, a little torn-edge fuzz piece along the back (calves are hairier).
- Auntie: like Mama, slightly smaller, in Herd pale.
- **Grandma (clearly older):** like Mama in size, in Herd pale, plus three age marks: (a) a hollow at the temple (a small darker cut piece above the eye), (b) a torn notch in the ear edge, (c) a longer, slightly worn tusk. Head carried a little lower.

**Palette.** Mama Elephant (Midnight T55 #7F828F); calf Calf grey (#A5A6AD); Auntie and Grandma Herd pale (#BCBCBF), so the main pair reads first and the family reads as one background mass. Tusks Chalk. Ground Grass gold (Marigold T45); sky Sky T50 (#C4DCEA).

**Expressions.** 1 eyes open, ears relaxed; 2 head lowered to the calf, trunk resting on the calf's back; 3 ears spread (attentive, never charging); 4 eyes closed; 5 calf: trunk raised a little, mouth open ("rumble").

**Turnaround notes.** Side: hero. Three-quarter: one ear forward, trunk curving towards the viewer. Front: ears as two big wings, trunk down the middle (use only on p3 vignette, small). Back: rounded rump, tail, ear edges.

**Distinguishing marks.** Mama: unmarked ear. Grandma: torn ear notch, temple hollow, longer tusk. Calf: no tusks, back fuzz.

**Accuracy notes.** Related females and young, multi-generational, matriarch-led; aunts and grandmothers help (allomothering); rumbles; trunk touch (`fact-check-v1.md` #3a-3c; SDZWA; ElephantVoices; National Geographic). Savanna, not forest: no rainforest leaves; no "generic Africa" sunset or acacia silhouette (B15). Ear shape and two trunk fingers distinguish African from Asian elephants (R40-R41).

**Blacklist.** B4: elephant keeps its own skull; Grandma looks old. B8: no wrinkle rendering; at most two cut wrinkle slivers at the trunk base in a paper-shadow tint. B10: four legs each, one trunk, two tusks on adults (one visible in side view), none on the calf.

## 6. Sea otter: Mama and pup (pages 10-11; p2, p3, quilt)

**Construction.** Mama, floating on her back, side view: 10 shapes. (1) long body: soft log shape lying flat on the water line; (2) head: broad, flat, blunt, in Otter pale; (3) muzzle: blunt, slightly paler; (4) nose pad: Midnight; (5) whiskers: three very thin Chalk slivers each side (fine cuts, as in Chinese paper-cutting; counted as one shape group); (6) small round ear nub; (7) forepaws: small, folded on the pup (paws, not hands); (8) hind flippers: broad, webbed, raised out of the water at the tail end; (9) flat tail; (10) eye dot.
- Pup: 6 shapes: round woolly body (torn edge all round, real natal fur is fluffy and makes pups float), head, muzzle, nose dot, eye dot, one paw. Pup lies along Mama's chest, head towards her chin.

**Palette.** Mama body Otter brown (Coral S62 #6C4650), head Otter pale (Chalk S18 #D2D1D0); pup Pup buff (Marigold S30 #B18113). Water Sky with a Deep water band (Sky S40) below.

**Expressions.** 1 eyes open, head lifted to look at the pup; 2 eyes closed (resting); 3 mouth open; 4 head tilt; 5 pup: eyes closed, asleep on Mama.

**Turnaround notes.** The otter is always on her back on the water for this book. Side (hero) shows the whole float line. Three-quarter from slightly above water level only (no aerial view, lane 1). Front: head and paws hugging the pup. Back: the dark back is under water; not used.

**Distinguishing marks.** Pale head on a dark body (older adult trait); hind flippers up; pup always on the chest.

**Accuracy notes.** Mother supports the pup on her chest while floating on her back; North Pacific (`fact-check-v1.md` #4; Aquarium of the Pacific; NPS; DOI). Calm water only. Floating is mimed by the toddler on dry land (vignette). Reference photos R50-R52.

**Blacklist.** B2: no shine on the wet fur or nose. B5: no reflections, no sparkle on water. B8: fur shown only by torn edges on the pup, not drawn hairs. B10: four limbs (two paws, two hind flippers), two ears, whiskers in the same count each side.

## 7. Bornean orangutan: Mama and infant (pages 12-13; p2, p3, quilt)

**Construction.** Mama, climbing, side-three-quarter view: 12 shapes. (1) body: pear shape; (2) head: high-crowned; (3) face: Ape face, protruding muzzle, **no cheek pads** (adult females lack the flanges of adult males); (4) long upper arm and (5) forearm reaching up to grip; (6) hand: long fingers hooked round the trunk, thumb short; (7) second arm; (8) short legs, (9) hand-like foot gripping the trunk, opposable big toe; (10-11) torn-edge hair strips: two layers, Orangutan and Orangutan hair, hanging down from arms and back (long hair is the orangutan's look); (12) eye dots (close-set, deep).
- Arm span about 1.5 x standing height (long arms, short legs).
- Infant: 7 shapes: body, head, Infant-face eye rings and muzzle (pale rings round the eyes and mouth are an infant trait), two arms clasping Mama's side, one foot gripping her hair, eye dots. Infant clings to Mama's **side or tummy**, never hangs by its hands (`fact-check-v1.md` #5a).

**Palette.** Body Orangutan (Coral S30); hair strips Orangutan hair (Marigold S40) layered over it so the coat reads orange-red rather than pink; face Ape face (Midnight T15); infant face Infant face (Coral T45). Background Leaf pale with a narrow Leaf dark trunk.

**Expressions.** 1 eyes open, looking up the tree; 2 head turned down to the infant; 3 mouth open; 4 eyes closed; 5 infant: head turned to the viewer (three-quarter, not front), eyes open.

**Turnaround notes.** Side: climbing. Three-quarter: hero. Front: sitting, infant on tummy (p3 and quilt use this). Back: long hair strips, infant's arms showing round her side.

**Distinguishing marks.** Female: no cheek pads, no throat sac. Infant: pale eye rings.

**Accuracy notes.** Infant clings to stomach, side or back as she moves through the trees; carried up to about age 5; Borneo only, lowland rainforest (`fact-check-v1.md` #5a; Orangutan Foundation International; ADW). "Gripping hair" rests on one source (#5b, Columbus Zoo): the infant's foot in her hair is allowed, the art must not depend on it. References R60-R62.

**Blacklist.** B4: muzzle and high crown, not a cute ape face. B10: count fingers (four plus thumb) on every visible hand, toes on every foot, including the opposable big toe. B14: no vines with flowers, no glowing jungle; leaves are 6-8 big flat Fern shapes only.

## 8. Mute swan: pen (Mama) and cygnets (pages 14-15; p2, p3, quilt)

**Construction.** Pen, swimming, side view: 9 shapes. (1) body: boat shape on the water line; (2) neck: S-curve, held gracefully; (3) head: small wedge; (4) bill: Coral, (5) black knob at the bill base, **small** (the cob's is bigger; ours is the pen), (6) black facial patch from bill to eye; (7) and (8) wings: two raised, cupped wing pieces, slightly lifted around the cygnets (real behaviour: back feathers and wings lifted to hold cygnets); (9) tail point. Eye dot inside the black patch. Feet under water, not shown.
- Cygnets: 2 or 3, each 4 shapes: torn-edge downy body, head, dark grey bill (Midnight T30 #5E6375), eye dot. They sit in the back feathers between the raised wings.

**Palette.** Pen Chalk, wing undersides Bear shade (Chalk S10); bill Coral; knob and face patch Midnight. Cygnets Cygnet grey (Midnight T50). Water Deep water directly behind the swan so the white swan passes the greyscale test (Chalk 247 vs Deep water 124); Sky in the distance; Fern bank.

**Expressions.** 1 eyes open, neck high; 2 head turned back towards the cygnets; 3 bill slightly open; 4 eyes closed; 5 cygnets: heads up out of the feathers.

**Turnaround notes.** Side: hero. Three-quarter: neck curving towards the page turn. Front: neck straight, wings lifted on both sides; cygnets peeking between. Back: tail and raised wings like a cupped boat.

**Distinguishing marks.** Coral bill with a small Midnight knob; raised wing cup; cygnets grey, never yellow.

**Accuracy notes.** Small cygnets ride mainly on the mother's back; the cob carries them only sometimes (`fact-check-v1.md` #6; Scottish Wildlife Trust; Swanlife). Cygnets are grey at hatching (Swan Lifeline). Mute swan bill is orange with a black base knob, distinguishing it from whooper and Bewick's swans (yellow and black bills) (R70-R72). A European river with a plain bank: no castle, no city skyline.

**Blacklist.** B5: no reflection or shimmer on water. B6: water is flat bands of Sky and Deep water, not a gradient. B10: two wings, one neck, cygnets with one head each (count heads against bodies).

## 9. Polar bear: Mama and cub (pages 16-17; p2, p3, quilt)

**Construction.** Mama, curled on her side in the den: 9 shapes. (1) body: long curved bean; (2) head: long, low, Roman-nosed; (3) long neck section (polar bears have long necks); (4) small round ear, set low; (5) black nose; (6) big front paw (curled round the cub); (7) hind leg; (8) shadow-side body piece in Bear shade; (9) closed-eye sliver. Cub: 6 shapes: round body, head with shorter muzzle, ear, nose, paw, closed-eye sliver; curled against Mama's chest.

**Palette.** Bears Chalk with Bear shade; nose Midnight. Den interior Den shadow (Sky S65 #445A79); outside the den mouth Midnight night with small torn Chalk snowflakes; snow drift outside Chalk.

**Expressions.** 1 eyes open, head resting; 2 eyes closed (main); 3 mouth open (yawn, cub); 4 head tilt; 5 cub: yawning, eyes closed.

**Turnaround notes.** Side: hero (curled). Three-quarter: head raised (p3, quilt). Front: used small on the map. Back: a long white curve.

**Distinguishing marks.** Roman-nosed long head and low small ears; snow only outside the den mouth.

**Accuracy notes.** Pregnant females dig a snow den; the den stays near freezing while outside is about -40°F; it is only big enough for the mother to turn around; a narrow tunnel entrance (`fact-check-v1.md` #7; USFWS; Polar Bears International). Snow falls outside, never inside. Arctic only (opposite pole to the penguins). References R80-R82.

**Blacklist.** B1/B2: no glossy fur, no rim light in the den mouth. B5: the den mouth is a flat Midnight shape, no glow, no light shaft. B10: count paws visible; cub has one head and four legs when shown whole.

## 10. Human family: parent and toddler (pages 18-24; toddler also in every action pictogram)

**Decision needed first (not mine).** The manuscript does not name the closing parent. Writer's G3 open issue 4: Papa now appears on one animal spread only. **I recommend a father** to balance six animal mothers, and have drawn the sheet for him; a mother variant is listed so either can be built. The Subject Expert and Head of Operations decide.

**Parent (father, recommended).** 13 shapes. Head about 1/7 of body height (lane 1). (1) head: adult oval, longer face; (2) hair: short tapered coils as 3 layered cut pieces (Hair, Hair shade), the outline bumpy, never a smooth cap; (3) short beard: one cut piece with a bumpy torn edge, Hair colour; (4) ear; (5) neck; (6) torso in a plain Fern shirt (no logo, no print); (7) arms, two pieces each (upper and fore); (8) hands; (9) trousers Midnight T30 (#5E6375); (10) bare feet, Skin 2 with Skin 4 soles; (11) eye dots; (12) nose: a single small darker skin piece; (13) mouth: Coral S50 (#865156) cut shape, open or closed.
- Skin 2 #5C3A28; palms Skin 4.
- **Mother variant:** same construction; hair as a high puff or short locs (3-4 layered pieces), no beard, plain Fern top.

**Toddler (about 2 years).** 12 shapes. Head about 1/4 of body height (lane 1). (1) head: round, large cranium, small lower face; (2-3) hair: **two puffs**, each built from 3-4 layered torn-edge pieces with Hair shade showing between them, so the coil texture reads as hair (lane rule 3); a small band at each puff base in Marigold; (4) ear; (5) torso: Marigold tee by day, Sky T50 pyjamas with Chalk dots at night; (6) short trousers Midnight T30 by day; (7) arms; (8) hands; (9) legs, short and round; (10) bare feet; (11) eye dots; (12) mouth Coral S50.
- Skin 3 #7A4E33; palms and soles Skin 4.
- Gender is not stated in the text; puffs are a common style for any toddler, but many readers will read the child as a girl. That is fine; flagged so it is a choice.

**Hands (section-wide rule, B10).** At print sizes over 0.5 in (hand length), hands are cut with four fingers and a thumb, every time. Under 0.5 in (the action pictograms, the p3 vignettes) hands are one mitten shape with a separate thumb notch, as a stated model-sheet convention. **The Subject Expert must confirm this convention passes B10**; if not, every hand gets five digits at every size.

**Expressions (5 each).** Parent: 1 calm, eyes open; 2 laughing (open mouth, head back); 3 eyes closed, cheek on toddler's head; 4 surprise (open mouth, raised head); 5 sleepy-soft (eyes half closed: lower lid sliver). Toddler: 1 happy, open mouth; 2 concentrating (mouth closed, head tilted); 3 laughing; 4 yawning; 5 asleep (closed-eye slivers). Expression comes from the mouth shape, eye open/closed and head angle only; no eyebrows, no blush.

**Turnaround notes.** Front, three-quarter, side and back for both, with the hair built from the same pieces in every view (back view of the toddler: two puffs and the parting). Most spreads use side and three-quarter views.

**Distinguishing marks.** Parent: beard (father), Fern shirt. Toddler: two puffs with Marigold bands, Marigold tee by day, dotted Sky pyjamas at night.

**Accuracy and respect notes.** Natural hair drawn as hair (coils, puffs), from life references (R90-R93). Lighter palms and soles. Modern home with no country markers: plain furniture, no flags, no maps of a country, no cultural costume (concept). The sensitivity read by a person of African heritage is planned at G4 and is **not done** (open issue in the submission).

**Blacklist.** B3: eyes are small dots at the right height, no catchlights. B4: parent's long adult face and beard vs toddler's round head; neither shares a face with any animal. B10: fingers and toes counted (see hands rule). B15: no stereotyped clothing or props.

**Note 3 (Coral and cheeks).** Lane 1 lists Coral for "cheeks of the human family". I will not cut cheek circles: blush circles are a named B4 tell, and on deep skin tones they look pasted on. Coral is used for lips and open mouths, the quilt and flowers. This uses the lane's hex values exactly; it only narrows where Coral goes. Flagged for the Group Chief Illustrator in the submission.

## 11. The action pictogram toddler

The action pictogram on every animal spread (lane 1 composition rule) is **the same toddler** as on 18-24, at small size, on the family's oval rug (Fern T60 with a Marigold edge piece), so a child meets the toddler seven times before the turn. Pictograms are 7 poses: waddle (arms stiff at sides), hop (feet together, both off the rug by a sliver, no furniture nearby), swing your trunk (one arm hanging down from the nose), lie on your back (on the rug), hold on tight to me (hugging a pair of adult legs or an adult arm, cropped), flap (standing, arms out), yawn (sitting, arms up). Every pose is on the rug, none on a bed or sofa (G3 change 8b).

## 12. Continuity list (page by page)

| Page | Characters | What must stay the same | What changes here |
|---|---|---|---|
| Cover | Mama polar bear, cub (outside the den, on snow) | same as 16-17 model sheet | outside the den: Midnight sky, torn Chalk flakes |
| p1 | Papa penguin, chick, small (design spec section 6) | same as 4-5 | |
| p2 | seven baby animals as map markers | same silhouettes as their spreads, small | |
| p3 | seven pairs, small | each pair matches its spread's model sheet; same colours | |
| 4-5 | Papa penguin, chick; toddler pictogram (waddle) | chick on Papa's feet under the fold | |
| 6-7 | Mama kangaroo, joey; pictogram (hop) | joey head and paws over the rim; Mama blue-grey | |
| 8-9 | Mama elephant, calf, Auntie, Grandma; pictogram (trunk) | Grandma's ear notch and temple hollow; calf has no tusks | |
| 10-11 | Mama otter, pup; pictogram (lie on back) | pup on chest; Mama's pale head | |
| 12-13 | Mama orangutan, infant; pictogram (hug the grown-up) | infant on side or tummy, not hanging | |
| 14-15 | pen, 2-3 cygnets; pictogram (flap) | same cygnet count all spread; small bill knob | |
| 16-17 | Mama bear, cub; pictogram (yawn) | snow only outside | night begins: Midnight ground from here |
| 18-19 | parent, toddler | toddler in Marigold tee, two puffs; parent Fern shirt; rug is the pictogram rug | daytime to evening window colour |
| 20-21 | parent, toddler | same clothes as 18-19 | |
| 22-23 | parent, toddler in bed; quilt with 7 pairs | quilt pairs match p3 silhouettes; the same 7 pairs in the same order (penguin, kangaroo, elephant, otter, orangutan, swan, polar bear, reading left to right, top to bottom) | toddler now in dotted Sky pyjamas; puffs same |
| 24 | toddler asleep, quilt | same pyjamas, same quilt order | lamp off, one small Marigold nightlight shape |

Which hand holds what: 18-19 parent carries the toddler on the **left** hip in all views; 20-21 the toddler's arms go round the parent's neck, right arm on top; 22-23 the parent's right hand rests on the quilt, not on the child's face.

## 13. Reference links used for these sheets

Full list with what each is for: `art/references.md`. Every animal behaviour also has the fact-check sources in `research/fact-check-v1.md`. I found and listed photos through web search; I could not look at the pictures themselves (my web tools return page text), so a person must open each reference and confirm it shows what the list says before it is used for drawing (open issue in the submission).
