# HQ triage: Acacia Lantern Books (children's e-books project)

Date: 2026-12-12. By: Group Head of Operations.
Status: recommendation to Mr P. Nothing here is approved on Mr P's behalf.

Honesty note: chiefs' views below are my write-up of each chief's standard. The chiefs did not run separate reviews and should confirm them later.

## 1. Which company owns each series

**Recommendation: keep Acacia Lantern Books whole, as a Christian imprint inside Lantern Faith.** Category companies give specialist reviews; Faith owns every title.

| Series | Owner | Reason | Specialist review |
|---|---|---|---|
| A Lantern Bible Stories (A00-A06) | Faith | Bible retellings: Faith's core. | none |
| B Loved Just Right (B01-B05) | Faith | Christian love books, same buyer as A. | Heart (belonging, new baby, adoption) |
| C Acacia Quiet Evenings (C01-C05) | Faith | Christian bedtime books, same buyer. | Picture Books (bedtime craft) |
| D Gentle Heart Stories (D01-D05) | Faith | Feelings books under the faith rule. | Heart (emotions) |
| E Acacia Little Milestones (E01-E05) | Faith | Life-event books under the faith rule. | Heart; Discover checks clinic facts in E03 |
| F Acacia Creation Walks (F01-F05) | Faith | Nature told as creation. | Discover (nature facts, F01-F03); Little Ones (first words and counting, F04-F05) |

**Exceptions.** No title moves out of Faith. B05 (adoption) stays on hold until a reviewer with lived experience is found. A04 waits for A06.

**Why not split by category.** Every book carries the faith rule (D-002), so all six series serve one reader need: parents who want gentle Christian books. A split scatters one imprint, one KDP series family and one faith rule across five companies, each running a faith exception to its profile. Fallback if Mr P drops the imprint: the draft mapping in titles.csv.

**How the faith rule fits house rule 10 (global market).**
- The faith rule is an imprint rule, not a group rule. It applies only to Acacia titles inside Lantern Faith. Other companies stay faith-neutral.
- Christian picture books sell worldwide (Faith profile: The Action Bible, top US juvenile non-fiction title of 2025). Texts already use global English (D-019 N5).
- D-019 N2 (one short God line, no preaching) matches what buyers ask for: story first, never preachy.
- Settings and characters must still travel. Non-Bible titles should show varied families and places, with some African-centred titles (house rule 11).

**Chief Subject Expert:** Faith ownership avoids overlap with Heart and Picture Books. The faith rule fits child-safety policy (respect the tradition, disparage none). Check the rule-11 mix at G0.
**Chief Market Researcher:** one buyer segment; one imprint sells better as a series.
**Communications & Brand Lead:** keeping the imprint is Mr P's brand call. If kept: "Acacia Lantern Books, a Lantern Faith imprint".

## 2. Should e-books be its own company?

**Recommendation: no new company.** Make digital publishing a group capability run by existing roles.

**Chief Market Researcher:** Lantern companies are built around reader needs. "E-book" is a format, not a need. Parents shop for a bedtime book or a Bible story, then pick a format. An e-book company would overlap all ten companies and fails the proposal test (a reader need no company serves). This project itself ships PDF, Kindle, EPUB and paperback from one art set. Digital share of picture-book sales: [TO VERIFY].
**Chief IT Officer:** digital is a production step, not a business. All formats come from the same source files. Build the pipeline once for the group. A separate company would duplicate tools and split the standard.

**Who owns the group digital capability (all existing):**
- **Group Chief Book Designer:** owns the ebook and print specs per format (already in the role). Writes `hq/policies/formats-and-files.md` (trims, fixed-layout EPUB 3, Kindle, PDF, EPUBCheck 0 errors).
- **Company Book Designers:** produce the files for their titles (already in the role).
- **Group Chief IT Officer:** owns the build and check tools in `tools/` and approves the skill, since it runs code.
- **Company IT Experts:** run the tools; prepare (never create) account requests for Mr P.
- **Group Chief Marketing Officer:** retailer channels and metadata (KDP and others) at G6.
- **Chief Illustrator with Chief IT Officer:** the per-title `ai-log.md` that drives AI disclosure.
- **Skill:** Lantern Faith's Book Designer drafts a build-ebook-files skill from the Acacia pipeline in `companies/faith/skill-drafts/`. Chief IT Officer and People & Skills Lead review it before it goes group-wide.
- **Profile fix:** Faith's profile lists no ebook format. I will add it and rerun `tools/make_company.py` once Mr P confirms.

## 3. Where each title stands in the Lantern gates

Mr P's past approvals count as his decisions. No Lantern gate review has been done for any title. No title has an `ai-log.md`, demand case or G2 budget in Lantern.

| Titles | Work done (old project) | Lantern gate now |
|---|---|---|
| Pilots A00 (two editions), B01 | Texts and art approved, files built, KDP upload started 2026-11-08 | **G0 passed** (Mr P started them). G1-G6 work exists but is **unreviewed**. If live, they were published outside the gates: run a catch-up review (G3/G5 safety, G6 metadata, AI disclosure) and fix by update. If not, they hold before G7. |
| A06 The Birth of Jesus | Commissioned (D-020); texts drafted; 8/9 model sheets; 6 page drafts | **G0 passed** (Mr P, D-020); demand case to file late. **At G3**, not yet submitted. G4 and G5 partly done. |
| 29 proposals (A01-A05, B02-B05, C, D, E, F) | Series plans, two age drafts, 24-page plans | **Before G0.** Not greenlit (D-018 never decided). Drafts are inputs only. B05 on hold. |

**A06 and Christmas.** 13 days remain. Still needed: text OK, G3, last model sheet, page art, G4, G5, files, G6, G7, then retailer review time [TO VERIFY]. No gate can be skipped (house rule 5). My view: an e-book-only release before Christmas is possible only if Mr P OKs the texts by 15 Dec and the art is done by 18 Dec. Otherwise move it to Advent 2027.

**Process note.** For the proposals, HQ accepts one demand case per series at G0, listing each title.

**Next steps after Mr P answers.** Faith's Head of Operations opens title folders under `companies/faith/titles/`, adds `ai-log.md` to each, and runs the company reviews. Specialist companies send notes to Faith's Head of Operations.

## 4. Decisions only Mr P can make (priority order)

1. Are A00 and B01 live on KDP now, and under which account and imprint name?
2. Do you keep the before-Christmas 2026 target for A06 (and OK its texts by 15 Dec), or move it to Advent 2027?
3. Does Acacia Lantern Books stay as an imprint inside Lantern Faith?
4. Where on your Mac are the final interior PDF, EPUB and Kindle files, and may we copy them into Lantern?
5. Which parts of each book must a person create or finish, given all pilot text and art is AI-generated?
6. Do you agree there will be no e-book company, and digital becomes a group capability run by existing roles?
7. Which series or titles go to G0 first (old plan: C01, A02, B02)?
8. What HQ spending limit do you set, and does the $0 production policy (D-016) continue?

## 5. Mr P's answers (2026-12-12, project thread)

1. **Pilots live on KDP: yes.** A00 (both editions) and B01 were published outside the Lantern gates. Faith's Head of Operations runs a catch-up review (G3/G5 safety, G6 metadata, AI disclosure) and fixes anything found by a KDP update.
2. **A06 before Christmas 2026: yes.** E-book-only path. Mr P OKs the two age texts by 15 Dec; then the schedule in Faith's review applies, with its stop rule (any slip moves A06 to Advent 2027).
3. **Acacia Lantern Books stays as an imprint inside Lantern Faith: yes.** Faith owns all six series; Heart, Picture Books, Discover and Little Ones give specialist reviews.
4. Location of the final files on Mr P's Mac: still open.

Mr P also asked to rename the group "Acacia Lantern" and keep the Acacia Lantern logo and name font. That is handled in the org-design work, not in this intake.
