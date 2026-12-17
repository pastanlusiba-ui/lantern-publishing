# Visual lanes for the first eight books

Owner: Group Chief Illustrator. Date: 2026-12-13. Status: group standard, in force from today for G4 and G5.
Applies to: the company Illustrators and Book Designers of Little Ones, Picture Books, Heart, Comics, Play, Discover, Learning and Stories, and the company Subject Experts and Heads of Operations who review their work.

## Why this exists

Mr P, 13 Dec 2026: "Ensure that we don't get the monotonous AI designs, so all employees must do their job."

Two risks follow from that instruction:

1. **The AI-default look.** Image tools drift towards one glossy, soft, backlit, big-eyed picture. Buyers recognise it, reviewers call it out, and the Play and Faith concepts already list "AI-looking art" as a buyer complaint.
2. **Group sameness.** If eight companies use the same tools with the same prompts, eight books come out looking like one book.

So each first book gets a **visual lane**: a medium to emulate, a fixed palette, line, texture, composition and character rules, and a list of what it must not look like. No two lanes share a medium or a palette. Each lane is named by technique and historical tradition only, never by a living illustrator.

## How to use this standard

- The company Illustrator builds the model sheet, style frame and storyboard **inside the lane** before any page art.
- The company Book Designer sets type and layout to match the lane's lettering notes, within the brand guide (`hq/policies/brand.md`).
- The company Subject Expert and Head of Operations check the blacklist (section 1) and the lane (section 2) before giving `APPROVED FOR HQ` at G4 and G5.
- I check the same things at HQ. A submission that breaks its lane, or shows three or more blacklist tells on one spread, is RETURNED.
- A lane can change only with my written agreement, logged in the title folder as `visual-lane-change.md` with the reason. Changing the brand (logo, name font, brand colours) still needs Mr P.

## Rules that apply to every lane

1. **No living artist's style.** Never name a living illustrator, studio or franchise in a prompt, brief, file name or review. Name the technique and the tradition. Dead artists are not needed either: name the tradition, not the person. (`hq/policies/ai-and-rights.md`)
2. **Palette is a hard limit.** Final art uses the lane's hex values plus tints (mixed with the lane's light colour) and shades (mixed with the lane's dark colour). No other hues. Skin tones are the one exception: see rule 3.
3. **Skin and hair are drawn from life references, not the palette.** Each lane keeps its own skin set on the model sheet (at least four tones, chosen to sit inside the lane's colour temperature). Textured hair is drawn as hair (coils, puffs, locs, braids), never a smooth helmet.
4. **No lettering inside AI-generated art.** All words are live text set by the Book Designer, or hand-lettered by the Illustrator as a separate vector layer that is checked letter by letter. (Learning: no letters in art at all, because signs count as text for the decodable check.)
5. **Model sheets come first.** Every recurring character has a turnaround (front, three-quarter, side, back), five expressions, and a proportion grid before G4.
6. **Log everything.** Every generated image, the tool, the prompt summary and what a person or agent changed goes in the title's `ai-log.md`. Lane checks do not replace disclosure.
7. **Brand furniture is shared, not part of the lane.** The lantern mark, Paper (#FBF6EC) text panels and Ink (#2F2A25) text appear in many books. They do not count against the lane's palette and must not be recoloured to fit it.

## Prompt hygiene (for any agent driving an image tool)

- Describe the **process**: "cut paper shapes with visible torn and scissor edges, flat colour, no gradients", not "cute, beautiful, highly detailed, 4k, trending".
- Ban the defaults in every negative prompt: "3D render, CGI, glossy, plastic, subsurface skin, bokeh, lens flare, rim light, volumetric light, depth of field, gradient sky, sparkles, text, letters, watermark".
- Never use "Pixar", "Disney", "Ghibli", "storybook style", "children's book illustration" or any artist's name. These words pull every tool towards the same look.
- Lock the palette after generation: reduce the image to the lane's colours (posterise or recolour), then repair by hand. An image that only looks right before palette-locking is not in the lane.
- Add texture from the lane's own texture library (scanned or procedurally made paper, brush, grain, halftone), the same files across the whole book, so texture is consistent rather than random per image.

---

## 1. The AI-default look: blacklist

Each tell is concrete and checkable. The reviewer opens each spread at 100% and at 300% zoom and checks every item. Record the result on the G4/G5 checklist (section 4).

| # | Tell | What it looks like | How the reviewer checks it |
|---|---|---|---|
| B1 | Glossy 3D or animated-film rendering | Rounded volumes lit like a CGI film, soft ambient occlusion in creases, objects that look like toys | Squint: if forms read as sculpted solids with smooth light falloff rather than flat shapes, lines or brush marks, fail. Except Discover planets, which may show one lit side (see lane 6). |
| B2 | Waxy or plastic skin, plastic sheen | Skin and fur with a smooth gradient and a white specular highlight on cheeks, noses, eyes, horns, shells | Zoom to 300% on faces and shells. Any white "shine" spot or smooth airbrushed gradient on skin, fur or shell fails. |
| B3 | Huge sparkly eyes | Eyes over one third of face height, several white catchlights, star or sparkle highlights, glassy irises | Measure eye height against the model sheet's proportion grid. More than one catchlight per eye, or any star highlight, fails. |
| B4 | Same rounded-cute face on everyone | Every character has the same round head, button nose, small smiling mouth and blush circles, whatever species or age | Put all characters' heads side by side on one sheet. If you could swap heads between two characters without anyone noticing, fail. Adults must look like adults; animals must keep their own skull shape. |
| B5 | Bokeh, haze and backlit glow | Blurred background discs, golden-hour backlight, rim light outlining every character, volumetric light shafts, fog | Look for any blur, any circular light disc, any glowing outline around a character. All fail. Depth is shown with overlap, scale and colour, never camera blur. |
| B6 | Teal-orange or purple-pink gradient grading | The whole picture tinted orange in lights and teal in shadows, or skies that fade purple to pink | Eyedropper 10 points across the sky and shadows. Any smooth multi-hue gradient fails. Any colour outside the lane palette (plus tints, shades, skin set) fails. |
| B7 | Centred, symmetrical composition on every page | Main character dead centre, facing out, same distance, on most spreads | Lay out the whole storyboard as thumbnails. Count spreads with the hero centred and front-facing. More than 1 in 4 fails. |
| B8 | Over-detailed fur, feathers, grass or leaves | Every hair rendered, photo-real texture on stylised animals, foliage noise filling every gap | Does the detail level match the lane's line and texture rules? Texture that the lane does not allow, or detail that competes with the character, fails. |
| B9 | Random text glyphs | Letter-like marks on signs, books, buses, shirts, flags, labels | Zoom to every sign, page, label and fabric. Any glyph-like mark not set by the Book Designer fails. |
| B10 | Hand, foot and anatomy errors | Six or four fingers, fused fingers, extra toes, two left feet, wrong number of legs, horns or eyes, a tail that starts in the wrong place | Count fingers and toes on every hand and foot in every image. Count animal legs, horns (Kinyo: three), and check joints against a real reference. Any error fails. |
| B11 | Melted or impossible objects | Chairs with 3.5 legs, bus wheels that do not touch the road, cups merging into hands, rings of Saturn passing through the planet wrongly | Trace each object's outline; check contact points and overlaps. |
| B12 | Inconsistent characters | Clothes, markings, hair, colour or size change between spreads | Compare every appearance with the model sheet. Kinyo's colour changes only where the script says so. |
| B13 | Over-polished, even finish | Every edge equally sharp, every area equally finished, no visible process (no stroke, cut, grain or line weight variation) | Pick three random 2 cm squares at 300%. Each must show the lane's process mark (torn edge, brush stroke, pencil grain, halftone dot, cut line). If they look like smooth vector or digital airbrush where the lane needs marks, fail. |
| B14 | Generic "fantasy storybook" props and settings | Mushrooms, fairy lights, floating particles, cosy cottage windows, rainbow sheen, glitter | None of the eight books needs these. Any of them without a script reason fails. |
| B15 | Wrong place, wrong culture | "Generic Africa", mixed-continent animals, costume clichés, brand logos, real slogans | Check against the concept's accuracy notes and the Subject Expert's references. |

**Scoring.** Any B9, B10, B11 or B15 on any page: RETURNED (these are errors, not style). Otherwise, three or more different tells on one spread, or the same tell on more than a quarter of spreads: RETURNED.

---

## 2. The eight lanes

Each lane lists: medium, palette, line, texture, composition, characters, lettering, traditions to study, and what it must not look like.

---

### Lane 1. Little Ones: *Big Love, Little One* (18 months to 3 years)

**Medium:** cut-paper collage. Flat shapes cut and torn from hand-coloured paper, layered with small offsets, no outlines. Shapes are big, simple and overlap with a slight paper-shadow edge (a hard, 1-2 px offset in a darker tint, never a soft drop shadow).

**Why it fits:** toddlers read silhouettes and strong figure-ground contrast first. Cut shapes give each animal a clear outline without line art, and paper texture makes a KDP paperback feel more tactile than glossy AI art.

**Palette (6):**

| Role | Hex |
|---|---|
| Midnight (deep ground, night, polar dark) | #1B2340 |
| Chalk (snow, light ground, highlights) | #FAF7F0 |
| Marigold (warmth, love, sun, beaks) | #F2A900 |
| Fern (leaves, rainforest, river bank) | #4C9A2A |
| Coral (cheeks of the human family, flowers, the quilt) | #F07F6B |
| Sky (water, sky, ice) | #8FC1E3 |

Animals in their real colours are built from these plus tints and shades (penguin: midnight and chalk with a marigold neck patch; elephant: midnight tinted with chalk to grey; orangutan: coral shaded towards midnight). Every spread keeps a **strong value contrast**: the main animal pair must pass a greyscale test (convert to greyscale; the pair must stand clear of the ground).

**Line:** none. Edges are the paper's cut or torn edge. Eyes are solid midnight dots or small ovals with no catchlight, or a single tiny chalk dot at most.

**Texture:** one paper-fibre texture and one torn-edge brush, used on every spread. Slight colour variation inside each paper piece, as if coloured with a broad brush before cutting. No gradients.

**Composition:**
- One parent-and-baby pair per spread, large: the pair fills 40-60% of the spread.
- Plain or two-band ground (sky and land, water and ice). No busy background.
- The pair sits on the page with the less text; the text page stays calm (Chalk or a pale tint).
- Page-turn rhythm: alternate pair on the left, then on the right, so the toddler's eye moves.
- The action prompt ("Can you waddle?") gets one small cut-paper pictogram of the action, same size and place every spread.
- Eye level: the baby animal's eye level, close up. No aerial views.
- Spread 16-17 (polar bear) begins the turn to night: Midnight takes over the ground from here.

**Characters:**
- Real species, real proportions simplified into 5-12 shapes each. Baby is clearly smaller than parent (at least 1:3 by area).
- No clothes, no human expressions on animals beyond closed eyes, open mouth and head tilt.
- Human family: Black parent and toddler, built from the same cut shapes, with hair cut as layered textured shapes (puffs, coils), not a smooth cap. Toddler head about 1/4 of body height; parent head about 1/7.

**Lettering:** text is the brand body face, very large (26 pt plus per concept), set by the Book Designer on calm Chalk areas. The refrain "Big love, little one." is in the same place every spread. No hand lettering inside art.

**Traditions to study:**
1. Polish *wycinanki* folk paper-cutting (layered colour cut-outs).
2. Chinese *jianzhi* paper-cutting (bold silhouette, positive and negative space).
3. Early-20th-century lithographed nursery picture cards and 1920s European constructivist picture books (flat shapes, few colours, strong design).

**Must not look like:** glossy plush toys; soft pastel watercolour nursery art; round "kawaii" animals with identical faces (B4); any gradient sky; outlined cartoon animals; anything that could be Lane 7 (ink line plus flat colour).

---

### Lane 2. Picture Books: *Hippo Goes to Bed at Breakfast* (3-7)

**Medium:** opaque gouache with visible brush and dry-brush marks. Stylised, flat-ish forms painted in solid areas, with brush texture showing at edges and in grass, water and mud. Water is drawn as patterned bands and ripples, not reflections.

**Why it fits:** gouache gives a big, matte, funny hippo with real weight, and the colour can move across the day (dawn, day, dusk, night) inside a fixed palette.

**Palette (6):**

| Role | Hex |
|---|---|
| River mud (banks, ground, hippo shading) | #8A5A3B |
| Hippo mauve (Hippo's body) | #8C7A8F |
| Papyrus (reeds, grass, fig leaves) | #7A9A3A |
| Dawn coral (sunrise, sunset, Hippo's pink inner mouth and ears) | #E9825A |
| Night indigo (night sky, deep water) | #2E3159 |
| Sun cream (daylight sky, highlights, ibis and weaver accents) | #F4E3B5 |

Time of day is shown by which colour dominates: night = Night indigo; dawn and dusk = Dawn coral; day = Sun cream; underwater = Papyrus shaded towards Night indigo. One colour leads per spread.

**Line:** no outline. Edges are brush edges. Small dark accents (eyes, nostrils, weaver nests, monkey fingers) in a dry, broken brush stroke in shaded Night indigo or River mud.

**Texture:** visible bristle marks, dry-brush scumble on mud and grass, a slight paper tooth. One brush set for the book.

**Composition:**
- Strong horizontals: the river is a band across most spreads. Hippo is a big low mass.
- Viewpoint mostly at water-surface level, so Hippo's eyes and nostrils sit just above the line (the true hippo pose).
- Split-level spreads (above and below the water) for spreads 8-9.
- Noise spreads (3-7) get busier, each adding one animal group; spread 7 is the loudest and fullest; spread 8 is the emptiest (quiet green water, one fish).
- Page turns land jokes: Hippo's huge "SHHH" mouth is a page-turn reveal; the tiptoeing hippo (spread 12) is a full-spread gag.
- White space in the noise words' areas: the Book Designer places live-text noises in calm sky or water.

**Characters:**
- Hippo: one big rounded barrel, short legs, tiny ears, eyes and nostrils on top of the head, head about 1/3 of body length. Expressive through eyelids and mouth only.
- Birds, monkeys and elephants keep real silhouettes (hadada long curved bill; weaver small and yellow-accented using Sun cream shaded towards Dawn coral; vervets with dark faces). No two species share a face.
- No clothes, no props.

**Lettering:** body text in the brand body face. Noise words (*HAA-HAA-HAAA!*, *PFFFRRT!*) are live text, set larger by the Book Designer in a brush-feel arrangement (size and rotation only, no new font without the Chief Book Designer).

**Traditions to study:**
1. Ancient Egyptian tomb and papyrus paintings of Nile life (flat hippos, birds and reeds in bands).
2. Mid-20th-century gouache picture-book painting (matte opaque colour, simplified forms).
3. Japanese woodblock water and wave patterns (stylised water in bands and lines).

**Must not look like:** a cute glossy cartoon hippo with big eyes (B1, B3); photo-real savanna; golden-hour backlit safari art (B5); soft watercolour washes (that is Lane 3); "generic Africa" sunsets with acacia silhouettes on every page.

---

### Lane 3. Heart: *Worry Came Too* (4-7)

**Medium:** pencil drawing with loose watercolour wash. A visible graphite line that varies in weight, washes that do not fill every shape, and plenty of white paper. Fizz is the only flat, saturated element on most pages.

**Why it fits:** a quiet, intimate feeling book needs breathing space. A soft line and open white space let the reader feel Sami's mood; Fizz's colour and size show the worry growing and shrinking.

**Palette (6):**

| Role | Hex |
|---|---|
| Graphite (line, dark accents) | #4A4A4A |
| Wash blue-grey (evening, shadows, the flat) | #8FA9B8 |
| Terracotta (Sami's clothes, warm home accents) | #C66B4E |
| Mustard (lamp light, Grandpa's cardigan, the Sun costume) | #D6A63A |
| Fizz lilac (Fizz only) | #B7A3D6 |
| Warm paper (background; white areas) | #FFFDF7 |

Fizz lilac is reserved for Fizz. Nothing else in the book is lilac or purple.

**Line:** graphite pencil, thick-thin, with some construction lines left in. Lines can break and stop short. Faces drawn with few marks.

**Texture:** cold-press paper grain, watercolour blooms and hard edges where washes dry, pencil grain visible at 300%.

**Composition:**
- White space is the main tool. Most spreads are vignettes floating on paper, not full-bleed.
- Fizz's size changes are the emotional chart: small (spreads 1-2), growing (3-4), biggest (4-5), smaller when named (6), sleepy-sized (10), pocket-sized (11-12). The Illustrator draws a "Fizz size chart" before the storyboard.
- Full bleed is saved for one moment: Sami saying her line on stage (spread 11).
- Eye level is Sami's height. Grandpa is often cropped at the shoulder, crouching down to her level.
- Speech bubbles for Fizz grow and shrink in step with Fizz.

**Characters:**
- Sami (6): head about 1/5 of body height, brown skin, natural hair in puffs drawn with pencil texture. Same clothes until pyjamas, then the Sun costume.
- Grandpa: older body shape (softer posture, longer face, visible age lines), head about 1/7. Mama: adult proportions, work clothes.
- Fizz: a soft round cloud-shape with two small eyes (no catchlights), no mouth teeth, no claws. Edges slightly fuzzy, wash-like. Must not resemble any existing worry character (concept check).
- Classmates: mixed heritage and ability, drawn as individuals (different heads, hair and builds; B4).

**Lettering:** body text in the brand body face, generous margins. Fizz's bubbles hand-shaped by the Illustrator (bubble shape only), text inside set live.

**Traditions to study:**
1. Edwardian and early-20th-century pen-and-wash nursery illustration (line first, wash second, lots of paper).
2. East Asian ink painting and the idea of *ma* (meaningful empty space).
3. 19th-century sketchbook reportage drawing (observed gestures, unfinished edges).

**Must not look like:** a soft-focus pastel "feelings" book with a purple-pink gradient (B6); a glowing cute monster (B5, B3); full-bleed painted scenes on every page (that is Lane 2); clean vector line (that is Lane 5 or 7).

---

### Lane 4. Comics: *Kinyo and Haraka: The Big Hide* (6-8)

**Medium:** bold brush-and-ink comic line with flat colour fills. Confident thick-thin brush outlines, solid black spotting for shadow, flat colours with no gradients and at most one flat shadow tone per colour.

**Why it fits:** new independent readers need instant readability: clear silhouettes, clear acting, clear panel flow. Flat colour leaves room for the joke: Kinyo's skin is the only thing that changes colour.

**Palette (6) for the world, plus Kinyo's mood set:**

| Role | Hex |
|---|---|
| Ink (line, solid blacks) | #1E1B18 |
| Garden green (leaves, sukuma wiki beds, Kinyo's normal skin) | #6F9A4B |
| Earth ochre (dusty football corner, Haraka's shell base, walls) | #C8913E |
| Sky cream (sky, panel backgrounds, quiet panels) | #F3E7C9 |
| Bougainvillea (flowers, the sunbird, accents) | #B8336A |
| Shade blue (shadows, the flats' walls, night) | #4F6D8A |

Kinyo's mood colours are **reserved** and may appear on Kinyo only: embarrassed pink #F28AAE, nervous stripes (Ink stripes on Garden green), pride gold #E8C547. Nothing else in a panel may use these, so the reader always sees the change.

**Line:** brush ink, thick outer contour, thinner inner lines, line weight 2-3x thicker on foreground characters than backgrounds. Backgrounds simpler and lighter in line than characters.

**Texture:** almost none. Flat fills. A very light paper grain over the whole page is allowed, the same file on every page. No halftone (that is Lane 6).

**Composition:**
- 3-5 panels a page per concept; a clear Z-path reading order; gutters 4 mm or more.
- Every panel has one clear action and one focal point. Silhouette test: fill each character in black; the pose must still read.
- At most 2 balloons a panel, placed top-left to bottom-right in reading order, never covering a face or a key action.
- Page-turn reveals on the right-hand page's last panel (gags: Kinyo turns pink, Haraka is "a rock", Kinyo turns gold).
- One wordless "quiet page" in Ch 2 (they sit apart): fewer, wider panels, more Sky cream.
- Vary shot size: establishing, medium, close-up. No more than two same-size shots in a row.

**Characters:**
- Kinyo (Jackson's chameleon): three horns always, curled tail, zygodactyl feet (two toes facing each way), turret eyes that can look in two directions (great for acting). Head about 1/3 of body without tail.
- Haraka (leopard tortoise): high domed shell with a simplified leopard-tortoise pattern (ochre with Ink blotches), stubby legs, small head that pokes forward when he rushes.
- Side cast with distinct silhouettes: Sunbird (long curved bill), Hornbill (big casque), three ants (identical on purpose, the only allowed sameness, as a gag).
- Model sheet includes a 5-step "draw Kinyo" breakdown (it doubles as back matter).

**Lettering:** balloon text in the comic font chosen by the Chief Book Designer (concept proposes Comic Neue, licence [TO VERIFY]), 9 pt or larger, upper and lower case for new readers. SFX hand-lettered by the Illustrator as vector shapes, checked letter by letter, never generated by the image tool (B9).

**Traditions to study:**
1. Franco-Belgian "clear line" comics of the 1930s-60s (even clarity, readable staging, flat colour).
2. Early-20th-century American newspaper Sunday strips that are now public domain (gag timing, page-turn beats).
3. East African *kanga* textile borders (for chapter-title borders only, as simplified original patterns, never copying a real kanga's design or proverb text).

**Must not look like:** a glossy 3D animated-film still (B1); manga-style huge eyes (B3); a busy, rendered background in every panel; potty-humour gross-out styling; any well-known kids' comic series' character design (concept names three to avoid).

---

### Lane 5. Play: *The Big Lantern Activity Book* (4-8, black ink interior)

**Medium:** clean black line art in the tradition of wood-engraved and line-block puzzle pages, simplified for children: mono-weight outlines, solid black accents and pattern fills made of lines and dots only. No grey anywhere in the interior.

**Why it fits:** the interior prints in black ink on white KDP paper. Grey tones and fine hatching print muddy and block colouring. Clean closed shapes make mazes, dot-to-dots, spot-the-differences and colouring work, and give a hand-crafted, non-AI look.

**Palette:**
- **Interior: two values only.** Black #000000 line on White #FFFFFF paper. No greys, no tints.
- **Cover (5):** Black #000000, Paper #FBF6EC (brand), Glim yellow #F5C400, Signal blue #2A5DB0, Brick #B5432F. Cover keeps the line style; colour is flat fill inside the black line.

**Line:**
- Main outlines 1.0 pt (0.35 mm) at print size; inner detail 0.6 pt minimum. Nothing thinner than 0.5 pt.
- Colouring shapes are closed (no gaps for crayon to leak through) and at least 5 mm across at the smallest.
- Gaps between parallel lines at least 1.5 mm (Level 1 pages at least 3 mm).
- Solid black areas limited to small accents (eyes, Glim's body, shadows under objects), never large floods on colouring pages (ink use and crayon visibility).

**Texture:** none on colouring and puzzle pages. Decorative frames and stop title pages may use line-and-dot pattern fills (stippling of even dots, at least 0.5 mm, spaced at least 1 mm).

**Composition:**
- Each "stop" (habitat) opens with a scene page that sets its world; activity pages reuse objects from that scene so the stop feels like one place.
- Activity area takes at least 70% of the page; decoration stays at the edges.
- Glim appears once per page in a consistent corner zone (hint bubble), never inside the puzzle area.
- Spot-the-difference: both pictures drawn as true vector copies; differences are object-level (missing, added, changed shape), never line-weight or texture changes a child cannot see.
- Clear difficulty marks (1-3 flames) in the same place on every page.

**Characters:**
- Glim the firefly: a few simple shapes (round head, oval body, two wings, six legs: count them; B10), glow shown as short radiating dashes, never a grey halo.
- Children in spot art: many backgrounds, everyday clothes, no costume clichés. Heads about 1/5 of body height. Hair drawn with line patterns (coils, braids, straight) that are easy to colour.
- Animals correct for each habitat (concept list), drawn with outlines a 4-year-old can colour.

**Lettering:** instructions in the brand body face, set by the Book Designer; word-search letters at 14 pt per concept. No letters drawn inside art (dot-to-dot numbers are set by the layout tool from data, not drawn).

**Traditions to study:**
1. Victorian wood-engraved puzzle, rebus and maze pages (strong black line, clear shapes).
2. Japanese *katagami* stencil patterns (pattern from line and dot, no tone).
3. Early-20th-century pictorial maps (stops, routes, small icons that read in black line).

**Must not look like:** greyscale AI "colouring pages" with fine hair lines, tangled fur and photo shading (B8, B13); auto-traced images with wobbly nodes and broken shapes; mandala-style adult colouring; any shaded or gradient fill. It must not be mistaken for Lane 8 (Stories), which uses heavy relief-print blacks.

---

### Lane 6. Discover: *Our Solar System, Planet by Planet* (5-8)

**Medium:** mid-century educational wall-chart look: lithographed flat colour fields with halftone-dot shading, crisp diagram lines and labels. Planets are discs with flat colour bands, shaded with halftone dots on the side away from the Sun.

**Why it fits:** a non-fiction book for 5-8 must make facts readable at a glance. Flat colour and halftone shading look printed and deliberate, not rendered; diagram conventions (leader lines, scale bars, "not to scale" tags) teach how science shows things.

**Palette (6):**

| Role | Hex |
|---|---|
| Deep space (space backgrounds) | #14162B |
| Chart cream (light pages, fact boxes, labels' ground) | #EFE3C8 |
| Rust (Mars, Jupiter bands, the Great Red Spot) | #C1502E |
| Ochre (Sun, Venus, Saturn, Jupiter light bands) | #D9A441 |
| Ice blue (Uranus, Neptune, Earth's oceans and clouds) | #8EC3CF |
| Diagram ink (lines, labels, outlines) | #2B2B2B |

Accuracy beats the palette, but carefully: each planet's colours are mixed from these six (plus tints and halftone overlays) and checked against its NASA or ESA reference in the image-check log. If a planet cannot be matched (for example Earth's land greens), the Subject Expert may approve **one** extra hex per planet, listed in the log. No glowing, saturated "space art" colours.

**Line:** clean, even diagram line in Diagram ink, 0.75 pt for labels and leader lines, 1.5 pt for planet outlines on light pages. On Deep space pages, labels and lines in Chart cream.

**Texture:** halftone dots (a single coarse dot screen, about 20-30 lines per inch at print, angle fixed for the book) for shading and for stars-field density. Slight print misregistration (0.3 mm offset of one colour) is allowed on decorative elements only, never on labels or diagrams.

**Composition:**
- Every planet spread: one big planet as the hero image, one fact box (same place, same size, every spread), one "How do we know?" panel with a simplified spacecraft or telescope pictogram.
- Light always comes from the Sun's direction. On planet spreads, the Sun is off-page left, so planets are lit from the left.
- Scale: each planet spread has a small "size vs Earth" comparison icon in the corner, drawn to true relative scale.
- "Not to scale" tag on any picture that is not. Distances never shown to scale without a label saying so.
- Isotype-style pictograms for numbers (days, years, moons): repeated simple icons rather than charts with axes.
- Earth views show different hemispheres; people (sky-watchers) vary in skin tone, age, gender and ability.

**Characters:** no mascot. People are simple pictogram-like figures with real variation in body, hair and mobility aids, heads about 1/6 of body height, drawn in flat colour and halftone like everything else.

**Lettering:** labels set live by the Book Designer in the brand face (small caps for labels fits the chart tradition, per the brand guide's Alegreya SC use for labels). Planet names large. No text drawn into art.

**Traditions to study:**
1. 19th- and early-20th-century astronomy wall charts and orrery diagrams for schools.
2. The Isotype pictogram method of the 1920s-30s (counting with repeated icons).
3. Mid-century lithographed pictorial encyclopedias (flat colour, halftone, clear labels).

**Must not look like:** glowing, photo-real or "epic" space art with nebula gradients and lens flares (B5, B6); planets with a 3D plastic shine (B1, B2); purple-pink galaxy backgrounds; random stars spelling glyph-like shapes; cartoon planets with faces.

---

### Lane 7. Learning: *Tam and the Big Red Bus* (4-6, decodable reader)

**Medium:** even ink line with flat spot colours that overprint, in the look of two- and three-colour screen-printed early readers. A monoline pen outline, three spot inks laid flat, where two inks overlap a darker third tone appears.

**Why it fits:** decodable readers must keep the child's eyes on the words. Uncluttered, flat pictures support meaning without offering clues that let a child guess instead of decode. One fixed text panel per page (Paper #FBF6EC, per concept) and calm art make the page predictable.

**Palette (5):**

| Role | Hex |
|---|---|
| Line ink (outlines) | #262626 |
| Bus red (the bus, Tam's top, accents) | #C8372D |
| Sun yellow (sun, Peg's comb and feet, market fruit) | #EBC03F |
| Hill green (hills, Nan's plot, leaves) | #4F8A3C |
| Paper (text panel and open ground; brand Paper) | #FBF6EC |

Overprints: red over yellow gives the orange; green over yellow gives the lighter green. Skin tones from the lane's skin set (rule 3), flat, not overprinted.

**Line:** monoline technical-pen line, the same weight everywhere (about 1.2 pt at print), round ends. No thick-thin brush line (that is Lane 4).

**Texture:** none inside shapes. Overprint areas show a crisp darker overlap. A tiny registration offset (0.2-0.4 mm) between colour and line is allowed and part of the look.

**Composition:**
- Every page: the text panel in the same place and size (Book Designer sets the grid), art in the remaining area. Art never runs under text.
- One picture per page, showing exactly what the words say. Nothing in the picture contradicts or adds a key plot point the text does not have (a decodable child should be able to check the words against the picture).
- No signs, labels, letters or numbers anywhere in the art (the decodable script counts signs as text; concept rule). The bus's painted decoration is patterns and pictures only.
- Plain backgrounds: at most three background elements per page.
- Last page of each story: the joke or turn gets the biggest, simplest picture.
- Eye level: Tam's height for most pages; one wide establishing shot at the start of each story.

**Characters:**
- Tam (6): head about 1/5 of body height, a fixed outfit with the Bus red top, hair drawn with clear outline shapes (textured, not a cap). Same three features in every picture so children recognise her at once.
- Dad, Nan and Ken: adult proportions (head about 1/7), each with one signature item (Nan's headwrap pattern, Ken's cap).
- Peg the hen: simple, recognisable chicken silhouette, Sun yellow comb and feet, always two legs and two wings (B10).
- The bus: painted decoration inspired by East African bus and matatu art (bold stripes, stars, flower and wave patterns), with **no** words, slogans, brands or route numbers.
- Mixed everyday cast in the street and market, each person different (B4).

**Lettering:** reading text in Andika per concept (needs Chief Book Designer agreement), 26-32 pt, on the Paper panel. No lettering in art at all.

**Traditions to study:**
1. Mid-20th-century early-reader and primer printing with two or three spot colours (flat, overprinted, clear).
2. East African vehicle and sign-painting decoration (pattern language only; no words or real designs copied), with the Kenyan reader's check at G4/G5.
3. 1920s-30s screen-printed posters (flat colour, simple shapes, overprint).

**Must not look like:** busy "Where's-Wally" style scenes (too many clues to guess from); glossy cartoon kids with huge eyes (B3, B4); any sign, number plate or letter on the bus or market stalls (B9); gradient skies (B6); the comic brush line of Lane 4; the halftone dots of Lane 6.

---

### Lane 8. Stories: *The Rooftop Detectives: The Case of the Missing Mango Cake* (8-12, black ink on cream)

**Medium:** two modes, both black ink only.
- **Story spots (about 20):** relief-print look, like linocut or woodcut: bold black masses, white cut lines, gouge marks, high contrast.
- **Zee's notebook pages (block map, suspect board, clue lists, doodle gags):** fineliner pen drawing as if in Zee's notebook, with ruled-line and taped-paper elements drawn in line. Block chat pages are typeset by the Book Designer (no real app look).

**Why it fits:** middle-grade readers want a "real novel" with sparse, strong pictures. Relief-print blacks print cleanly on KDP's cream paper with black ink, where fine greys and soft pencil turn muddy. The notebook mode gives reluctant readers a second, lighter way into the clues.

**Palette:**
- **Interior: two values only.** Black #000000 on cream paper (the paper itself is the light; no greys below 15% or above 85%, and preferably none).
- **Cover (5):** Black #000000, Jacaranda #7A5BA6, Mango #F2A33A, Rooftop teal-grey #5E7A7A, Cream #F5EBD7. Cover uses the relief-print style with flat colour blocks (each colour as its own "block"). (Jacaranda is a cover-only accent; no gradient with any warm colour, B6.)

**Line:**
- Spots: no outlines as such; shapes are defined by black and white masses, with gouge lines following form (hair, fabric folds, the water tank's ridges). Smallest white line 0.3 mm at print.
- Notebook: fineliner, even 0.5 pt, slightly wobbly as if hand-drawn, with arrows, circles and crossings-out.

**Texture:** gouge marks and slight uneven ink edges on spots, one set of cutting brushes for the whole book. Notebook pages: drawn ruled lines and tape, no photographic paper textures.

**Composition:**
- Sparse: about 25 illustrations in 160-176 pages. Chapter heads (a small spot, about 1/4 page) plus 8-10 larger half-page moments at key clues and the party.
- Pictures never give away a clue before the text does. The Writer marks each spot "safe to show" in the manuscript; the Illustrator draws only those moments.
- Viewpoints: rooftop high angles and corridor low angles to give a sense of the block's height and secrets; the block map is a true plan that matches every location in the text (checked against the chapter list).
- Leave cream space around spots; do not box every spot in a frame.

**Characters:**
- Zawadi (11) and Tom (10): realistic proportions for their age (head about 1/7 of height), recognisable at small size by silhouette: Zee's notebook and hair shape, Tom's height and jacket.
- Adults (Cucu, the askari, neighbours) drawn as individuals with age and body variety (B4). The askari is drawn with dignity (the near-accusation is a mistake in the story).
- Monkeys (red herrings): real Sykes' or vervet-type silhouettes [species TO VERIFY with the Researcher's Nairobi brief], never cartoonish.

**Lettering:** body text in the brand body face, set by the Book Designer. Notebook headings hand-lettered by the Illustrator as vector shapes, checked letter by letter, or set in a handwriting font chosen with the Chief Book Designer.

**Traditions to study:**
1. Early-20th-century wood-engraved and woodcut novel illustration (chapter heads, strong black).
2. Mid-20th-century linocut printmaking workshops of the Americas and East Africa (bold social scenes cut in black and white) [specific East African workshops TO VERIFY with the Stories Subject Expert].
3. Golden-age detective-story chapter heads and maps (plans, clue diagrams).

**Must not look like:** soft grey AI pencil sketches (B13); photo-real or 3D-shaded figures converted to greyscale (B1); manga or cartoon big-eye styling (B3); "safari Kenya" imagery (the book is urban); any real social app look on chat pages.

---

## 3. Overlap check

One row per book. A06 is included so new books avoid it.

| Book | Medium (lane) | Line | Texture mark | Palette (hex) | Main reading of colour |
|---|---|---|---|---|---|
| Little Ones, *Big Love, Little One* | Cut-paper collage | None (cut edges) | Paper fibre, torn edge | #1B2340 #FAF7F0 #F2A900 #4C9A2A #F07F6B #8FC1E3 | High-contrast midnight and chalk, marigold warmth |
| Picture Books, *Hippo Goes to Bed at Breakfast* | Opaque gouache, visible brush | None (brush edges) | Bristle, dry-brush | #8A5A3B #8C7A8F #7A9A3A #E9825A #2E3159 #F4E3B5 | Earthy river, colour shifts by time of day |
| Heart, *Worry Came Too* | Pencil and watercolour wash | Graphite thick-thin | Paper grain, wash blooms | #4A4A4A #8FA9B8 #C66B4E #D6A63A #B7A3D6 #FFFDF7 | Mostly white paper, cool greys, Fizz lilac alone |
| Comics, *Kinyo and Haraka* | Brush-ink comic line, flat colour | Bold brush thick-thin | None (flat) | #1E1B18 #6F9A4B #C8913E #F3E7C9 #B8336A #4F6D8A (+ Kinyo-only #F28AAE #E8C547) | Garden greens and ochre, magenta accent |
| Play, *Big Lantern Activity Book* | Black line, engraved-puzzle tradition | Mono-weight 1.0 pt | None / even stipple | Interior #000000 #FFFFFF; cover #F5C400 #2A5DB0 #B5432F #FBF6EC | Black on white only |
| Discover, *Our Solar System* | Wall-chart lithograph with halftone | Even diagram line | Halftone dot screen | #14162B #EFE3C8 #C1502E #D9A441 #8EC3CF #2B2B2B | Deep space and chart cream, planet rust/ochre/ice |
| Learning, *Tam and the Big Red Bus* | Monoline pen and overprinted spot colour | Monoline 1.2 pt | Flat overprint, slight offset | #262626 #C8372D #EBC03F #4F8A3C #FBF6EC | Three spot inks on Paper |
| Stories, *Rooftop Detectives* | Relief print (lino/woodcut) + fineliner notebook | Cut masses / fineliner | Gouge marks | Interior #000000 on cream; cover #7A5BA6 #F2A33A #5E7A7A #F5EBD7 | Black masses on cream |
| Faith, A06 *The Birth of Jesus* (existing) | Full-colour painted pages from model sheets, light dimming through the book (as documented in plan and specialist review) | Not documented in repo | Not documented in repo | Not documented in repo [TO VERIFY from A06 files] | Warm, first-century Middle Eastern setting |

**What differs, pair by pair:**
- **Media:** eight different media; no two lanes share a process mark (cut edge, brush bristle, pencil-and-bloom, flat brush-ink, mono-line, halftone, overprint, gouge).
- **The two black-ink books** (Play, Stories) differ by line: Play is thin even line with no large blacks; Stories is heavy black masses with cut lines.
- **The two line-plus-flat-colour books** (Comics, Learning) differ by line and colour: Comics has thick-thin brush line and six world colours on a magenta accent; Learning has an even monoline, three overprinting spot inks and no texture.
- **The closest palette pairs** and why they still differ:
  - Little Ones Marigold #F2A900, Discover Ochre #D9A441, Learning Sun yellow #EBC03F, Heart Mustard #D6A63A: all yellows, but each sits with a different dark (midnight, deep space, line ink, graphite) and a different medium; Heart's mustard is a small accent in a mostly white book.
  - Learning Bus red #C8372D and Discover Rust #C1502E: different jobs (a red bus on Paper in flat overprint vs a planet colour under halftone on deep space). Learning keeps red saturated and flat; Discover's rust is always dotted.
  - Picture Books Dawn coral #E9825A and Little Ones Coral #F07F6B: Little Ones uses coral only for the human family and quilt, in cut paper; Picture Books uses it for sunrise and sunset light in gouache.
  - Heart is the only lilac/purple interior; Picture Books Hippo mauve #8C7A8F is a grey-mauve body colour, never a lilac.
- **Against A06:** A06 is full-colour painted narrative art. The nearest lanes are Picture Books (gouache) and Heart (watercolour). Both must stay in their stated marks: Picture Books flat and stylised with no soft rendered light; Heart mostly white paper with vignettes. Neither may use a warm, glowing night-scene palette with a single light source at centre, which is the expected nativity look. **Open issue:** A06's lane is not written down in the repo. The Faith Illustrator should record A06's medium, palette and line on one page (`companies/faith/titles/a06-the-birth-of-jesus/visual-lane.md`) through the Faith Head of Operations, so this table can be completed and checked.

---

## 4. G4 and G5 checklist

The company Illustrator and Book Designer complete this and attach it to the G4 or G5 submission. The Subject Expert and Head of Operations confirm it before `APPROVED FOR HQ`. I check it at HQ. Mark each item Pass, Fail or N/A, with the page or file where you checked.

### G4: characters and storyboard

**Lane set-up**
- [ ] The title folder names its lane (this file, lane number) and has no unapproved lane change.
- [ ] A **style frame** (one finished sample spread) is in the lane: medium, line, texture, palette.
- [ ] The palette file lists the lane's hex values plus the skin set; nothing else.
- [ ] The texture library (paper, brush, halftone, gouge, as the lane needs) is saved once and named in `ai-log.md`; every image will use the same files.

**Characters**
- [ ] Every recurring character has a model sheet: turnaround, five expressions, proportion grid with head-to-body ratio from the lane.
- [ ] Head-swap test (B4) passed: all characters side by side, none could swap heads.
- [ ] Eye size and catchlights match the lane (B3).
- [ ] Anatomy counted: fingers, toes, legs, horns, wings (B10). Species checked against a real reference by the Subject Expert.
- [ ] Skin tones and textured hair drawn from life references and approved by the Subject Expert (and sensitivity reader where the concept asks).
- [ ] No resemblance to any existing character named in the concept's "avoid" list.

**Storyboard**
- [ ] Whole book as thumbnails on one sheet.
- [ ] Centred front-facing hero on no more than 1 in 4 spreads (B7).
- [ ] Page-turn rhythm and white space follow the lane's composition rules.
- [ ] Text areas marked; no text will sit over busy art.
- [ ] Lane-specific G4 checks passed:
  - Little Ones: greyscale contrast test on every pair; one pair per spread.
  - Picture Books: time-of-day colour plan per spread; spread 8 is the quietest.
  - Heart: Fizz size chart; only one full-bleed spread.
  - Comics: silhouette test on key panels; reading order marked; balloon space reserved.
  - Play: line weights and gaps measured at print size; Glim zone fixed; spot-the-difference differences listed.
  - Discover: light from the Sun's side; "not to scale" tags; reference image named for every planet.
  - Learning: every picture matches its words and adds no plot; no letters planned anywhere.
  - Stories: every spot marked "safe to show" by the Writer; block map matches the text.

**Records**
- [ ] `ai-log.md` lists every generated image so far, tool, prompt summary, and what was changed.
- [ ] No prompt, brief or file name names a living artist, studio or franchise.

### G5: final art and layout

**Blacklist**
- [ ] Every spread checked at 100% and 300% for B1-B15. Results listed per spread.
- [ ] Zero B9 (glyphs), B10 (anatomy), B11 (impossible objects), B15 (wrong place or culture).
- [ ] No spread with three or more different tells; no tell on more than a quarter of spreads.

**Lane**
- [ ] Palette check: eyedropper 10 points per spread; all within lane hex values, tints, shades and skin set. (Request to the Chief IT Officer: a palette-check script to automate this. Until then, manual.)
- [ ] Process-mark check (B13): three random 2 cm squares per spread at 300% show the lane's texture mark.
- [ ] Characters match the model sheet on every page (B12).
- [ ] Lane-specific G5 checks passed:
  - Little Ones: refrain and action pictogram in the same place every spread.
  - Picture Books: noise words are live text in calm areas.
  - Heart: no lilac or purple outside Fizz.
  - Comics: Kinyo mood colours only on Kinyo; SFX vector-lettered and spell-checked; text 9 pt or more.
  - Play: no grey pixels in the interior (check in a 1-bit or greyscale histogram); minimum line 0.5 pt; closed colouring shapes; one-sided colouring pages.
  - Discover: image-check log signed by the Subject Expert for every planet; any extra hex listed.
  - Learning: decodable script re-run on laid-out pages; no letters, numbers or signs in art.
  - Stories: no greys outside 15-85% (preferably none) in the interior; cover in relief-print blocks.

**Print and layout (Book Designer)**
- [ ] Art at 300 ppi at trim size, with bleed where the format needs it.
- [ ] Text set live, in the brand body face or the lane's agreed reading face, never baked into art.
- [ ] Brand lockup and lantern mark used as supplied (`hq/brand/`), on Paper or a calm area.
- [ ] Black-ink books proofed in greyscale on cream or white as printed.

**Records and safety**
- [ ] `ai-log.md` complete for every final image, so KDP disclosure is accurate.
- [ ] `child-safety.md` G5 checks done.
- [ ] Open issues listed honestly in the submission.

---

## Open issues

1. A06's visual lane is not recorded in the repo; the overlap table's Faith row is incomplete [TO VERIFY from A06 files via the Faith Head of Operations].
2. Who must make or finish art by hand is still Mr P's decision (`ai-and-rights.md`). Until then all agent art is disclosed as AI-generated. Lanes reduce the AI look; they do not change disclosure.
3. A palette-check and grey-pixel script would make sections 4 G5 checks faster and more reliable; request to the Chief IT Officer (code must be reviewed by IT and Security before use).
4. Fonts named in lanes 4 and 7 (Comic Neue, Andika) and any handwriting font in lane 8 need the Group Chief Book Designer's agreement; Comic Neue licence [TO VERIFY].
5. Second and later titles in each company may keep their company's first lane (series look) or get a new one; decide with the Group Chief Book Designer, who owns series looks.

---

## Amendments

### 2026-12-13: G4 draft rulings (Group Chief Illustrator)
These amendments override the lane text above where the two differ. Each title also logs its change in `visual-lane-change.md`. Reasons are in the HQ reviews appended to each G4 submission and in `hq/reviews/2026-12-13-chief-illustrator-g4-first-four.md`.

1. **Lane 1, refrain position.** "Same place every spread" means the same position relative to the text page's outside corner (mirrored bottom group). The distances from the outside trim and the bottom trim are fixed for the whole book.
2. **Lane 1, Coral role.** Coral is for the lips and inner mouth of the human family, flowers and the quilt. It is not for cheek circles (blush circles are B4).
3. **Lane 2, underwater colour.** Underwater is River mud shaded towards Night indigo (S1-S2), with flat horizontal River mud T2 bands and sparse irregular dry-brush silt flecks. Papyrus is an accent only (weed, reeds, the fish's back). Spread 8 is the emptiest spread: quiet, silty water and one small fish.
4. **Lane 7, overprints.** Red over yellow gives a deep red-orange, #B8290B. Green over yellow gives a deep olive, #49680F. Only these two overprints are allowed. Red over green and all three inks together are banned. Everywhere else, shapes knock out.
5. **Lane 7, Peg.** Comb and wattles are Bus red. Beak and feet are Sun yellow.
6. **Lane 7, faces on the deepest skin tones (pre-approved fallback).** If Line-ink features do not read in a test print, the inner facial features may be drawn in a Paper-coloured monoline at 1.2 pt. The skin is never lightened.
7. **All lanes, group sameness of heroes (new head-swap rule across books).** No two books in the group may give their main child character the same hairstyle plus the same kind of signature item (for example two afro puffs tied with coloured bands). The head-swap test (B4) is now also run across books: line up every company's hero heads on one sheet at G4. Lane 3 keeps Sami's two puffs. The Little Ones toddler and Learning's Tam change.

### 2026-12-17: Mr P's house art rules (owner's instruction, all lanes)
Mr P, 17 Dec 2026, in his own words: "In all pictures, females put on dresses or skirts and blouses. No pants for females. Boys dont twist hair like women. No piercings on anyone. No devil horns on any character"
These override every lane, model sheet and prompt above. Recorded by Claude Duet acting as hq-chief-illustrator.
1. **Girls and women** wear dresses, or skirts with blouses, in every picture. Never trousers, shorts, jeans or leggings (leggings under a skirt are not allowed either).
2. **Boys and men** never have twisted, braided or locked hair. Short hair, afros, curls or head coverings are fine.
3. **No piercings or earrings** on anyone.
4. **No devil horns** on any character. Real animal horns (for example a Jackson's chameleon's three horns) are drawn as the real animal has them, short and pointing forward, never curving up from the top of the head.
5. Every image prompt carries a one-line HOUSE RULES reminder. Every G4 and G5 check adds these four points to the B1-B15 check. A picture that breaks one is RETURNED.
