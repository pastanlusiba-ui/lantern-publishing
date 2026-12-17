# AI log: Tam and the Big Red Bus

Per `hq/policies/ai-and-rights.md`. One line per tool use or human change. Newest at the bottom.

| Date | Part | Tool / who | What it produced | What a person changed |
|---|---|---|---|---|
| 2026-12-13 | Concept sample lines (story 1, story 6 opening) | lantern-learning-subject-expert (AI agent) | Sample text in `concept.md` and `tools/samples/` | Not yet reviewed by a person |
| 2026-12-13 | Manuscript v1, all six stories, art notes, "Read it again" pages, sound chart text (`manuscript/`) | lantern-learning-writer (AI agent, Claude) | All story text, written directly from the concept outline and a beat sheet. Checked with `tools/decodable_check.py` (all six PASS). | Not yet reviewed by a person |
| 2026-12-13 | Manuscript v2 (`manuscript/manuscript-v2.md`, `story1.txt`-`story6.txt`): all 11 required changes and optional 1, 2, 3, 5 from `reviews/G3-subject-expert-v1.md` (an AI review by lantern-learning-subject-expert) | lantern-learning-writer (AI agent, Claude) | New or changed lines: "Dad is mad!" (s1), "Is it a dog?" (s2), "Ken pops Peg into his cap." (s6, the Subject Expert's wording, used as given), line splits and moves in s1, s4, s5, s6; art-note and grown-up text fixes. Checker re-run: all six PASS; word lists and chart PASS. | Not yet reviewed by a person (the review that drove these changes is AI, not a human edit; the disclosure line stands as drafted) |
| 2026-12-13 | G4 art package in words: `art/character-sheets.md`, `art/storyboard.md`, `art/art-briefs.md`, `art/references.md` | lantern-learning-illustrator (AI agent, Claude) | Written character specs, storyboard, art briefs and reference list. **No images generated, no app opened** (PhotoCraft 0.24.6 / VectorCraft 0.25.3 pinned but not used). Web search used for references only; nothing traced or fed to a tool. | Not yet reviewed by a person |
| 2026-12-16 | Manuscript v3 (`manuscript/manuscript-v3.md`): art notes, grown-ups' tricky-word line, Designer note. Story text and `story1-6.txt` unchanged | Claude Duet acting as lantern-learning-writer | Changed art notes listed in the v3 change log | Not reviewed by a person (Mr P reviews everything before Publish, creation policy 15 Dec 2026) |
| 2026-12-16 | Research and paperwork: `research/g1-brief-v1.md`, `research/title-check-2026-12-16.md`, reader briefs, `budget-v1.md`, G1/G2/G3 v3 submissions, script review, check log, `tools/README.md`, `tools/test_decodable_check.sh`, `tools/samples/planted/` | Claude Duet acting in each named role (WebSearch/WebFetch for sources) | Text of those files; no book text | Not reviewed by a person |
| 2026-12-16 | G4 v2 written art package: `art/character-sheets.md` v2, `art/storyboard.md` v2, `art/art-briefs.md` v2, `art/references.md` v2, `visual-lane-change.md`, `design/design-spec.md` v1.2 | Claude Duet acting as lantern-learning-illustrator and lantern-learning-book-designer | Text changes closing the G4 v1 written conditions (listed in `G4-submission-v2.md`). No image made | Not reviewed by a person (Mr P reviews everything) |
| 2026-12-16 | `art/prompts/chatgpt-image-prompts.md` v1 (51 prompts: style, 8 model or test sheets, style frame, cover front and back spot, 38 page and spot prompts) | Claude Duet acting as lantern-learning-illustrator | Prompts only, for the coordinator to run in ChatGPT. **No image made yet;** each image gets its own row here when made (HQ-7), with the pixel size it came at | Not reviewed by a person |

## ChatGPT
No ChatGPT (or other outside model) was used for this book. There is no `drafts/v0-chatgpt.md`: the Learning voice lane (4.7) says a v0 would break the sound sets, so the Writer wrote v1 without one.

## Kept lines from earlier text
From the Subject Expert's concept sample (also AI-agent text), these survive word for word into v1:
- Story 1: "Tam naps." "Dad taps a pan." "Tap! Tap! Tap!" "Tam is mad." "Dad sits." "Dad naps." (The story structure follows the concept outline.)
- Story 6: "Nan gets on." "Tam gets on." "Peg the hen gets on!" "Peg hops up." "Peg hops on to Ken." "No, Peg! Get off the bus!" (shortened from the sample). Correction (v3, 16 Dec): "Ken is not mad." is **not** word for word: the concept sample says "Ken is not sad."; the Writer changed one word.
- Story 1 (v2): "Dad is mad!" is also a line of the Subject Expert's concept sample (logged v3, 16 Dec, per HoO G3 condition 7).
At this phonics stage many short lines are bound to coincide; the voice lane names "Nan gets on. Tam gets on. Peg the hen gets on!" as the model device.

## KDP disclosure (settled by Mr P's creation policy, 15 Dec 2026)
All parts (text, art, layout, cover) are AI-created and Mr P reviews everything and gives the go-ahead. KDP answers: **AI-generated text: yes. AI-generated images: yes.** The older draft below is kept for the record only.

## Draft KDP disclosure line (13 Dec, superseded)
"Text: AI-generated (written by an AI writing agent and checked by a phonics script), then reviewed and edited by [person, role] before publication."
As things stand no person has written or edited the text, so under KDP's rules the text must be disclosed as AI-generated. KDP says text stays AI-generated even if a person substantially edits it afterwards; only a text a person writes afresh (with AI as a helper) avoids disclosure. That is Mr P's call. Art disclosure is not yet decided (G0 open issue 5).

### 2026-12-16, MS-TAM (done by Claude Duet acting as lantern-learning-illustrator)
- New ChatGPT chat in Mr P's Chrome, used only for this book ("Tam and the Big Red Bus - Acacia Lantern"). Sent STYLE and MS-TAM word for word as one attached file (tam-task1.txt). Image 1 came back 3:2, 1536 x 1024 px (the largest ChatGPT gave).
- My check: flat colour, one even charcoal outline, red top with one cream band, green knee shorts, black one-strap sandals, small eyes with no shine, five expressions as asked, no letters. FAIL: more than five cornrows in the back view and more than five braids and ten beads; the slight out-of-register colour offset is missing. Sent a fix for those two only.
- Second MS-TAM image: kept as Tam's reference and saved to Mr P's Downloads as tam-MS-TAM.png. Back view still shows six cornrows (not five) and about seven bead clusters; the out-of-register offset is still faint. I stopped asking, because image tools rarely count small parts, and told ChatGPT to keep her hair exactly as on this sheet. Open item for the G4 review: either accept six rows and change character-sheets.md to match, or fix at G5 (Head of Ops to decide; not a safety or fact issue).

### 2026-12-16, MS-PEG (done by Claude Duet acting as lantern-learning-illustrator)
- Checks: two legs on every view; yellow beak and feet; red comb with four to five points; two red wattles; black tail and neck ring on white; front, three-quarter, side and back; asleep, alert with raised-feather lines, settled on the cap, pecking, neck stretched, in the bun cup. No chick shape, no big eyes, no yellow comb, no extra legs.
- Notes: feet show three forward toes and a small back toe only on some views; the bun cup reads more like an eggshell than a floury bun cup (ChatGPT also said the cup hides her feet). Fix in the page prompts at G5 (P-pages with the bun cup). PASS for the model sheet. Saved as tam-MS-PEG.png (1536x1024, blob 1420477).
- MS-DAD-NAN sent.

### 2026-12-16, MS-DAD-NAN (done by Claude Duet acting as lantern-learning-illustrator)
- Dad: tallest, lean, long face, pointed chin, neat moustache, close loops of hair, Hill green shirt with rolled sleeves, charcoal trousers; red cap with no logo on one head; big grin, dozing, cross-eyed looking up. Nan: shorter and rounded, smile lines, grey at the temples, slight stoop; green headwrap knotted front-top with yellow circles and red leaves, no writing; wrap dress with a wave border; half-smile, laughing, firm with a wooden spoon. No writing anywhere.
- Note: Nan's dress is a full red rather than a light red tint; told ChatGPT to use a lighter tint in pages. PASS. Saved as tam-MS-DAD-NAN.png (1536x1024, blob 1712685). MS-KEN-PASSENGERS sent.
- MS-KEN-PASSENGERS: Ken with plain Hill green peaked cap, short beard, cream shirt with green shoulder strips, green trousers; front, side, back, seated waving, seated turned round laughing. Passengers: young woman with short locs and yellow blouse; older man with grey hair, round glasses, green jacket; woman in her forties with a short crop and a cream dress with a red border. No badges, numbers or writing. PASS. Saved as tam-MS-KEN-PASSENGERS.png (1536x1024, blob 1423862). MS-BUS sent.

## 2026-12-16 MS-BUS (done by Claude Duet acting as lantern-learning-illustrator)
- Checked: exactly side-on facing left, two wheels on the road strip, front door ahead of the front wheel, red body, five yellow stars on the skirt, green wave band, yellow and cream rear stripes, flower rosettes at the corners, no words, route numbers, plates, logos, faces or roof items, no shine. Interior view looks down the aisle to the open door; the dashboard has a steering wheel with one yellow round button at its centre, which serves as the horn. PASS.
- Note for page prompts: the horn button should sit on the dashboard where Peg can peck it (SF-45), not only in the wheel; say this in SF-45.
- Saved as tam-MS-BUS.png (blob 1449665). Sent MS-CAT-PROPS next.

## 2026-12-16 MS-CAT-PROPS and MS-FACES (done by Claude Duet acting as lantern-learning-illustrator)
- MS-CAT-PROPS: cat with real proportions, wedge head, long tail, yellow coat with red-brown tabby stripes; side, sitting, curled asleep, cross with fur on end as a zig-zag outline, mouth closed, no teeth, no claws (ears are back rather than fully flat). All twelve props, no writing. The wooden spoon is yellow and the bun tin is a rectangle; told ChatGPT to draw a wood-brown spoon and a round tin in pages. PASS with notes. Saved as tam-MS-CAT-PROPS.png (blob 1315671).
- MS-FACES v1: layout right, but I sampled the skin in the picture: Dad about #80492A (asked #4A2E1F), Nan about #8D512E (asked #5C3A26), Tam about #945631 (asked #7A4B30). All three lightened and nearly the same. FAIL on skin (respect rule, "avoid lightening the skin"). Saved for the record as tam-MS-FACES.png (blob 1303528), not for use. Retry sent with the measured values and the exact colours.
- Follow-up for G4: sample the skin on every earlier Tam sheet (MS-TAM, MS-DAD-NAN, MS-HEADSWAP) once the files are in Drive; any lightened sheet is redone.
- MS-FACES v2: skins sampled at Dad about #552E1D (asked #4A2E1F), Nan about #6C3E25 (asked #5C3A26), Tam about #854D2E (asked #7A4B30). Much closer than v1 and in the right order, darkest to lightest; ChatGPT said itself they are still a touch lighter. PASS with note: the G5 colour pass pulls each skin to its locked hex, and Mr P looks at the sheet before page art. Bottom row (cream inner lines) chosen provisionally and recorded in visual-lane-change.md. Saved as tam-MS-FACES-v2.png (blob 1289410). Sent MS-HEADSWAP next, in the cream-line style with the exact skins.
- MS-HEADSWAP v1: seven heads in a row, each with its own hair and clothes (Tam's beaded braids, Dad's moustache, Nan's headwrap, Ken's cap and beard, locs, grey hair with glasses, short hair with earrings), so the hair test passes. But every face has the same eyes, nose and open red smile, which the prompt says to avoid, and the skin went lighter again: Tam about #945B36 (asked #7A4B30), Dad about #724128 (asked #4A2E1F). FAIL on faces and skin. Saved for the record as tam-MS-HEADSWAP-v1-not-for-use.png (blob 1164171). Fix sent: approved face-test skins, a different mouth, nose and eyes for each person, cream inner lines including mouths.

## 2026-12-16 MS-HEADSWAP v2 (done by Claude Duet acting as lantern-learning-illustrator and Subject Expert)
- Asked for the approved skins and a different mouth, nose and eyes for each face, with cream inner lines.
- Sampled 6x6 blocks on the saved image: Tam #835031 to #865332 (asked #7A4B30), Dad #5D3723 (asked #4A2E1F), Nan #6F442B (asked #5C3A26). All three are much closer than v1 and in the same order (Dad deepest, then Nan, then Tam); still a little light, so the G5 colour pass sets them to the locked hex as before. Ken and the passengers each have their own deep or mid-brown skin (one passenger #C58A62, a lighter brown, which is a real skin tone and not a lightened lead).
- Every face now has its own eyes, nose and mouth (moustache, beard, glasses, closed smiles, one neutral mouth); only Tam laughs with an open mouth. Cream monoline inner features throughout. Hair and clothes stay distinct. No text. PASS with the same colour note as MS-FACES v2.
- Saved as tam-MS-HEADSWAP-v2.png (blob 1167891). The v1 image stays marked not for use.

## 2026-12-16 SF-45 style frame v1 (done by Claude Duet acting as lantern-learning-illustrator and Subject Expert)
- Tool: ChatGPT image (6.2 Sol Medium), Tam chat, prompt SF-45 with the approved head line-up prefix. Image 1536 x 1024, blob 1637434. Not downloaded.
- Checked against the brief: Peg stands on the dashboard pecking the round red horn button; Ken in the driver's seat on the right (right-hand drive, as in Kenya), smiling with his mouth closed, hand lifted; Nan and Tam at the open door on the left, Nan holding Tam's hand; Tam points at Peg with her mouth wide open, and hers is the only open mouth; market through the windscreen with yellow mangoes, green avocados, red tomatoes and folded cloth; no signs, letters or price tags.
- Layout: top 6% is bus frame only; nothing important in the left 7% (Nan's dress starts at about 9%); the bottom 12% is plain cream. PASS on layout.
- Skin sampled (median of skin pixels in each face): Tam about #A75D32 (asked #7A4B30), Nan about #94512C (asked #5C3A26), Ken about #BB6F40 (asked #9A6844). All lighter and more orange than locked. FAIL on skin (policy: no lightened skin).
- Fix sent: same picture, skin only, to the three locked hexes.

## 2026-12-16 SF-45 style frame v2 (done by Claude Duet acting as lantern-learning-illustrator and Subject Expert)
- Tool: ChatGPT image, same chat, skin-only fix request. Image 1536 x 1024, blob 1622571.
- Composition, poses, faces, Peg, market, horn button and the calm cream bottom band are unchanged from v1 (compared side by side).
- Skin sampled: Tam about #8F512D (asked #7A4B30), Nan about #6E3E23 (asked #5C3A26), Ken about #AD663C (asked #9A6844). Much closer than v1, darkest to lightest in the right order, Nan matching the approved line-up. Still a touch light and warm.
- PASS with note: skins are flat fills, so the G5 colour pass replaces each with its locked hex before layout; Mr P looks at this frame before page art. Downloaded to Mr P's Downloads as tam-SF-45-v2.png. v1 is not for use.

## 2026-12-16 COVER-FRONT v1 (done by Claude Duet acting as lantern-learning-illustrator and Art Director)
- Tool: ChatGPT image, Tam chat, prompt tam-COVER-FRONT. Square 1254 x 1254. Not downloaded.
- Right: upper third is calm flat Sun yellow with nothing in it; bus exactly side-on facing left, matatu-style pattern as the bus sheet (stars, green wave, rear stripes, corner flowers, no words or plate); Tam and Nan at the open front door in the left third, holding hands, mouths closed; Peg on Ken's green cap in the cab window; Ken square jaw, short beard; Nandi flame tree on a green hill behind the rear; no lettering.
- Wrong: (1) skin drifted lighter than style frame SF-45 v2. Measured face medians: Tam #A76332 (asked #7A4B30), Nan #96562B (asked #5C3A26), Ken #BE743F (asked #9A6844). (2) No plain cream bottom-right area: the bus rear fills it and the cream road is a thin strip. (3) The bus nose and mirror sit about 2% from the left edge, inside the 5% safe margin.
- FAIL. Fix sent for those three points only.

## COVER-FRONT v2 — checked 2026-12-16 (done by Claude Duet acting as lantern-learning-illustrator)
- 1254x1254. Measured skin (median of face pixels, run by Claude): Tam #774222 (asked #7A4B30) PASS; Nan #754121 (asked #5C3A26) FAIL, same as Tam, should be the darkest; Ken #B46D3A (asked #9A6844) FAIL, too light.
- Cream road now fills the whole bottom quarter PASS. Bus nose about 9% from the left edge PASS. Layout, Peg on Ken's cap, bearded Ken, Nandi flame tree, mouths closed, no lettering PASS.
- Verdict: RETURN (skin only). Fix sent: keep everything, darken Nan to about #5C3A26, Ken to about #9A6844. If v3 still misses, keep the best version and raise a Decisions row for Mr P.

## COVER-FRONT v3 — checked 2026-12-16 (done by Claude Duet acting as lantern-learning-illustrator)
- Same layout as v2. Measured skin: Tam #AD6A39 (was #774222 in v2; now too light) FAIL; Nan #6D4022 (asked #5C3A26; darker than v2) PASS; Ken #AD6B3A (asked #9A6844) FAIL.
- Second return on the cover, so escalated: Decisions row D-036. Recommendation: keep v2 and darken Nan and Ken with a masked colour shift at layout (G5), then Mr P checks.
- Both v2 and v3 downloaded to Mr P's Downloads as tam-COVER-FRONT-v2.png and tam-COVER-FRONT-v3.png.

## COVER-BACK-SPOT v1 (Peg pecking) — checked 2026-12-16 (done by Claude Duet acting as lantern-learning-illustrator)
- Peg matches her model sheet: white body, red comb and wattle, black neck ring, brown tail, yellow legs; small grass patch; plain cream ground for clean cut-out. No text. PASS.
- Verdict: KEEP. Downloaded as tam-COVER-BACK-SPOT-v1.png. Tam's page art now waits for Mr P's model-sheet reviews, so the art slot passes to the Activity Book cover.

## 2026-12-17 House art rules audit (done by Claude Duet acting as lantern-stories-illustrator)
- Rules (Mr P, 17 Dec): females in dresses or skirts with blouses; boys no twisted hair; no piercings; no devil horns.
- The model sheet prompt gave Tam (a girl) knee shorts, so every Tam picture broke the rule: MS-TAM, the inside-the-bus style frame, the cover versions and the head line-up.
- HEADSWAP line-up: Tam, Nan and two women passengers drawn with earrings. Breaks the rule.
- Fine: Dad, Ken, the man passenger (trousers fine), Nan's wrap dress, the hen spot, the bus sheet.
- Prompt file updated: house-rules header; Tam in a Bus red blouse and Hill green knee-length skirt, no earrings.
- Redo order: MS-TAM, then HEADSWAP, then the style frame, then the cover. MS-TAM redo sent.
- MS-TAM v2: KEEP. Hill green knee-length skirt, red blouse with cream band, sandals, same cornrows and beaded braids, no earrings. Saved as tam-MS-TAM-v2.png.
- HEADSWAP v2: KEEP. No earrings on anyone. Tam's beads are on the braid ends (they hang by her cheeks in front view; they are braid beads, not earrings). Dad's hair is a close cap of small curls, not twists. Saved as tam-HEADSWAP-v2.png.
- Style frame redo sent (Tam in a skirt, no earrings). Cover redo next.
- Style frame v3 (inside the bus): KEEP. Tam in the Hill green skirt and red blouse, Nan in her wrap dress and head wrap, no earrings on anyone (checked close up), Ken bearded with short hair under his cap. Saved as tam-SF-45-v3.png. Earlier style frames are not for use.
- Cover redo sent: same layout as cover v2, only Tam's clothes changed, skin order Nan darkest, no earrings.
- Cover redo v4 (first try): house rules PASS (Tam in skirt and blouse, Nan in wrap dress, no earrings, Ken short hair under cap). Layout FAIL: bus mirror about 2.5% from the left edge and the rear almost at the right edge (safe margin is 5%), cream road a thin strip with no calm bottom-right area. One layout-only fix sent (bus about 15% smaller, 7% in from each side, cream road the bottom quarter). Not downloaded.
- Cover v5 (after the layout fix): house rules PASS. Bus mirror and rear both about 11% in from the edges PASS. Upper third calm Sun yellow PASS. Cream road about 17% of the height, not the 25% asked, but calm and unbroken across the whole width, so the bottom-right lockup (about 16% of the cover height) fits. KEEP with that note. Saved as tam-COVER-FRONT-v5.png. Skin still goes through the D-036 colour shift at G5. Covers v2, v3 and the v4 first try are not for use.
