# G1 research brief v1: Tam and the Big Red Bus

- Researcher: lantern-learning-researcher (done by Claude Duet acting as lantern-learning-researcher). Date: 2026-12-16.
- Method: WebSearch and WebFetch. Many pages came through a summarising fetch, some as stored copies (marked); quotes are short. Every source checked 2026-12-16. ChatGPT was not used for any fact. No earlier research or fact-check file existed for this title.
- Scope (plan, G0 and G3 conditions): 1 phonics sound order and its licence; 2 dyslexia-friendly typography; 3 Andika licence; 4 KDP trim, page and price facts; 5 setting and culture facts in the art notes; 6 child-safety facts; 7 title check (separate file).

## 1. Phonics sound order (concept, `tools/decodable_check.py`)
| Claim | Verdict | Source |
|---|---|---|
| Our order is *Letters and Sounds* (DfES 2007) Phase Two: Set 1 s a t p; Set 2 i n m d; Set 3 g o c k; Set 4 ck e u r; Set 5 h b f ff l ll ss | **TRUE**, matches the script's `SETS` exactly | *Letters and Sounds: Principles and Practice of High Quality Phonics*, DFES-00281-2007, Phase Two, one set per week. https://assets.publishing.service.gov.uk/media/5a7aa7b6e5274a34770e630c/Letters_and_Sounds_-_DFES-00281-2007.pdf (read via WebFetch, stored copy 16 Dec 2026; direct download blocked by our network) |
| Phase Two tricky words are the, to, go, no (with I in week 5) | **TRUE**. Our tricky words: the, to, I, no, go **plus "into"** | Same document. **"into" is not a Letters and Sounds tricky word**: it is our own (decodable "in" + taught tricky "to"). Keep it, but say so in the grown-ups' note, never "the Letters and Sounds tricky words" |
| Licence: we use only the order of sounds, no text | Order is a fact, not protected expression; the publication page also states "All content is available under the Open Government Licence v3.0, except where otherwise stated", © Crown copyright | GOV.UK, "Letters and sounds", DfE, first published 1 April 2007: https://www.gov.uk/government/publications/letters-and-sounds (stored copy 28 Nov 2026). The PDF itself carries "© Crown copyright 2007" and no separate reuse notice. **Settled:** no permission needed; optional credit on the copyright page: "Sound order follows Letters and Sounds Phase Two (DfES, 2007), Crown copyright, Open Government Licence v3.0." Copy no text, tables or pictures from it |
| Status today | Letters and Sounds 2007 is **no longer a DfE-validated SSP programme** (removed from the validated list, spring 2022: it "doesn't provide the support, guidance, resources or training needed"); schools "don't have to stop using" it. The current list (updated 2 Dec 2026) holds programmes "based on Letters and Sounds" (e.g. Little Wandle Letters and Sounds Revised) and asks schools to use resources that "exactly match the Grapheme Phoneme Correspondence (GPC) progression" of their own programme | DfE Education Hub blog, 17 May 2021: https://educationhub.blog.gov.uk/2021/05/17/the-removal-of-letters-and-sounds-2007-from-the-departments-list-of-validated-phonics-programmes-teachers-questions-answered/ ; GOV.UK list: https://www.gov.uk/government/publications/choosing-a-phonics-teaching-programme/list-of-phonics-teaching-programmes (stored copy 14 Dec 2026) |

**Rules for copy and the listing (Marketer, Book Designer):** never claim the book is "DfE validated", "matched to" or "aligned with" any named programme. Say what is true: "uses only these sounds, in this order" and list them (concept already does this on the back cover). US orders differ; naming the sounds lets any teacher check fit.

## 2. Dyslexia-friendly typography
Source: British Dyslexia Association, *Dyslexia Style Guide* (file name and upload stamp show the **2023** edition; the PDF gives no edition line): https://cdn.bdadyslexia.org.uk/uploads/documents/Advice/style-guide/BDA-Style-Guide-2023.pdf?v=1680514568 (stored copy).
| BDA advice | Our spec (design-spec 2, 3, 10) | Fit |
|---|---|---|
| Sans serif (examples Arial, Comic Sans, Verdana, Century Gothic, Calibri, Open Sans) | Andika (sans serif literacy face) | Fits the type of face; the guide does not name Andika |
| 12-14 pt for adults; larger on request | 26 pt story text | Larger: right for ages 4-6 (house choice, not a BDA figure) |
| Line spacing 1.5 / 150% preferable | 26/40 pt = 154% | Fits |
| Left align, no justification | Ragged right, no hyphenation | Fits |
| Avoid underlining and italics; bold for emphasis; no capitals for continuous text | No italics/underline; bold only for titles | Fits |
| Cream or soft pastel background, not white | Paper #FBF6EC panel | Fits |
| Headings at least 20% larger | Title 32 pt vs 26 pt (23%) | Fits |
| 60-70 characters a line; avoid multiple columns | Longest line 27 characters, one column | Fits |
The guide says nothing about children or single-storey a/g. **Claim wording:** "Set in a clear literacy typeface with layout that follows the British Dyslexia Association's style guide" is supportable; "dyslexia-friendly" alone is a loose term, and "for dyslexic children" or any reading-outcome claim is not supported by anything here.

## 3. Andika (reading font)
| Claim | Verdict | Source |
|---|---|---|
| Andika is made for literacy and beginning readers, with letters "not readily confused with one another" | TRUE | SIL, Andika home: https://software.sil.org/andika/ (current release **7.000, 3 June 2025**; the design spec's "6.2" is out of date) |
| Single-storey a and g are the default; double-storey forms are an alternate (`ss01`) | TRUE | https://en.wikipedia.org/wiki/Andika_(typeface) (stored copy; "for double-story a and double-story g, append ss01=1") |
| Licence: SIL Open Font License 1.1 | TRUE. "Copyright (c) 2004-2026 SIL Global"; OFL 1.1, 26 Feb 2007 | https://github.com/silnrsi/font-andika/blob/master/OFL.txt (stored copy 19 Nov 2026) |
| May be used in a sold printed book and embedded in PDF/EPUB | TRUE. OFL condition 5: "The requirement for fonts to remain under this license does not apply to any document created using the Font Software"; condition 1 bans only selling the font by itself. OFL site: "You can use them in books ... no acknowledgement is required" | OFL.txt (above); https://openfontlicense.org/ (stored copy 16 Dec 2026) |
**Decision status:** Andika as the reading face is **still Mr P's decision (dashboard D-006)**, with the Group Chief Book Designer's agreement. The licence is no bar. Recommended default in the design spec; Alegreya Medium stays the specified fallback.

## 4. KDP facts (paperback 8.5 x 8.5 in, 48 pp; Kindle fixed layout)
| Fact | Value | Source |
|---|---|---|
| 8.5 x 8.5 in is a KDP paperback trim | Yes. Black 24-590 pp; **standard colour 72-600 pp**; premium colour 24-590 pp | Set Trim Size, Bleed, and Margins: https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 |
| Page size with bleed | 8.625 x 8.75 in; inside margin 0.375 in (24-150 pp); outside margins with bleed at least 0.375 in | same page |
| Trim category | **Large trim** ("more than 6.12 inches (155.5 mm) in width") | Printing Cost: https://kdp.amazon.com/en_US/help/topic/G201834340 (no stored-copy note) |
| Print cost, premium colour, large trim, 42-828 pp | US $1.00 + $0.08/page; UK £0.85 + £0.0598; EU €0.75 + €0.0715. At 48 pp: **$4.84, £3.72, €4.18** | same page |
| Print cost, premium colour, large trim, 24-40 pp | Fixed $4.20, £3.24, €3.61 | same page |
| Standard colour at this trim | Needs 72+ pp; large trim $1.00 + $0.0402/page (72 pp: $3.89) | same page |
| Royalty | 60% at or above $9.99 / £7.99 / €9.99 (50% at or below $9.98 / £7.98 / €9.98); royalty = rate x list price - printing cost; Expanded Distribution 40% | Paperback Royalty: https://kdp.amazon.com/en_US/help/topic/G201834330 (stored copy 27 Oct 2026). Note: this page says trim does not affect printing cost; the Printing Cost page has large-trim rows. The budget uses the higher large-trim cost |
| Kindle 70% band | US $2.99-$12.99 (from 7 July 2026), UK £1.77-£12.99, EUR €2.69-€12.99 | eBook List Price Requirements: https://kdp.amazon.com/en_US/help/topic/G200634560 (stored copy 27 Oct) |
| Kindle 70% conditions | Delivery $0.15/MB, £0.10/MB, €0.12/MB; price at least 20% below any physical edition | Digital Pricing: https://kdp.amazon.com/en_US/help/topic/G200634500 (stored copy 27 Oct) |
| AI disclosure | KDP asks about AI-generated text and images; Mr P's creation policy (15 Dec 2026) makes both AI-generated | `hq/policies/ai-and-rights.md` (KDP G200672390, checked 12 Dec) |
Fixed-layout pop-up rules, cover and barcode facts are already sourced in `design/design-spec.md` sections 8-9 (KDP pages read 13 Dec); not repeated.

## 5. Setting and culture (art notes; the town is never named)
| Claim in the art notes | Verdict | Source |
|---|---|---|
| Kenya drives on the left, so a bus's door is on its left (kerb) side; a bus facing left on the page shows its door | Left-hand traffic **TRUE**. Door side follows from it [Kenyan reader to confirm on a real bus] | Kenya Tourism Board, Magical Kenya, "Travel Kenya by road": "traffic flows on the left side of the road." https://magicalkenya.com/travel-by-road/ |
| Painted vehicle art is a Kenyan tradition, and real designs carry words, slogans and portraits | TRUE: matatu graffiti is described as mural-style art on urban public-transport vehicles, drawing on sociocultural, religious and political themes and hip-hop's "terse verbal symbolism" | Kamau Wango, "'Matatu' Graffiti as an Avenue for Self-Expression and Social Commentary among the Youth in Nairobi, Kenya", *East African Journal of Arts and Social Sciences* 2(1), 2020, pp. 87-103, Kenyatta University repository: https://ir-library.ku.ac.ke/items/573e0613-b138-4c17-a85d-3a52fba465ce/full ; University of Nairobi, "Matatu Design Culture: An Iconological Analysis": https://uonjournals.uonbi.ac.ke/ojs/index.php/adrj/article/view/1186 |
| Our bus shows only stripes, stars, waves and rosettes, no words, portraits or brands | A design choice (decodable rule, B9). **The lion is dropped** (Chief Subject Expert G3 point (b): it leans to "Africa = wildlife", and neither source names animals as typical). Which abstract motifs read as Kenyan is the Kenyan reader's call [TO VERIFY by reader]. Whether a full-size decorated bus (not a minibus) reads true is also for the reader [TO VERIFY by reader] | as above |
| Sukuma wiki (a kale) in Nan's plot | TRUE: "East Africa's staple fresh vegetable", "commonly grown by subsistence farmers" | Cornell Chronicle, 16 Sep 2015: https://news.cornell.edu/node/284785 |
| Hens are common household birds in Kenya | TRUE: nearly 58 million birds reared in 2020, "Over 80 percent of these are Indigenous breeds", mostly small-scale household flocks | Kenya News Agency (Government of Kenya), "KALRO technologist roots for kienyeji chicken": https://www.kenyanews.go.ke/kalro-technologist-roots-for-kienyeji-chicken/ (stored copy) |
| Nan's headwrap: no text panel because real kanga carry a written message | TRUE: kanga have a border (*pindo*), centre (*mji*) and "a written message (*jina*)", now in Kiswahili, "often using proverbs or religious messages"; worn as skirts, shawls, turbans | Smithsonian Center for Folklife, Phyllis Ressler, 19 Jun 2014: https://festival.si.edu/blog/2014/a-cloth-of-many-meanings-the-khangas-role-in-kenyan-culture/ |
| New hill landmark (replaces the flat-topped acacia, Chief Subject Expert G3 portfolio point 2): **Nandi flame tree** (*Spathodea campanulata*) | TRUE as a Kenyan town tree: indigenous, "widely planted as an ornamental and avenue tree", rounded crown 10-15 m, "bright orange-red clusters ... a yellow edge on the frilly petals"; flowers in Nairobi in May and August | World Agroforestry (ICRAF), Useful Trees of Kenya, *Spathodea campanulata*: https://apps.worldagroforestry.org/usefultrees/pdflib/Spathodea_campanulata_KEN.pdf . Palette fit: flowers Bus red with Sun yellow edges (knock-out, no overprint), leaves Hill green |
| "Nan" for a Kenyan grandmother | Not a fact question. "Nan" is used as her name (decodable at set 2); whether it reads naturally is the Kenyan reader's advice (Chief Subject Expert point (a)) | none needed |
| Edition (G0 condition: UK- or US-first) | Concept chose **edition-neutral English**; no Mr P decision yet. Words to listen for: "mad" (UK adult may hear "crazy"), "tin" (US "can"); the Chief Writer left both to the phonics reader | `G3-submission-v2.md` W2; plan Decision 5 |

## 6. Child-safety facts used in the art
| Claim | Verdict | Source |
|---|---|---|
| Story 3: Tam pours groundnuts and does not eat them | Right for ages 4-6: "Whole nuts should not be given to children under 5 years old, as they can choke on them." | NHS, Foods to avoid giving babies and young children: https://www.nhs.uk/baby/weaning-and-feeding/foods-to-avoid-giving-babies-and-young-children/ (stored copy 16 Dec 2026) |
| Story 1: pan not banged at anyone's ear | House safety ruling (Chief Subject Expert, G3), not a sourced fact; art puts the pan a step away | `G3-submission-v2.md` |

## 7. Title check
`research/title-check-2026-12-16.md`: exact title free in the searches we could run; "Tam" is a common decodable name (US, UK, Australian schemes); "The Big Red Bus" is a stock phrase (Collins phonics reader, 2006). Google Books API (quota) and Amazon (robots) could not run: Amazon search is a Mr P step before G7.

## Open [TO VERIFY] items (none load-bearing for the text)
1. Door side, abstract bus motifs and whether a full-size painted bus reads true: Kenyan reader (Mr P's list).
2. Amazon title search: Mr P before G7.
3. KDP figures re-checked on the live pricing screen at G7 (Head of Operations).
