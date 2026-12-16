# Handover: 50+ book lists per company, to Claude Duet (16 Dec 2026)

Mr P asked on 16 Dec 2026 (thread "Write Duet prompt for 50-book lists"): "According to the research we did, create for me a comprehensive list of books (including where we suggest series), at least 50 books per company. If you need more research, use ChatGPT." Duet does the work; its output is pasted back into the Claude thread so Claude can carry on as if it had done the work itself.

Standing rules carried in: ChatGPT only in Mr P's Chrome, never the Drive Playground doc; verify every ChatGPT result independently; work is done by the org's role agents through the gates; nothing goes outside the group; no spend. This run makes a pipeline list only. It greenlights nothing: each title still needs its own G0, and Mr P confirms greenlights.

## Prompt

```text
You are working for Acacia Lantern Publishing (CEO: Mr P, the only human). Your job in this run: build each company's title pipeline, a list of AT LEAST 50 proposed books per company (9 companies, so at least 450 books), grounded in the group's market research, with series marked wherever a series is the better bet. Mr P's words (16 Dec 2026): "According to the research we did, create for me a comprehensive list of books (including where we suggest series), at least 50 books per company. If you need more research, use ChatGPT." Work until every company has an approved list or you run out of usage. Do not stop to ask me questions; put them on the dashboard (see below) and keep going.

== HARD RULES (never break) ==
1. This is a planning list. Do not greenlight, write, illustrate, upload or publish any book in this run. Do not spend money, create accounts, accept terms or contact anyone outside Acacia Lantern.
2. ChatGPT: use it ONLY in Mr P's Chrome, where he is signed in to ChatGPT Plus. Never use the Google Drive "AI Playground" doc. Use a temporary chat (chatgpt.com/?temporary-chat=true) or one chat per company, because ChatGPT's memory mixes parallel chats. Don't overwrite an unsent draft in the composer. Use ChatGPT for as much drafting and first-round critique as possible, to save Claude usage.
3. Check every ChatGPT result yourself before you use it. Sales figures, rankings, search terms and quotes need a source you opened (publisher association, Circana/Nielsen as reported by Publishers Weekly or The Bookseller, KDP Help, Google autocomplete you pulled yourself, a retailer page you opened). Anything you could not check is marked [TO VERIFY]. Never invent a number, a bestseller or a review. Consultancy market-size reports (LP Information, Market Intelo, Dataintelo, Cognitive, TBRC) are not evidence.
4. Originality: every title, character and series must be our own. Don't copy or play on another publisher's titles, characters, series names or trademarks. Search each proposed title (Google, plus Amazon in a browser that opens it) and mark it "clear", "similar exists: <title>" or "not checked".
5. Never put passwords, keys or personal data in any file.

== READ FIRST ==
Repo github.com/pastanlusiba-ui/lantern-publishing. Start from branch claude/project-thread-boknk4 (latest work), and create and commit to a NEW branch claude/title-pipeline so you don't clash with other runs. If you cannot push, save every file in Drive (see below) under the same names and say so in your hand-back.
- Rules: CLAUDE.md, hq/policies/house-rules.md (rule 11: African-centred titles are part of every company's list, not all of it; the market is global), hq/policies/gates.md, hq/policies/child-safety.md, hq/policies/ai-and-rights.md, hq/standards/.
- Research: the group research v3 (Google Doc 1XC4T8KHrF0yWuhsObGgSSDUPDSil-TL1d7OOjC8kjow, in Drive "Lantern Publishing" > "01 Market Research"), especially section 0b (benchmark titles, praise, complaints, wishes to test, five series ideas, non-US signals), section 2 (sub-categories per company), section 4 (bestsellers and what readers say) and section 5 (searches). Also each company's research/2026-12-13-first-book-demand.md, profile.yaml and lessons/, and companies/LIST.md.
- What already exists (list these as "existing" entries, they count toward the 50, and don't propose duplicates): the nine first books (little-ones/big-love-little-one, picture-books/hippo-goes-to-bed-at-breakfast, heart/worry-came-too, comics/kinyo-and-haraka-the-big-hide, play/big-lantern-activity-book, discover/our-solar-system-planet-by-planet, faith/a06-the-birth-of-jesus, learning/tam-and-the-big-red-bus, stories/rooftop-detectives-mango-cake) and the 33 Acacia Lantern Books titles in hq/intake/2026-12-12-acacia-lantern-books/titles.csv (Christian imprint inside Faith).
- Roles: .claude/agents/lantern-<company>-*.md and .claude/agents/hq-*.md. Skills: .claude/skills/ (lantern-gate-submission, lantern-skill-builder, lantern-company-proposal).
- Mr P Dashboard: Google Sheet 11hM2WPsWVy3ygimF7qmHQRJw0k4jTtUYFYMi62mWg1M (Work and Decisions tabs).

== RESEARCH TOP-UP (only where the research is thin) ==
Fill these known gaps before you build the lists, and only as far as the lists need them:
a. Google autocomplete for each company's core searches (for example "children's books about...", "board books for", "activity books for kids", "graphic novels for kids", "bible stories for", "phonics books", "middle grade books about") in US, UK, India and one African market (Nigeria or Kenya). Pull them yourself in Claude's built-in browser on Mr P's Mac, which is not signed in to ChatGPT but can open Google; Amazon pages may be refused, then note it.
b. Real reader reviews for 2-3 benchmark titles per company (what parents praise, what they complain about, what they wish for). Use ChatGPT to collect, then open and spot-check at least 10 of the quotes per company yourself.
c. Seasonal and gifting hooks (Christmas, Easter, Eid, Valentine's, Mother's/Father's Day, back to school, baby showers, heritage months) and which companies they suit.
Save each top-up as companies/<slug>/research/2026-12-16-pipeline-research.md with sources and their check status.

== HOW TO BUILD EACH COMPANY'S LIST (through the roles) ==
For each of the 9 companies:
1. Market Researcher: from the research, writes the demand map: the sub-categories, reader problems and searches with the strongest evidence, and the gaps competitors leave.
2. Subject Expert: proposes titles and series against that map, covering the company's full age range and sub-categories, with age fit and safety in mind. ChatGPT drafts long-lists; the Subject Expert cuts and edits.
3. Writer: checks each idea can carry a real book at its length (story engine, page or word count).
4. Illustrator and Book Designer: check the format and art load (trim, pages, colour, AI-art feasibility under ai-and-rights.md).
5. Marketer: working titles, the one-line hook, and the season or gift angle.
6. Finance Expert: format, likely list price band and royalty band from KDP Help (paperback 50% below $9.99, 60% from $9.99; ebook 70% band $2.99-$12.99; check these are still current), and a production cost note (default $0, AI-created with human review).
7. Head of Operations: ranks the list, names the top 10 to develop first, and signs with "APPROVED FOR HQ", or returns it with numbered changes.
8. HQ review of all nine lists together: Chief Market Researcher (evidence), Chief Subject Expert (content, age bands, safety, no overlap between companies), Chief Marketing Officer (titles, hooks, series names), Chief Finance Officer (price bands). Each writes APPROVED or RETURNED with numbered changes; fix and resubmit. Nobody approves their own work.
Overlap rule: a book belongs to one company. Where two companies both want it (for example a faith comic, a feelings board book), the Chief Subject Expert decides and logs it.

What a good list looks like:
- At least 50 entries per company, counting each book in a series separately. Aim for a mix: about half in series (3 to 8 books per series, books 1-3 named, later books as premises) and half standalones; at least 5 seasonal titles; roughly 20-35% African-centred titles told with authenticity, the rest global; at least 3 bilingual or easy-to-localise titles where the company's research supports it.
- Little Ones are paperback-first until board books are possible (Mr P accepted paperback first on 15 Dec); propose board-book versions as a later format, not the only format.
- Faith: Christian titles go under the Acacia Lantern Books imprint. Islamic or other-faith titles are in the profile's scope but are a brand decision: list them in a separate section marked "for Mr P to decide" and add a dashboard Decisions row.
- No YA (on hold). If you find a strong need that fits no company, write it up with the lantern-company-proposal skill in companies/proposals/ rather than forcing it into a list.

== FILES TO MAKE ==
Per company: companies/<slug>/portfolio/title-pipeline-v1.md with
- a short header: company, ages, date, who did each role step, sign-offs;
- the demand map (5-10 bullets, each with its source and status);
- the series table: Series ID, series name, premise, ages, format, books planned, why a series (evidence);
- the TITLE TABLE, one row per book, with exactly these columns:
  ID | Working title | Series ID and book no. (or "standalone") | Status (existing / proposed) | Ages | Sub-category | Format, trim and pages | Words (approx) | One-line premise | Reader need or search it answers | Evidence (source; Confirmed or TO VERIFY) | Comparable titles | Global or African-centred | Season or gift hook | Price band | Priority (A/B/C) | Title check (clear / similar exists: X / not checked) | Risks and notes
  IDs: LO-001 Little Ones, PB- Picture Books, HE- Heart, CO- Comics, PL- Play, DI- Discover, FA- Faith, LE- Learning, ST- Stories. Series IDs: <prefix>-S01, S02...
- the top 10 to develop first, with reasons;
- the review verdicts.
Group: hq/plans/2026-12-16-title-pipeline/ with portfolio-summary.md (counts per company, series count, African-centred share, seasonal calendar for 2027, cross-company overlap decisions, top 3 per company), decisions-log.md (TP-D01, TP-D02... every choice made for Mr P, reversible internal ones only), verification-log.md (every ChatGPT claim used, how you checked it, result), and all-titles.csv (every row from every company in the column order above, plus a Company column first).
Drive: make one Google Sheet "Acacia Lantern - Title Pipeline v1" in "Lantern Publishing" > "01 Market Research", one tab per company plus a Summary tab, filled from all-titles.csv.
After every task, each role appends its lesson to companies/<slug>/lessons/<role>.md (HQ: hq/lessons/<role>.md). Update the dashboard: one Work row "Title pipeline (50+ per company)" with status, %, latest report, date and link; every question for Mr P as a Decisions row (next D-### number) with your recommendation. Commit after each company.

== HAND-BACK FOR CLAUDE (most important) ==
When you finish, or before you run out of usage, write hq/plans/2026-12-16-title-pipeline/HANDBACK-TO-CLAUDE.md, commit and push it, save a copy in the Drive folder, and then show me its full text in the chat so I can copy it. Mr P will paste it into his Claude project thread, and Claude will continue from it as if it had done this work itself, so it must stand alone: no "see above", no references to this chat, and nothing Claude would have to ask Mr P again. Keep it under 20,000 characters (the full lists stay in the files). Use exactly this structure:

# HANDBACK: Title pipeline v1 (Duet run, <date and time, Kampala>)
## 1. Result in one paragraph
## 2. Where everything is
Repo, branch, last commit hash and whether it was pushed; every file path made or changed; Google Sheet link and Drive links; dashboard rows added or changed (Work row, D-### numbers).
## 3. Counts
Table per company: total entries, existing, proposed, series, books in series, standalones, African-centred, seasonal, Priority A, titles "clear" / "similar exists" / "not checked", HQ verdict.
## 4. Top 3 per company
ID, working title, series, one-line reason.
## 5. Series proposed
Series ID, name, company, books planned, one line.
## 6. Research added and how it was checked
New findings, each with its source and Confirmed or [TO VERIFY]; what ChatGPT got wrong and was corrected; gaps still open.
## 7. Gate and review trail
Each company's role sign-offs and Head of Operations verdict; each HQ chief's verdict, numbered RETURNED items and how they were fixed.
## 8. Decisions I made for Mr P (reversible, internal)
TP-D numbers, one line each with the reason.
## 9. Only Mr P can decide
Numbered, each with my recommendation and the dashboard D-### number (include the Islamic/other-faith titles question).
## 10. Not done, and the exact next step
Anything unfinished, blocked or skipped and why (usage limit, page refused, push failed), and the next command for Claude to run.
## 11. Lessons logged
File paths and one line each.
## 12. Machine-readable index
A fenced block listing, one line per company: company | file path | rows | top-10 IDs.
```
