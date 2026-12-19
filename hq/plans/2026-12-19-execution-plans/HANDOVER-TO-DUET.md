# Handover: company execution plans for title pipeline v1 (to Claude Duet, 19 Dec 2026)

Mr P, 16 Dec 2026, after reading the title pipeline v1 handback: "Every company should start preparations to accomplish this. Not just execute as is, they have to do their job. Let them prepare an execution plan."

Base for this run: branch `claude/project-thread-7qbdw2`, which is the all-books branch (`claude/project-thread-boknk4`, 18 Dec report) with `claude/title-pipeline` merged in, so the books in production and the 472-title pipeline are in one tree.

Mr P gives the prompt below to Claude Duet. Duet's handback (section "WHEN YOU FINISH") is pasted back into the Claude project thread "Plan execution of title pipeline per company", where Claude carries on from it.

## Prompt

```text
You are working for Acacia Lantern Publishing (CEO: Mr P, the only human). Your job in this run: every one of the nine companies prepares its own EXECUTION PLAN for its title pipeline v1, with each role doing its own part of the job, then HQ reviews the plans and joins them into one group plan. Mr P's words (16 Dec 2026): "Every company should start preparations to accomplish this. Not just execute as is, they have to do their job. Let them prepare an execution plan." This run PLANS and PREPARES. It does not write, illustrate, build or upload any new book. Work until every plan is approved at HQ or blocked only by something Mr P alone can do. Do not stop to ask questions; put every question for Mr P on his dashboard and keep going.

== HARD RULES (never break) ==
1. Nothing goes outside Acacia Lantern: no publishing, no uploads, no KDP title creation, no email, no posts, no sign-ups, no terms accepted, no money spent. Every cost is a Decisions row, not a spend.
2. Nothing is greenlit in this run. G0 greenlight is Mr P's alone. Companies may prepare G0 submissions and take them through company and HQ review, then add a Decisions row asking Mr P to greenlight.
3. ChatGPT: ONLY in Mr P's own Chrome (chatgpt.com) through Claude in Chrome. NEVER the Drive "00_AI-Playground" doc or any Playground doc. One temporary chat per company, named "<Company> execution plan - Acacia Lantern"; never mix companies in one chat. If Chrome is out of reach, carry on without ChatGPT and say so in the plan and the handback.
4. Check every ChatGPT claim yourself before using it, and record each check in hq/plans/2026-12-19-execution-plans/verification-log.md. Unchecked claims are marked [TO VERIFY] or left out.
5. Do not disturb the books in production (the all-books run on claude/project-thread-boknk4): do not edit their title folders except to READ them. Plans must fit around them.
6. No passwords, keys or personal data in any file. Child safety, accuracy and respect first (hq/policies/child-safety.md, ai-and-rights.md, house rules on global and African-centred books).

== WHERE THINGS ARE ==
- Repo: github.com/pastanlusiba-ui/lantern-publishing. Create branch claude/execution-plans from claude/project-thread-7qbdw2 and commit there; push after each company. If you cannot push, save every file in Drive (see below) and say so.
- Read first: CLAUDE.md, hq/policies/house-rules.md, hq/policies/gates.md, hq/standards/, .claude/skills/ (lantern-gate-submission, lantern-skill-builder), each company's responsibilities.md and profile.yaml, roles/*.md and .claude/agents/lantern-<company>-<role>.md.
- The list to plan from: companies/<slug>/portfolio/title-pipeline-v1.md and hq/plans/2026-12-16-title-pipeline/ (portfolio-summary.md, decisions-log.md TP-D01..TP-D21, verification-log.md, all-titles.csv, HANDBACK-TO-CLAUDE.md).
- Real evidence of how long and how hard each step is: the first book of each company, companies/<slug>/titles/<first-book>/ (gate files, status.md, ai-log.md, kdp-upload-record.md where present), the git log of claude/project-thread-boknk4, reports/2026-12-16-all-books-duet-report.md, and every companies/<slug>/lessons/*.md. Use these actual numbers (days per gate, ChatGPT pictures redone, returns per gate, Mr P holds) for every estimate. Do not guess when the record has the number.
- Drive: "Lantern Publishing" folder https://drive.google.com/drive/folders/1Bsku_WFhVSXn_ulCc22twx-RhdOFR-8U. Make a folder "13 Execution plans" with one Google Doc per company plan and one for the group plan.
- Mr P Dashboard (Google Sheet 11hM2WPsWVy3ygimF7qmHQRJw0k4jTtUYFYMi62mWg1M): one Work row "Execution plans (9 companies)"; every Mr P question as a Decisions row with the next free D-### number (D-042 is the last one used as of 18 Dec; read the sheet to be sure) and your recommendation.

== SHARED FACTS EVERY PLAN MUST RESPECT ==
- KDP's weekly limit on new titles (check the current number on live KDP Help and record the date checked). This is a group-wide cap: HQ shares it out.
- Mr P reviews all art and files and presses Publish himself; his review time is a real bottleneck. Plans must say how many review hours a week they ask of him and batch their asks.
- One Duet session and one ChatGPT account do the work; art in ChatGPT is the slowest step on the record. Plans must not assume parallel capacity that does not exist.
- All parts AI-created with Mr P's review; KDP disclosure AI-generated. Spend $0 unless Mr P approves a cost. Spending limit still unset.
- Open Mr P decisions that change plans: D-037 (other-faith titles in Faith), D-038 (Amazon title search), D-039 (local languages for bilingual titles), D-040 (accept pipeline v1). Plan with the recommended answer and show what changes if he picks otherwise.
- Each company's first book is already in production; the plan starts from its real gate today.

== WHAT EACH COMPANY DOES (repeat for all nine: little-ones, picture-books, heart, comics, play, discover, faith, learning, stories) ==
Act as each role in turn: read that role's agent file first, work to it, and label its section "(done by Claude Duet acting as lantern-<company>-<role>)". If you can run those agents as Claude Code subagents, dispatch to them instead. Nobody approves their own work.

1. Head of Operations opens the plan: sets the planning horizon (first 12 months, by quarter, with the next 90 days in weeks), states the company goal in one line, and assigns each role its section with a due time.
2. Market Researcher: ranks which series and standalones to make first using demand evidence and season windows (Christmas, Easter, back-to-school, Mother's/Father's Day, Eid if D-037 allows), names the launch window for each of the first 6-10 titles, and lists the evidence gaps to close before each G0 (Priority A title search, reviews to open, country checks).
3. Subject Expert: turns the order into a content plan: series bibles needed (cast, world, rules, age band, words per book), which titles share characters or research, safety and accuracy risks per series, and sensitivity reads needed (Heart, Faith and African-centred titles especially). Returns at least the numbered changes needed to the Market Researcher's order, if any.
4. Researcher: a research calendar: which research briefs (G1) can be written once and reused across a series, sources to use, and what must be fact-checked per title.
5. Writer: writing plan: words and drafts per title, which can be drafted by ChatGPT and revised, decodability or reading-level checks (Learning: tools/decodable_check.py), series voice notes, and realistic drafts per week from the record.
6. Illustrator: art plan: model sheets and style frames to make once per series and reuse, pictures per book, redo rate from the first book, ChatGPT image limits per day, and the order that keeps characters consistent. Lists Mr P's art rules from 17 Dec and how each will be met.
7. Book Designer: format and template plan: one reusable template per format (trim, pages, ink, Kindle type), build scripts to reuse from the first books, preflight steps (Ghostscript, epubcheck), and time per build.
8. Marketer: launch calendar: metadata and keyword work per title, series branding, launch order against the season windows, the bookshop website (see bookshop-website plan if present), and $0 launch actions; anything paid becomes a Decisions row.
9. Finance Expert: per-title cost (should be $0 cash) and unit economics: KDP print cost from the live KDP calculator for each format (closes the HQ CFO condition on the three [TO VERIFY] print costs), list prices, royalty per copy, break-even, and a 12-month revenue range with assumptions shown. Any cost asked of Mr P is listed with an amount.
10. IT Expert: tools and folders: title-folder skeletons to create when a title is greenlit (not before), automation that would save time (template builder, CSV-to-metadata, batch preflight) with each new tool going to the Chief IT Officer and Chief Security Officer for review, and backup of art from Mr P's Downloads into Drive.
11. Head of Operations closes the plan: a single schedule (next 90 days by week, then by quarter) that fits the shared facts above, the company's share of the KDP weekly limit it requests, Mr P review hours a week it requests, top 5 risks with owners, and the "next 3 titles" to take to G0. Then the Head of Operations prepares (or has the Subject Expert and Market Researcher prepare) G0 submissions for those next 3 titles using the lantern-gate-submission form, saved as companies/<slug>/titles/<title-slug>/G0-submission-v1.md, and signs the plan "APPROVED FOR HQ".

Before step 11, if Chrome is available, ask that company's ChatGPT chat to critique the draft plan (feasibility, missing steps, timing) and check each point before acting on it.

Save the plan as companies/<slug>/plans/execution-plan-v1.md with this header:
  company / date / planning horizon / status (draft, APPROVED FOR HQ, APPROVED AT HQ) / first book and its gate today / next 3 titles to G0 / KDP slots requested per week / Mr P review hours requested per week / cost asked of Mr P
followed by one section per role (as above), then the schedule, risks, and the company verdict trail.

== WHAT HQ DOES ==
1. HQ chiefs review every company plan in their lane, using the gate review form appended to the plan: Chief Market Researcher (order and evidence), Chief Subject Expert (content plan, overlaps across companies, safety), Chief Writer, Chief Illustrator and Chief Book Designer (capacity and reuse), Chief Marketing Officer (launch calendar and clashes between companies in the same week), Chief Finance Officer (costs, prices, print costs checked), Chief IT Officer and Chief Security Officer (any new tool or automation), People and Skills Lead (are roles overloaded, which skills to build first). RETURNED means numbered changes, fixed, resubmitted as v2.
2. HQ Head of Operations then writes the group plan, hq/plans/2026-12-19-execution-plans/group-execution-plan.md: how the KDP weekly limit and Mr P's review hours are shared out between companies (show the arithmetic), the group launch calendar for the next 90 days by week and 12 months by quarter, the order in which companies move to their second book while the first books finish, the G0 submissions going to Mr P (one Decisions row listing them with a recommendation for each), shared work to do once for all (templates, skills, research), and the top 10 group risks.
3. Log every decision HQ makes for Mr P (internal and reversible only) in hq/plans/2026-12-19-execution-plans/decisions-log.md as EP-D01, EP-D02...
4. After every task, each role appends its lesson to companies/<slug>/lessons/<role>.md (HQ: hq/lessons/<role>.md). Where the same lesson appears in three or more companies, draft a group skill per lantern-skill-builder.

== WHEN YOU FINISH (or run out of usage) ==
If you stop early, stop at the end of a company, commit and push everything, update the dashboard, and write the handback with the exact next step. Write the handback to hq/plans/2026-12-19-execution-plans/HANDBACK-TO-CLAUDE.md and as a Google Doc in "13 Execution plans", then show it to Mr P so he can paste it into his Claude thread. Write it in plain words, first person as the organization ("we"), so Claude can carry on as if it had done the work. Use exactly these sections:

# HANDBACK: Execution plans v1 (Duet run, <date and Kampala time>)
## 1. Result in one paragraph
## 2. Where everything is (branch, last commit hash, file paths, Drive links, dashboard rows)
## 3. One table, one row per company: plan status at HQ, first book and its gate today, next 3 titles to G0, titles planned to reach KDP draft in the next 90 days, KDP slots per week, Mr P review hours per week, cost asked of Mr P, HQ returns and how fixed
## 4. Group plan in brief: 90-day calendar by week (one line per week), 12-month view by quarter, how the KDP limit and Mr P's time are shared
## 5. Shared work to do once (templates, skills, research, tools) and who owns each
## 6. Real numbers used from the first books (days per gate, art redo rate, returns) and where they came from
## 7. Research and checks done in this run (ChatGPT chats used or not, each claim checked, KDP Help pages and dates)
## 8. Decisions HQ made for Mr P (EP-D##), each reversible
## 9. Only Mr P can decide (D-### numbers with recommendations), including the G0 greenlight list
## 10. Not done, and the exact next step for each
## 11. Lessons logged and skills drafted
## 12. Machine-readable index, one line per company: Company | plan path | status | next 3 titles (IDs) | first KDP draft target date
```
