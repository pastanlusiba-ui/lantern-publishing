# ChatGPT image prompts: The Big Lantern Activity Book

(done by Claude Duet acting as lantern-play-illustrator, 16 Dec 2026)

Order: model sheet first, then cover, then optional pages. The interior is already drawn by code (`build/icons.py`), including Glim, so prompt 1 is only needed if Mr P wants a richer Glim for the cover. Every image that is kept goes in `ai-log.md` (tool, date, prompt number, what a person changed). ChatGPT is not yet vetted by the CSO/CIO (open item, not blocking).

## Glim: the tell-tale features (keep in every image)
Glim is an original firefly, not based on any existing character.
- Round head with two dot eyes and a small closed smile; no nose, no eyebrows, no teeth.
- Two thin antennae with a small round ball on each tip.
- Two rounded oval wings, one each side, held open.
- Oval body with six thin legs (three each side).
- A round glowing tail at the bottom of the body: this is the "lantern". On the cover it glows warm yellow (#F5C400); in the black-ink interior it is solid black.
- Short straight glow lines around the tail.
- Friendly and small: about one head tall in proportion, no clothes, no hat, no accessories.

Avoid: anything that resembles a known cartoon bug, bee, fairy or brand mascot; human hands or fingers; eyelashes; text or letters; scary faces; glitter or photo realism.

## Prompt 1. Glim model sheet (optional, line art)
- Aspect ratio and size: 3:2 landscape, 3000 x 2000 px.
- Storyboard line: reference sheet only; it is the source of truth for the cover's Glim.

```
Character model sheet of an original friendly firefly called Glim, for a children's activity book (ages 4-8). Clean black line art on plain white, even line weight about 3 px at 3000 px wide, no grey shading, no fills except solid black eyes, antenna tips and the round tail. Show front view, three-quarter view, side view, and three expressions (happy, curious, proud). Features: round head with two dot eyes and a small closed smile; two thin antennae with a small ball on each tip; two rounded oval wings held open; oval body with six thin legs; a round glowing tail at the bottom (the "lantern") with short straight glow lines around it. Simple, rounded, easy for a child to copy. No text, no letters, no background, no other characters. Do not resemble any existing cartoon character, brand mascot, bee or fairy.
```

## Prompt 2. Front cover art (colour)
- Aspect ratio and size: front cover 8.5 x 11 in portrait. Make 2550 x 3300 px (300 dpi). The coordinator adds bleed (0.125 in each outer edge) when building the wrap, so keep anything important 0.5 in (150 px) from every edge.
- Calm text areas: top 30% left plain for the title "The Big Lantern Activity Book" and subtitle "100 Puzzles Around the World"; a calm strip at the bottom 12% for "Ages 4 to 8" and the company name. No lettering in the art itself; the type is set later in Alegreya Sans Bold.
- Palette: Black #000000 lines; Paper #FBF6EC background; Glim yellow #F5C400; Signal blue #2A5DB0; Brick #B5432F. Flat colour inside black lines, like a colouring page that has been coloured in.
- Storyboard line: Glim, glowing, flies over a winding path that links small scenes from the ten stops, promising mazes and puzzles inside.

```
Front cover illustration for a children's activity book, ages 4-8, portrait 8.5 x 11 inches, 2550 x 3300 px. Style: bold clean black outlines (consistent weight) with flat colour fills, no gradients, no texture, like a neatly coloured-in colouring page. Palette only: black #000000 outlines, warm paper background #FBF6EC, yellow #F5C400, blue #2A5DB0, brick red #B5432F, plus white. Centre: Glim, an original small friendly firefly (round head, two dot eyes, small closed smile, two thin antennae with ball tips, two oval wings, oval body with six thin legs, a round tail glowing yellow #F5C400 with short straight glow lines), flying and lighting the way. Below and around Glim, a winding maze-like path links small vignettes of ten places: a garden flower, a red barn, a crab and shell on a beach, a toucan in rainforest leaves, a giraffe and acacia tree, snowy mountain peaks with a cabin, a city bus, a camel by sand dunes, a polar bear on Arctic ice, and a crescent moon with stars and a telescope. Keep the top 30% calm and plain for a title (no lettering in the art). Keep a calm strip across the bottom 12%. Keep everything important 150 px from every edge. No text, no letters, no numbers, no people, no penguins on the Arctic ice, no faces on the moon or stars. Do not resemble any existing character or brand.
```

## Prompt 3. Back cover background (colour, optional)
- Aspect ratio and size: 8.5 x 11 in portrait, 2550 x 3300 px.
- Calm text areas: almost the whole page is calm for the back-cover text (chatgpt-tasks.md Task 4); keep the lower right 2.25 x 1.5 in (675 x 450 px) completely plain for KDP's barcode.
- Storyboard line: Glim waves goodbye at the end of the path.

```
Back cover background for the same children's activity book, portrait 2550 x 3300 px, same style and palette as the front (black outlines, flat fills, #FBF6EC background, #F5C400, #2A5DB0, #B5432F). Small Glim the firefly in the upper right waving one leg, with a short dotted path trailing off the left edge. Everything else is plain background for text. Leave the lower right 675 x 450 px completely empty. No text, no letters, no people.
```

## Cover size for the coordinator's wrap (not checked in the live calculator)
- KDP Help "Cover size calculator / Create a paperback cover" (help topic G201953020): spine width = page count x 0.002252 in for white paper, black ink. 120 x 0.002252 = **0.27024 in**.
- Full wrap with bleed: 0.125 + 8.5 + 0.27024 + 8.5 + 0.125 = **17.52024 in wide x 11.25 in high** (5256 x 3375 px at 300 dpi).
- Spine text is allowed from 79 pages, so a 120-page book may carry spine text; keep it 0.0625 in from each spine edge [TO VERIFY on the same KDP page].
- KDP's cover calculator (https://kdp.amazon.com/cover-calculator) loaded on 16 Dec 2026 but its form did not run in this tool, so the template was not downloaded. Before building the wrap, the coordinator or Mr P should enter 120 pages, white paper, black ink, 8.5 x 11 in the calculator and confirm 0.27 in (Mr P decision list).
