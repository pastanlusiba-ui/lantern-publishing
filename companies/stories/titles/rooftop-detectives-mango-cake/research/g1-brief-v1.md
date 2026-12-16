# G1 research brief v1: The Rooftop Detectives: The Case of the Missing Mango Cake

Done by Claude Duet acting as lantern-stories-researcher; section 6 (KDP specs) done by Claude Duet acting as lantern-stories-book-designer. Date: 2026-12-16. All sources read on 2026-12-16 with WebSearch/WebFetch unless marked. "Stored copy" = the fetch tool served a saved copy, date shown.
ChatGPT's notes in `manuscript/manuscript-ch1-3-chatgpt.md` were used as leads only; nothing below rests on them.

**How to read the status column:** VERIFIED = read in the source named. COMPUTED = worked out by script from a published method. [TO VERIFY] = not yet cleared, with what clears it. KR = needs the Nairobi-based Kenyan reader (a person; Mr P's item), even where a source exists, because it is about everyday usage.

## Summary for the Writer (the rules this brief sets)
1. Set the book in the **mid-August school holiday** (Term II closes 31 Jul, Term III opens 24 Aug 2026). Friday evening to Saturday afternoon.
2. **Cool, often cloudy August**: Cucu's two cardigans are right.
3. **Sunset about 6.40pm** in August; the warm low "golden" light runs from about 6.10pm. Kevin films at about 6.10.
4. **The jacaranda is green in August** (it flowers Oct-Nov). No purple flowers anywhere in this book.
5. **Monkeys: vervet monkeys** (black face ringed with white fur, grey-olive body, long black-tipped tail). Never fed; food kept inside. Red herring only.
6. **Mangoes are out of season in August**: Mrs Achieng' froze pulp in February and hunted down the last good fresh fruit.
7. **Swahili**: a few everyday words where people would use them (table 5.1), no italics, no in-line translation. **Sheng: almost none** (it dates fast). Every word goes to the Kenyan reader.
8. **Print**: 5.5 x 8.5 in paperback, black ink, cream paper, about 176 pages; reflowable Kindle.

## 1. Setting: Kilimani, Nairobi
| # | Fact | Source | Status |
|---|---|---|---|
| 1.1 | Kilimani changed from single-storey homes with gardens to apartment blocks and high-rises; residents say "green spaces are vanishing". Some developers built up to 15 floors where 4 is the limit. | Nation, "Changing face of Nairobi's Kileleshwa, Kilimani" https://nation.africa/kenya/counties/nairobi/changing-face-of-nairobi-s-kileleshwa-kilimani-4386312 (stored copy, undated; events to 2023) | VERIFIED |
| 1.2 | So a 50-year-old, six-storey block with a big old tree in the compound fits Kilimani: an older block among newer towers. | Inference from 1.1 | KR |
| 1.3 | Kilimani is on Nairobi Water's rationing lists (with Lavington, Kileleshwa and others). Rationing makes rooftop storage tanks normal. | The Star, 12 Jun 2025 https://www.the-star.co.ke/counties/nairobi/2025-06-12-sakaja-hits-affluent-estates-with-water-rationing-for-fair-distribution (stored copy) | VERIFIED (rationing); tanks on roofs KR |
| 1.4 | Ch1's chat ("whether the water was back") is accurate texture for Kilimani. | 1.3 | VERIFIED |
| 1.5 | Guards keeping visitor and vehicle logs: on 15 Jan 2024 the Private Security Regulatory Authority directed accommodation providers to "record and temporarily withhold identification documents" of clients and to have security officers keep "a current and accurate log of all vehicles" entering and leaving. Ordinary residential blocks with a guard and a visitor book are a related, common practice. | Capital FM https://capitalfm.africa/state-directs-accommodation-providers-to-record-visitors-temporarily-hold-ids/ (stored copy) | VERIFIED (the directive); residential practice KR |
| 1.6 | Rooftop washing lines and a roof key kept in the lobby with a sign-out sheet. | none found | KR (plot device; low risk) |
| 1.7 | Residents' group chats: show as "the residents' chat", no app name (concept rule). | concept.md | rule |

## 2. Time: August holidays, weather and light
| # | Fact | Source | Status |
|---|---|---|---|
| 2.1 | 2026 school calendar: Term II 27 Apr - 31 Jul; August holiday ends 21 Aug; Term III opens 24 Aug. | The Star, 13 Oct 2025 https://www.the-star.co.ke/news/2025-10-13-government-releases-2026-academic-calendar | VERIFIED (2026 only; 2027 calendar is being restructured per Nation, so keep the book's dates vague: "the August holidays") |
| 2.2 | Kenya's cooler season normally runs June to the first or second week of September; "August is considered a colder month"; cool, cloudy conditions over Nairobi and the highlands east of the Rift, with intermittent rain. | Nation, quoting the Kenya Meteorological Department (KMD) https://nation.africa/kenya/climate/kenya-met-why-nairobi-is-so-cold-this-august-5562838 (stored copy, undated) | VERIFIED |
| 2.3 | Nairobi sunrise/sunset in August 2026: 1 Aug 06:37 / 18:41; 14 Aug 06:35 / 18:39; 21 Aug 06:33 / 18:38. Civil twilight ends about 19:01. The sun drops below 6 degrees (the usual "golden hour" definition) at about 18:11. | COMPUTED with the NOAA solar-position equations (lat -1.29, long 36.82, UTC+3) in Python; cross-checked: weather2travel gives 1 Aug 06:37/18:41, 16 Aug 06:35/18:39 https://www.weather2travel.com/kenya/nairobi/august/ | VERIFIED |
| 2.4 | So: Kevin's golden light at about 6.05-6.20pm is right; at 7.00pm it is almost dark (fits Cucu's torch in the outline). | 2.3 | VERIFIED |
| 2.5 | Nairobi's jacarandas flower in October-November; in August the tree is in green leaf. | Citizen Digital, 25 Nov 2026 https://citizen.digital/article/jacaranda-season-booming-trees-transform-nairobi-with-beautiful-canopy-of-purple-n394550 ; The Star, 17 Oct 2020 https://www.the-star.co.ke/news/2020-10-17-its-that-time-when-nature-trumpets-jacarandapropaganda (search result) | VERIFIED (Citizen); the concept's "purple flowers in August" is wrong and is dropped |

## 3. Monkeys (red herring only)
| # | Fact | Source | Status |
|---|---|---|---|
| 3.1 | Vervet monkeys live in Hurlingham (next to Kilimani) in big trees, raid homes for food and have snatched phones. | The Standard, "Monkeys stealing phones from Hurlingham women" https://www.standardmedia.co.ke/entertainment/county-nairobi/article/2000201720/monkeys-stealing-phones-from-hurlingham-women (page shows "10yrs ago") | VERIFIED (older report) |
| 3.2 | Sykes' monkeys in Nairobi are reported around Nairobi National Park, the KWS headquarters, Karen and Langata, and golf courses with big trees; they "enter homes to grab food like fruit". | The Star, 6 Apr 2019 https://www.the-star.co.ke/news/2019-04-06-the-skyes-monkeys | VERIFIED |
| 3.3 | **Decision:** use **vervet monkeys** for Kilimani (closest documented); do not name the species in the story ("monkeys"), show vervets in the art. Sykes' would need a leafier suburb. | 3.1, 3.2 | Researcher recommendation |
| 3.4 | Vervet look: back and sides mottled grey-brown to olive; belly white or off-white; hands and feet black; face black, "ringed in white" by white cheek whiskers and brow fur; long tail, darker on top, black tip; males about 30% bigger; adults 3.4-8 kg. | San Diego Zoo Wildlife Alliance Library fact sheet https://ielc.libguides.com/sdzg/factsheets/vervet/characteristics | VERIFIED |
| 3.5 | Vervets are habitat generalists that "can survive in urban areas", are "adept at raiding crops", sleep in trees and need water. | Wisconsin National Primate Research Center, Primate Info Net https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-vervet-monkey/ | VERIFIED |
| 3.6 | Kenya Wildlife Service advice: do not feed monkeys; cover rubbish; do not leave food on balconies; close doors and windows when they are near; call KWS rather than handle them (toll-free line on the page; not printed in the book). | KWS https://kws.go.ke/why-do-monkeys-and-baboons-venture-into-homes-and-estates/ (stored copy) | VERIFIED |
| 3.7 | Rules for the book: the monkeys are never fed, chased or harmed and never harm anyone; nobody approaches them; adults model KWS advice (food inside, windows shut). The monkey theory is disproved by evidence (latched window, shut door, no lift-using monkeys), not by mocking it. | 3.6; HQ Chief Subject Expert G0 condition 3 | rule |

## 4. Food
| # | Fact | Source | Status |
|---|---|---|---|
| 4.1 | Makueni County mango calendar: flowering June-September, harvest September-February (lower zones September-November), dormancy April-June. | Government of Makueni County, Abridged Mango Production Calendar https://kilimo.makueni.go.ke/storage/publications/GoMC-KM-2026-7500.pdf | VERIFIED |
| 4.2 | Mango season "generally begins around November", peaks December-February, tails off March-April; "a few mangoes may still appear in stalls through May to July". | The Star, 28 Feb 2026 https://www.the-star.co.ke/sasa/lifestyle/2026-02-28-out-and-about-why-you-should-enjoy-the-mango-season-while-it-lasts | VERIFIED |
| 4.3 | Leading mango counties: Makueni, Machakos, Kilifi, Kwale, Meru (HCD 2018, via KALRO). | KALRO https://kalro.org/divisions/crops/mango (stored copy) | VERIFIED |
| 4.4 | **So:** fresh mangoes are scarce and dear in mid-August. Mrs Achieng' froze mango pulp in February and found the last good fresh mangoes (for the top) after a search. This makes the cake more precious, which helps the story. | 4.1, 4.2 | rule; KR |
| 4.5 | Mandazi: "in more urban and central communities of Kenya it is known as mandazi" (mahamri on the coast); "generally served hot with morning or evening tea". | Smithsonian Folklife Festival 2014, Kenya: Swahili coastal cuisine https://festival.si.edu/2014/kenya/foodways-swahili-coastal-cuisine/smithsonian (stored copy 12 Dec 2026) | VERIFIED |
| 4.6 | Chapati, pilau and samosas as party food in Nairobi. | none read | [TO VERIFY: one Kenyan food source] + KR. Low risk. |
| 4.7 | A mango cake is a home baker's choice, not a "traditional" dish; the text should never call it traditional. | judgement | rule |

## 5. Language and names
### 5.1 Glossary (words the book may use)
| Word | Meaning in this book | Who says it | Source | Status |
|---|---|---|---|---|
| Cucu | grandmother (Gikuyu; also written cũcũ) | everyone, for Zee and Tom's grandmother | The Standard: a Nairobi group "Cucu Jikinge (grandma protect yourself)" https://standardmedia.co.ke/entertainment/county-nairobi/article/2000222178/cucu-commando-how-grandmothers-smash-young-balls (usage source only) | VERIFIED usage; KR |
| bibi | grandmother; lady (Swahili) | not needed (Zee says Cucu) | NSW Dept of Education, *Bilingual Dictionary for ESL Beginners: Swahili* (2008) https://prod65.education.nsw.gov.au/content/dam/main-education/teaching-and-learning/curriculum/multicultural-education/eald/eald-bilingual-dictionary-swahili.pdf ; D.V. Perrott, *Concise Swahili and English Dictionary* (copy hosted by HSE) https://hist.hse.ru/data/2021/06/13/1440903614/D.V.%20Perrott%20-%20Concise%20Swahili%20and%20English%20Dictionary.pdf | VERIFIED |
| karibu | welcome; "Come in!" | Mrs Achieng', Cucu | NSW; Perrott ("karibu! Come in!") | VERIFIED |
| asante (sana) | thank you (very much) | adults | NSW | VERIFIED |
| sawa | okay | adults, Kevin | NSW | VERIFIED |
| pole | sorry (sympathy, not apology) | Mr Kamau, Cucu to Mrs Achieng' | NSW | VERIFIED; KR on use |
| keki | cake | optional | NSW | VERIFIED |
| embe | mango | optional | Perrott ("embe(ma), a mango") | VERIFIED |
| kima | monkey | optional | Perrott ("kima(-), 1 a monkey") | VERIFIED; tumbili [TO VERIFY] |
| askari | guard. Merriam-Webster gives two senses: an East African soldier serving a European power (older), and a police officer or guard. Perrott: "a soldier". | narration avoids it; Mr Kamau is "Mr Kamau" | Merriam-Webster https://www.merriam-webster.com/dictionary/askari (stored copy 9 Dec 2026); Perrott | VERIFIED; KR on today's use |
| Kitendawili? / Tega! | "I have a riddle." / "Let it come." | Cucu and the children (one riddle in the book, if the reader confirms) | African Proverbs, Sayings and Stories (afriprov.tangaza.ac.ke) https://afriprov.tangaza.ac.ke/?p=1283 | VERIFIED; KR (lane 4.8 asks the reader to confirm it fits Cucu) |
| mandazi | sweet fried dough, eaten with tea | Kevin's video, Cucu's kitchen | Smithsonian (4.5) | VERIFIED |
| poa | (Sheng) good, nice, cool | Kevin, at most once | Ogechi, N.O. (2005) "On Lexicalization in Sheng", *Nordic Journal of African Studies* 14(3) https://www.njas.fi/njas/article/download/258/243 | VERIFIED; KR |
| sasa | Swahili "now"; used as a casual greeting | Kevin, optional | none read for the greeting sense | [TO VERIFY] + KR; skip unless confirmed |
| Eh | exclamation of surprise or disapproval | Cucu, Mrs Achieng' | none | KR |
| Auntie | respectful address for an older woman (Kevin to Mrs Achieng') | Kevin, children | none | KR |

### 5.2 Sheng
- Sheng is "a widely used mixed code ... based on Swahili grammar" with words from other Kenyan languages, "used principally among the youth" in Nairobi (Githiora, C. 2002, "Sheng: peer language, Swahili dialect or emerging Creole?", *Journal of African Cultural Studies* 15(2) https://ir-library.ku.ac.ke/bitstreams/4fe749dc-ffa7-44dc-81bf-4420c09bff2b/download).
- It changes fast: "New words emerge daily, rendering yesterday's slang outdated" (The Standard, 7 Aug 2025 https://www.standardmedia.co.ke/amp/entertainment/article/2001526306/sheng-ever-evolving-cryptic-language-that-reveals-who-you-are-in-kenya).
- **Rule:** at most two or three Sheng words in the whole book, all from Kevin (14), and only words the Kenyan reader confirms are current and not rude. A wrong or dated Sheng word is the fastest way to lose Kenyan readers.

### 5.3 Names
| Name | Note | Source | Status |
|---|---|---|---|
| Achieng' | Luo name for a girl born around noon, "under the sun" (Ochieng for a boy) | Nation essay https://nation.africa/kenya/blogs-opinion/opinion/there-are-many-ways-a-child-can-be-given-a-name-338828 (undated) | VERIFIED |
| Odhiambo | Luo name, linked to birth in the evening | not covered by the source read | [TO VERIFY] (only needed if the text explains it; it should not) |
| Mwangi, Kamau, Wambui, Njeri | Kikuyu names | common knowledge | KR |
| Patel | Kenyan Asian family name | common knowledge | KR |
| Zee and Tom's family | Kikuyu family (Cucu, Mwangi); Tom's father is English (Hart). | bible | rule |

### 5.4 For the Kenyan reader (a person; Mr P's cost decision)
All KR rows above; how residents address each other (Mrs + given name or surname; "Mama Njeri"); the riddle opener for a Kikuyu grandmother in Nairobi; whether "askari" is neutral today; the block's gate, visitor book, roof key and washing lines; whether a mango cake bake-off reads as natural; every Swahili/Sheng word in the final text.

## 6. KDP specs (Book Designer)
Done by Claude Duet acting as lantern-stories-book-designer. Sources: KDP Help, read 2026-12-16 (most served as stored copies of 27 Oct 2026). Re-check on the live KDP screens at G7.
| # | Spec | Value | Source |
|---|---|---|---|
| 6.1 | Trim | **5.5 x 8.5 in** (regular trim; also on the list: 5 x 8, 5.06 x 7.81, 5.25 x 8, 6 x 9) | Set Trim Size, Bleed, and Margins https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 |
| 6.2 | Page range | 24-828 (white), 24-776 (cream) shown for 5 x 8 black ink | Print Options https://kdp.amazon.com/en_US/help/topic/G201834180 (stored copy; the tool returned only the 5 x 8 row, so the 5.5 x 8.5 row is [TO VERIFY], expected the same) |
| 6.3 | Interior | Black ink, **cream paper** (lane 8); no bleed (chapter heads sit inside the margins) | visual lane 8; 6.1 |
| 6.4 | Margins | Inside (gutter) 0.5 in for 151-300 pages; outside at least 0.25 in (no bleed). House choice: outside 0.5 in, top 0.6 in, bottom 0.7 in. | 6.1 |
| 6.5 | Page estimate | **About 176 pages** (range 160-200). Basis: chapters 1-3 by script at about 62 characters a line and 32 lines a page fill 47 pages for 7,953 words (169 words a page) because of the one-line paragraphs. If Task 0 lengthens paragraphs, about 210 words a page. Text 143-178 pages + front matter 6 + 13 chapter openers (about 8) + clue page 2 + back matter 4. | script in this session; `reviews/ch1-3-check-2026-12-16.md` |
| 6.6 | Spine | cream: pages x 0.0025 in. At 176 pp: **0.44 in**. Spine text allowed from 79 pages. Spine text 0.0625 in clear each side. | Create a Paperback Cover https://kdp.amazon.com/en_US/help/topic/G201953020 (stored copy) |
| 6.7 | Cover | Width = 0.125 + 5.5 + spine + 5.5 + 0.125; height = 0.125 + 8.5 + 0.125. At 176 pp: **11.69 x 8.75 in**. Front panel with bleed 5.625 x 8.75 in. Text at least 0.125 in inside trim (house: 0.375 in). 300 ppi. | 6.6 |
| 6.8 | Kindle | **Reflowable** (text-led book). Upload EPUB, KPF (Kindle Create) or DOCX; MOBI not accepted since 1 Aug 2021. | MOBI FAQ https://kdp.amazon.com/en_US/help/topic/GULSQMHU5MNH4EZM ; Kindle Create https://kdp.amazon.com/en_US/help/topic/G7R2L7V5X6SJH948 (stored copies) |
| 6.9 | Kindle cover | JPEG or TIFF, RGB, ideal 2,560 x 1,600 px (height:width at least 1.6:1), minimum 1,000 x 625, under 50 MB | Cover Image Guidelines https://kdp.amazon.com/en_US/help/topic/G200645690 (stored copy) |
| 6.10 | Images | Print: at least 300 DPI, inserted at 100%. Reflowable image pixel guidance [TO VERIFY on KDP "Image Guidelines - Reflowable"]; house plan: 13 chapter heads as 1,200 x 1,200 px greyscale JPEG in the EPUB, with alt text. | Format Images https://kdp.amazon.com/en_US/help/topic/G202169030 |
| 6.11 | Chapter-head art canvas | Square, printed 2.0 x 2.0 in centred above the chapter title (600 x 600 px at 300 ppi minimum; generate at 2,048 px and scale). Pure black on white, to print on cream. | house; visual lane 8 |

## 7. Open items
1. [TO VERIFY] 4.6 one Kenyan food source; 6.2 the 5.5 x 8.5 page-range row; 6.10 reflowable image guidance; "sasa" greeting; Odhiambo meaning (not needed in text).
2. KR items (5.4): need a Nairobi-based Kenyan reader. Outside the group, so Mr P decides (budget-v1 item 1).
3. The title check is provisional: Google Books API (quota) and Amazon (blocked) not searched (`research/title-check-2026-12-16.md`).
4. Load-bearing facts for the plot (light and time, monkeys, mango season, jacaranda in leaf) are all VERIFIED.
