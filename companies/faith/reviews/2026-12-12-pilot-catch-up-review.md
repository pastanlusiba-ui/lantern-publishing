# Pilot catch-up review: A00 and B01 (already live on KDP)

- Date: 2026-12-12. Reviewer of record: lantern-faith-head-of-operations.
- Scope: A00 *Jesus Welcomes the Children*, Ages 2-3 (S1-23) and Ages 4-6 (S1-46); B01 *I Stay Beside You*, Ages 2-3 (S2). Gates covered after the fact: G3/G5 safety and accuracy, G5 technical, G6 metadata, AI disclosure.
- Material: `/mnt/project-files/ebooks/pilot-rebuild-2026-12-12/` (the texts in `books_final_texts.py`, 3 contact sheets, EPUBs unzipped to /tmp, print PDFs checked with pdfinfo/pdfimages/pdffonts). Status files: `companies/faith/titles/a00-jesus-welcomes-the-children/status.md` and `companies/faith/titles/b01-i-stay-beside-you/status.md`.
- No KDP changes were made, and nothing was sent outside Lantern.

## How this review was run (honest note)
- **The role sections were not written by the role agents.** This session had no tool to start sub-agents, so I wrote each section below in the named role, using that role's responsibilities. Each role should re-read its section and confirm it or correct it at the next stand-up.
- These are **rebuilt** files, not the live ones. Every technical finding must be checked against Mr P's live upload files on his Mac. The S1-V02b crop was re-made, so it may differ from the live one.
- I could not see the live KDP listings (description, keywords, categories, AI-disclosure answers, ISBN, price), so the G6 review covers only what is inside the files.
- Web access to ebible.org was blocked, so the WEB wording quoted below is from memory and marked [TO VERIFY].

## Verdicts
| Edition | Verdict | One line |
|---|---|---|
| A00 Ages 2-3 (S1-23) | **Fix in a revision. Stay live.** | Faithful, safe and age-right. Print art is under-resolved, and the records (ai-log, disclosure) are missing. |
| A00 Ages 4-6 (S1-46) | **Fix in a revision. Stay live.** | Faithful. It includes v14b-15 and labels the paraphrase. Same print issue, plus a crop to check (S1-V02b). |
| B01 Ages 2-3 (S2) | **Fix in a revision. Stay live.** | Warm and safe, and the God line meets D-019 N2. Same print issue; one small dedication change. |

Nothing found justifies pulling any edition. No safety, doctrinal or rights problem needs the books taken down.

## Section findings

### Subject Expert (Faith): accuracy against Mark 10:13-16, and age fit
- The story order matches Mark: families come, the disciples rebuke, Jesus sees and is displeased, he speaks, then takes the children in his arms, lays hands on them and blesses them. No added events, and no motives invented. The 4-6 grown-ups note even says the Bible does not tell us why the disciples acted. That is good practice.
- "Not pleased" softens WEB's "moved with indignation" [TO VERIFY wording]. This is acceptable for 2-3; for 4-6 it is a small loss. No change is needed now; consider "Jesus was cross with his disciples" in any future edition.
- **2-3 omits v14b-15** (God's kingdom). That is fine for the age band, but the grown-ups note says "keeping close to what the Bible says" and does not mention the omission. Add a short line pointing parents to the 4-6 edition for those verses.
- "Let the little children come to me" is close to common modern wording, not WEB's "Allow the little children to come to me!" [TO VERIFY]. The 4-6 copyright page says "Jesus' words are closely paraphrased"; **the 2-3 page does not**, yet it also says "checked against the World English Bible". Add the same line to 2-3.
- Grown-ups pages list Matthew 19:13-15, but the source pages list only Luke. Minor; align them.
- Child safety (G3/G5): passes. No fear content, and the conflict is resolved at once. Culture: a Middle Eastern setting, varied brown skin tones, modest dress, and Jesus shown consistently and respectfully.

### Writer: read-aloud craft
- 2-3: short, single-clause lines, with one action per page. The ending echoes the title ("Jesus welcomed the children."), and the wordless final page invites pointing. It reads well aloud. "Blessed" goes unexplained for a 2-year-old; the grown-ups note could add one line on what it means.
- 4-6: good build to Jesus' words. "Then Jesus said something important:" works as a page-turn hook.
- B01: strong rhythm and sound play ("Wobble... wobble... Crash!"). The repeated "I stay beside you" carries the title. The **quotation is split across pages 17-18** (no closing quote on p17, no opening quote on p18). Read alone, each page looks like a typo, and the p17 alt text inherits the unmatched quote. Close the quote on p17 and reopen it on p18.

### Book Designer: layout, EPUB and KDP technical
- **Print art is about 143-145 ppi at trim** in all three paperback interiors and on the covers (source art is 1254 px for an 8.5 in page). KDP recommends 300 ppi. Expect soft pictures in print. Ebooks (1600 px pages) are fine. **This is the top technical fix, if the live files match the rebuild.**
- Trim and bleed are correct: 8.625 x 8.75 in pages, and a 24-page cover with a 0.056 in spine, which matches premium colour. Fonts (Alegreya) are embedded and subset. There is no spine text, which is right below 79 pages.
- EPUB: fixed-layout EPUB 3 with accessibility metadata, full-text alt on every page, a page-list and landmarks. This is good. Optional: add series metadata (`belongs-to-collection`) and per-edition subtitles in the OPF.
- S1-V02b (4-6, p15) is an enlarged crop. It cuts off adults' heads and leaves **a disembodied hand at the left edge**, and the enlargement lowers effective resolution further. Check it against the live file.

### Illustrator: art consistency and AI imagery
- Character consistency is strong in both books: Jesus' teal mantle, the mother in green headscarf, and B01's child (yellow top, teal trousers) and grown-up. The block count is consistent (3, then 4, then rebuilt).
- **S1-M03 continuity**: on "They wanted Jesus to touch them", the art already shows Jesus among the children, before the disciples block them. This is a minor sequence contradiction. Do not redraw; note it for any future edition.
- B01 S2-05: the oval crop clips the child at the edge. Minor.
- AI rules: no living artist's style is evident, and no other publisher's characters. **There is no `ai-log.md` for either title**, which policy requires.

### Marketer: title, subtitle, series, blurb, metadata
- The OPF descriptions are good: a hook question, the age stated, the scripture reference and the grown-up value. B01's openly mentions the God line, which is honest for non-faith buyers.
- **Two products share one title.** The subtitles ("A Bible Story for Little Ones" and "A Bible Story from Mark 10") do not say the age, so buyers may pick the wrong edition. The age is only on the cover badge. On KDP, paperback titles and subtitles are locked after publication [TO VERIFY for ebooks], so fix this through the description's first line, keywords and A+ content rather than by retitling.
- B01 has no subtitle, which is weak for search. Same constraint; use keywords and the description.
- I cannot review the live keywords, categories, age range, price, series linking or ISBN/imprint without an export of the listings.
- The "Also from" page carries no links or QR codes, which passes child safety. The review request is unincentivised, so it is fine.

### Heart Subject Expert: B01 social-emotional angle
- The promise is **situated, not absolute**: "I stay beside you" appears at a moment of upset (the tower falls), not as "I will never leave". That is the safer framing for children facing divorce, bereavement or foster care. The book passes.
- The **dedication** ("For every child who is waiting for someone to stay beside them") points at absence. Read aloud to a child in care or a bereaved child, it can land as sad. Suggested: "For every child, and for every grown-up who stays beside them."
- Optional: one grown-ups line for carers in hard seasons (separation, loss, new placement), with no promise the adult can't keep.
- God line: "And God loves you too." is one short, unconditional line (D-019 N2). It passes.

### Head of Operations: records and compliance
- Every page carries the in-book AI line. **The KDP dashboard AI disclosure (text and images, for every format) is unconfirmed.** This is a compliance risk; see `hq/policies/ai-and-rights.md`.
- The copyright page claims copyright in images and text that are wholly AI-generated. That may overstate protection in the US [TO VERIFY]. The ownership policy is still Mr P's open decision.
- There is no G0 demand case or G2 cost record in Lantern. File them late; low priority.

## Prioritised fix list
| # | What | Why | Who | Effort |
|---|---|---|---|---|
| 1 | Confirm that the KDP AI-content disclosure was answered (text and images) on all 6 listings (3 ebook, 3 paperback); save screenshots in each title folder | Store compliance; a missing disclosure risks takedown | Mr P (dashboard access); HoO files the record | 15 min |
| 2 | Write `ai-log.md` for A00 and B01 from the Playground history | Required by policy; supports item 1 | Writer (text) + Illustrator (art) | 1-2 h |
| 3 | Check the live print files' resolution; if it is about 144 ppi, upscale the art to 300 ppi or more (log the upscaler in ai-log), rebuild the paperback interiors and covers, and prepare a KDP update | Soft print images; KDP recommends 300 ppi | Book Designer + Illustrator; Mr P uploads | 0.5-1 day |
| 4 | Export the live listings (description, keywords, categories, age range, price, ISBN/imprint, series) into the repo; Marketer then puts the age at the start of descriptions and fixes keywords | Same-title confusion between editions; G6 was never reviewed | Mr P exports; Marketer drafts | 1 h + 2 h |
| 5 | Check the live S1-V02b crop; re-crop so there is no severed hand or heads, at full resolution | Visible art flaw on a key Jesus-words page | Illustrator + Book Designer | 1 h |
| 6 | B01 dedication change (Heart wording above) | Kinder to children living with absence | Writer, checked by the Heart Subject Expert | 15 min |
| 7 | Text and back-matter fixes, bundled: "closely paraphrased" line on the 2-3 copyright page; 2-3 grown-ups line on omitted v14b-15 and on "blessed"; align the Matthew references; close and reopen the split quote in B01 (text and alt) | Accuracy labelling; polish | Writer + Subject Expert; Designer rebuilds | 1 h |
| 8 | Optional EPUB polish: series metadata, edition subtitle in the OPF | Discoverability | Book Designer | 30 min |
| 9 | File the late G0 demand case and G2 cost record | Complete the gate record | Market Researcher + Finance Expert | 2 h |

Bundle items 3, 5, 6 and 7 into **one KDP update per edition**, so each book is re-uploaded once. Return to the HoO for review before anything goes to Mr P.

## For Mr P to decide
1. Confirm the KDP AI-disclosure answers, and export or screenshot the 6 live listings (fixes 1 and 4). Also say whether the paperbacks use KDP's free ISBN ("Independently published") or Acacia's own.
2. Approve one bundled KDP update per edition (print-art upscale plus small text fixes) once the files are ready. Only Mr P uploads.
3. Decide the copyright-page wording for wholly AI-generated books (part of the open ownership decision in `ai-and-rights.md`).
4. Optional: name one or two outside human readers (a children's-ministry leader; a foster or bereaved parent for B01). Only Mr P can contact people outside Lantern.

## Group standards suggested to HQ chiefs
- **Chief Book Designer:** a G5 preflight that shows effective image ppi at trim (300 or more for print) and attaches the report.
- **Chief Illustrator:** generate or upscale art at print resolution from the start; crops must not sever figures or hands; check the art against story order at G4.
- **Chief Subject Expert:** for Bible retellings, a verse-coverage table per age edition (included, omitted, paraphrased) at G3, and copyright-page wording that matches it. With the Heart chief: a "promise check" for comfort and belonging books.
- **Chief Marketing Officer:** decide how age editions are named (age in the subtitle) before the first upload, because paperback titles lock; keep a listing export in the title folder at G6/G7.
- **Group Head of Operations:** at G7, keep evidence of the store AI-disclosure answers plus `ai-log.md`. With the People & Skills Lead: adopt this catch-up review as the procedure for any work that predates Lantern.

## HoO company decision
Company review complete. All three editions **stay live; fix in one bundled revision**. Items 1 and 4 go to Mr P through the Group Head of Operations. Item 3 waits on checking the live files. No submission goes to HQ until the revision files are built and pass company review.
