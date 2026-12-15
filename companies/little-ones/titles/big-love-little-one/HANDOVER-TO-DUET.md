# Handover: "Big Love, Little One" (Acacia Lantern Little Ones)

Prepared 15 Dec 2026 for Claude Duet. The prompt Mr P pastes into Duet is at the end of this file.

## Why this book is next
All nine first books were planned on 13 Dec. Four reached the same stage (text approved as a draft by the company and HQ, G4 written plan approved): Little Ones, Picture Books, Heart and Learning. Big Love, Little One is the nearest to a finished package:
- Shortest text: 250 words, 24 pages, one edition (Learning has six stories, Heart is sensitive content).
- G3 v2 text: APPROVED by the Subject Expert; APPROVED FOR HQ by the Head of Operations; APPROVED as a draft by the Chief Subject Expert and Chief Writer. The open conditions are small notes, not rewrites.
- The facts are already checked (research/fact-check-v1.md).
- Design spec v2 (design/design-spec.md) and the G4 written plan (art/) are approved as drafts by the Chief Illustrator.
- The format (8.5 x 8.5 in paperback + Kindle fixed-layout) matches the A06 build kit, so the same pipeline can make every file.
- Global book with a strong gift angle (baby showers, Valentine's 14 Feb 2027).

## Where everything is
- Repo: github.com/pastanlusiba-ui/lantern-publishing, branch `claude/project-thread-boknk4` (has every file below plus the A06 files). Title folder: `companies/little-ones/titles/big-love-little-one/`.
- Key files: plan.md, concept.md, manuscript/manuscript-v2.md, G0/G3/G4 submission files, research/fact-check-v1.md, art/ (storyboard, character sheets, briefs, references), design/design-spec.md, budget-draft.md, marketing-outline.md, ai-log.md.
- Role definitions: `.claude/agents/lantern-little-ones-*.md` (10 roles) and `.claude/agents/hq-*.md` (HQ chiefs). Rules: `hq/policies/house-rules.md`, `hq/policies/gates.md`, `hq/policies/child-safety.md`, `hq/policies/ai-and-rights.md`, `hq/standards/`. Skills: `.claude/skills/`.
- Build kit (makes all file versions): `companies/faith/titles/a06-the-birth-of-jesus/build-kit/`.
- Drive folder for this book: "04 Little Ones - Big Love, Little One" https://drive.google.com/drive/folders/15OoBa51fVTbpAs8QiT029Wc5bmazUeHL
- Dashboard: Google Sheet "Mr P Dashboard" 11hM2WPsWVy3ygimF7qmHQRJw0k4jTtUYFYMi62mWg1M (Work and Decisions tabs).
- A06 close-out list: `companies/faith/titles/a06-the-birth-of-jesus/records-check-2026-12-15.md`.

## Open conditions carried in
- G1: Little Ones has not accepted the fact check as its G1 brief; species range map (page 2) and title-uniqueness search still open.
- G3: add the 22-23 reading note ("Say these softly; don't do them."); record 20-21 (18 words) as an accepted exception; Chief Writer told 250 words is the agreed target.
- G4: style frame, drawn model sheets, texture library, and Chief Illustrator conditions HQ-1 to HQ-7 (in G4-submission-v1.md).
- Closing parent in the art: Subject Expert recommends a father; Head of Operations to confirm.
- Mr P decisions: confirm the greenlight, accept paperback first (no board book yet), which parts a person must create (sets KDP AI disclosure), $0 spend.

## Mr P decisions, 15 Dec 2026 (16:29 EAT, in writing)
1. Greenlight for Big Love, Little One: CONFIRMED (G0 passed, no longer provisional).
2. Paperback first (no board book yet): ACCEPTED.
4. KDP: agents may upload to Amazon KDP and complete every step, saving as draft; only Mr P presses Publish (also recorded in CLAUDE.md).
3. Creation: ALL parts (text, art, layout, cover) are AI-created; a human (Mr P) reviews everything and gives the go-ahead. KDP AI disclosure: text, images and translations as applicable = AI-generated; record this in ai-log.md and kdp-metadata.md.

## Prompt
See the block in the thread reply, also saved below.

```text
You are working for Acacia Lantern Publishing (CEO: Mr P, the only human). Your job in this run: (A) close out the company records for the finished book "The Birth of Jesus" (A06, Acacia Lantern Faith), then (B) take the next book, "Big Love, Little One" (Acacia Lantern Little Ones, ages 0-3), from its current state to a finished package saved as KDP drafts (not published), by working through the company's agent roles and the HQ approval gates. Work until both parts are done. Do not stop to ask me questions unless a rule below says only Mr P can decide; collect those in one list instead and keep going on everything else.

== HARD RULES (never break) ==
1. KDP: Mr P has approved in writing (15 Dec 2026) that you may upload to Amazon KDP and complete every step, but NEVER publish. Use his existing KDP account in his Chrome where he is already signed in (never type, ask for or store his password). Create the title drafts, upload the manuscript and cover files, fill in every field, run the KDP previewer, and click "Save as Draft". NEVER click "Publish Your Kindle eBook", "Publish Your Paperback Book" or any other final publish or submit button: Mr P presses Publish himself. If KDP asks you to accept new terms, sign a contract, enter tax or bank details, or order proof copies, stop that step and add it to Mr P's list. Do NOT spend money, create new accounts, send email or post anywhere.
2. ChatGPT: use it ONLY in Mr P's own Chrome browser through Claude in Chrome (chatgpt.com, he is signed in to ChatGPT Plus). NEVER use the Google Doc "00_AI-Playground_Claude-and-ChatGPT" or any Drive "Playground" doc for ChatGPT. Open a temporary chat (chatgpt.com/?temporary-chat=true) for each job so other chats don't leak in, and don't overwrite any unsent draft in the composer. Give ChatGPT the drafting, critiques, revisions, art prompts, checklists and metadata drafts, to save Claude usage.
3. Check every ChatGPT result independently before you use it: facts against reliable sources (zoo/university/government pages, KDP Help pages), word counts and rules by running them yourself, and art against the brief. Record each check. Never paste ChatGPT output into a final file unchecked.
4. No passwords, keys or personal data in any file.
5. Children's safety and accuracy come first (hq/policies/child-safety.md). Every action the book asks a toddler to do must be safe on a floor or rug.

== WHERE THINGS ARE ==
- Repo: github.com/pastanlusiba-ui/lantern-publishing, branch claude/project-thread-boknk4. Commit there. If you cannot push to GitHub, save every file you make in the Drive folders below with the same names and tell Mr P at the end.
- Rules to read first: CLAUDE.md, hq/policies/house-rules.md, hq/policies/gates.md, hq/policies/child-safety.md, hq/policies/ai-and-rights.md, hq/standards/ (voice lanes, visual standards), .claude/skills/lantern-gate-submission, lantern-skill-builder, group-design-books-with-designcraft-pdfcraft, group-illustrate-with-photocraft-vectorcraft.
- Roles: .claude/agents/lantern-little-ones-<role>.md (head-of-operations, subject-expert, researcher, writer, illustrator, book-designer, market-researcher, marketer, finance-expert, it-expert) and .claude/agents/hq-*.md (HQ chiefs, hq-head-of-operations). For A06 use .claude/agents/lantern-faith-*.md.
- Big Love, Little One title folder: companies/little-ones/titles/big-love-little-one/ (read HANDOVER-TO-DUET.md, plan.md, concept.md, manuscript/manuscript-v2.md, G0/G3/G4 submission files with their reviews, research/fact-check-v1.md, art/, design/design-spec.md, budget-draft.md, marketing-outline.md, ai-log.md).
- Build kit that made the A06 and pilot files: companies/faith/titles/a06-the-birth-of-jesus/build-kit/ (build-kit-2026-12-12.tgz + books_final_texts.py). Mr P's Mac also has the pipeline you used for A06.
- Drive: book folder "04 Little Ones - Big Love, Little One" https://drive.google.com/drive/folders/15OoBa51fVTbpAs8QiT029Wc5bmazUeHL ; A06 folder https://drive.google.com/drive/folders/1OoGg5B3XI1zpvKfowO48CukClSZP6BFB
- Mr P Dashboard (Google Sheet 11hM2WPsWVy3ygimF7qmHQRJw0k4jTtUYFYMi62mWg1M): update your rows in the Work tab when you report; put every question for Mr P as a new row in the Decisions tab (next D-### number, with your recommendation).

== HOW TO WORK THROUGH THE ROLES ==
For each step, act as the role that owns it: read that role's file in .claude/agents/ first and work to it. If you can run those agents (Claude Code subagents), dispatch to them, at most 4 at a time; otherwise do the work yourself in that role. Label every file and review with the role name and "(done by Claude Duet acting as <role>)". Follow gates.md exactly: producer submits with the lantern-gate-submission form (G<n>-submission-v<k>.md in the title folder), company reviewers review, the company Head of Operations signs last with "APPROVED FOR HQ", then the HQ chief(s) review. A reviewer must not approve their own work; if they find problems, verdict RETURNED with numbered changes, fix, and resubmit as v<k+1>. After each role finishes a task, append its lesson to companies/little-ones/lessons/<role>.md (HQ: hq/lessons/<role>.md) using lantern-skill-builder.

== PART A: CLOSE OUT A06 THE BIRTH OF JESUS (do this first, quickly) ==
Read companies/faith/titles/a06-the-birth-of-jesus/records-check-2026-12-15.md and close every item:
1. Copy every final file (Kindle cover JPG, Kindle EPUB, EPUB 3, phone PDF, A4 PDF, paperback PDFs if made) for both editions into a Drive subfolder "Final package 2026-12-15" inside the A06 folder.
2. Save the final texts as manuscript/ages-2-3-final.md and manuscript/ages-4-6-final.md; write ai-log.md (which tools made text, art and layout; the KDP AI-disclosure answer); write kdp-metadata.md (title, subtitle, description, 7 keywords, 2-3 categories, price per marketplace, imprint "Acacia Lantern Books", AI disclosure).
3. Write the missing gate records G2-G7 (as they actually happened; say honestly where a check was done late, by whom, and what it found), including the art check against the tradition list (no stable, kings at the manger or donkey shown as scripture fact; people shown as first-century Middle Eastern Jews).
4. Update status.md; add A06 production lessons for the Faith writer, illustrator, book designer, researcher, IT expert and head of operations, and the HQ chiefs who reviewed.
5. Update the dashboard row "The Birth of Jesus for Christmas" (status, 100% or true %, link to the Drive package).
6. If A06 is not already in KDP, upload both editions as drafts (rule 1): files, metadata, imprint "Acacia Lantern Books", AI disclosure "AI-generated" for text and images, previewer check, Save as Draft. List what only Mr P can do for A06 (the word "virgin" on 4-6 p8 if still open, press Publish).

== PART B: FINISH "BIG LOVE, LITTLE ONE" ==
Format: 24-page 8.5 x 8.5 in premium-colour paperback (KDP print on demand) + Kindle fixed-layout e-book. One edition, 250 words, refrain "Big love, little one." Global book. Spend: $0.
Do these gates in order, each with its submission file and reviews:
G1 Research (Researcher; Subject Expert, Head of Ops; Chief Researcher): accept or extend research/fact-check-v1.md into a G1 brief; source the habitat ranges of all seven animals for the page-2 map; check title uniqueness on Amazon and Google Books (use Mr P's Chrome; record what you saw; if a near-identical title exists, have the Marketer propose 2 alternatives and add a Decisions row).
G2 Budget (Finance Expert; Head of Ops; Chief Finance Officer): $0 plan; KDP print cost and royalty at 2-3 list prices from the live KDP calculator/Help pages; e-book price in the 70% band. Any cost goes to Mr P as a Decisions row, not spent.
G3 Manuscript (Writer; Subject Expert, Head of Ops; Chief Writer + Chief Subject Expert): manuscript-v3 with the 22-23 reading note ("Say these softly; don't do them."), the parent reading note placed, 20-21 recorded as an accepted exception; re-run the voice-lanes 2.6 checks; close every condition in the G3 v2 reviews. Get ChatGPT to do a read-aloud critique, then check it.
G4 Characters and storyboard (Illustrator; Subject Expert + Book Designer, Head of Ops; Chief Illustrator): make the style frame, drawn model sheets for every animal pair and the closing family (father as closing parent unless the Head of Ops decides otherwise and records why), and the storyboard thumbnails; meet conditions HQ-1 to HQ-7 in G4-submission-v1.md. Use the tools that made the A06 art; follow ai-and-rights.md; log every tool and prompt in ai-log.md.
G5 Final art and layout (Illustrator + Book Designer; Subject Expert, Head of Ops; Chief Illustrator + Chief Book Designer): all spreads and the cover; layout per design/design-spec.md (Alegreya, safe zones, bleed); check every animal fact in the pictures; check the final KDP trim, bleed, margin and spine numbers on the live KDP Help pages and cover calculator. Then make every version with the build kit: Kindle cover 2560 px JPG, Kindle fixed-layout EPUB, EPUB 3, phone PDF, A4 print-at-home PDF, KDP paperback interior PDF and full-wrap cover PDF. Open each file and check it page by page (text inside safe zone, no typos, images 300 dpi, fonts embedded, page count right). Save a contact sheet.
G6 Launch plan and metadata (Marketer; Head of Ops; Chief Marketing Officer): kdp-metadata.md (title, subtitle, description, 7 backend keywords, categories, prices per marketplace, age 0-3, imprint "Acacia Lantern Little Ones", AI disclosure from ai-log.md) and a draft-only launch plan (baby shower and Valentine's angles). Nothing is posted or sent.
G7 Publish readiness (Head of Ops; Group Head of Operations, then Mr P signs off): upload the e-book and the paperback to KDP as drafts (rule 1) with every field filled (imprint "Acacia Lantern Little Ones", AI disclosure "AI-generated" for text and images, a human reviews everything), check them in the KDP previewer, fix any KDP warnings, and Save as Draft. Write kdp-upload-record.md (what was entered in each field, previewer result, screenshots). Mark G7 as "awaiting Mr P: press Publish".
Put all final files in a Drive subfolder "Final package" in the book's Drive folder, and the records in the repo title folder. Update status.md and the dashboard row for this book after each gate.

== WHEN YOU FINISH ==
Write one short report to Mr P (also saved as companies/little-ones/titles/big-love-little-one/report-duet.md and in the Drive book folder) with: what is done for A06 and for Big Love, Little One; links to both final packages; every gate verdict; anything not done and why; and one numbered list of what only Mr P must do (review both books in the KDP drafts and press Publish, anything KDP blocked such as new terms or tax details, any cost). Mr P has already confirmed the greenlight, accepted paperback first, and decided that all parts are AI-created with a human review (see HANDOVER-TO-DUET.md). If you run out of time or usage, stop at the end of a gate, save everything, update status.md and the dashboard, and write the report with the exact next step.
```
