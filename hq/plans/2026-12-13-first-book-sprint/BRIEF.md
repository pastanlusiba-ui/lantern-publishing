# Overnight sprint: a first book for every company (12-13 Dec 2026)

**Asked by Mr P (CEO), sent 00:13 EAT on 13 Dec 2026:** "I need the entire company to develop and finish a plan for having at least one book per individual/category company with each office having finalised its responsibilities. The chiefs of operation HQ can take the decisions that need me for me. He will brief me in the morning. If there is anything I need to change, I will change it then."

Mr P is asleep until 06:00 EAT (03:00 UTC) on 13 Dec. Nobody can ask him anything tonight.
This brief was set up by Claude (the orchestrator that starts each agent). The work itself belongs to the agents in their roles.

## Delegation (what the Group Head of Operations may decide for Mr P tonight)
- **Allowed:** internal planning decisions Mr P can easily reverse in the morning: which title each company plans first, plan content, schedules, role and responsibility definitions, and a *provisional* G0 greenlight marked "delegated, pending Mr P".
- **Not allowed, queue for Mr P:** spending money (every cost, since no spend limit is set), publishing or uploading (KDP or anything), sending anything outside the group, creating accounts, accepting terms, changing sharing or permissions, creating or closing companies, changing the brand.
- Every delegated decision goes in `hq/plans/2026-12-13-first-book-sprint/decisions-log.md` with its reasoning.

## Inputs every agent should use
- House rules and gates: `hq/policies/house-rules.md`, `hq/policies/gates.md`, `child-safety.md`, `ai-and-rights.md`, `brand.md`, `voice-and-messaging.md`.
- Company profile: `companies/<slug>/profile.yaml`; company list `companies/LIST.md`.
- Research v1 (verified): `/mnt/project-files/research/global-childrens-book-market-v1.md`; ChatGPT round 1 verification: `/mnt/project-files/research/chatgpt-round1-verification.md`. Research v2 is in progress elsewhere.
- Faith only: the Acacia Lantern Books imprint (33 titles) in `hq/intake/2026-12-12-acacia-lantern-books/` and `companies/faith/` (A06 The Birth of Jesus is due for Christmas 2026, e-book only, Mr P OKs texts by 15 Dec).
- Web search is allowed for evidence. Mark anything you could not check `[TO VERIFY]`. Never cite consultancy market-size reports.

## Rules for tonight
- Planning only. No manuscripts or final art are required, but a sample spread of text or a one-page concept is welcome where it helps the plan.
- A company's first book should be achievable at **$0 cash cost** (house team + AI tools already available + Amazon KDP-style print on demand), because no budget is approved. List any cost that would help as a request for Mr P.
- Global market first (house rule 11); the group as a whole should include some African-centred titles (rule 12). The Chief Subject Expert balances the mix.
- Never edit `.claude/agents/lantern-*` by hand. Role templates live in `roles/`; Claude regenerates agents with `tools/make_company.py` after HQ chiefs finish.
- Keep replies to the orchestrator short: paths written and a 3-5 line summary.

## Where files go
| What | Path | Who |
|---|---|---|
| Demand candidates (3 ideas, evidence) | `companies/<slug>/research/2026-12-13-first-book-demand.md` | Market Researcher |
| Chosen concept + G0 submission | `companies/<slug>/titles/<title-slug>/concept.md` and `G0-submission-v1.md` | Subject Expert |
| Budget draft (G2 preview) | `companies/<slug>/titles/<title-slug>/budget-draft.md` | Finance Expert |
| Positioning and launch outline (G6 preview) | `companies/<slug>/titles/<title-slug>/marketing-outline.md` | Marketer |
| First-book plan (all gates, owners, dates) | `companies/<slug>/titles/<title-slug>/plan.md` | Head of Operations |
| Company responsibilities (finalised) | `companies/<slug>/responsibilities.md` | Head of Operations |
| HQ review of each G0 | appended to the G0 submission file | Chief Subject Expert, Chief Market Researcher |
| HQ responsibilities (finalised) | own agent file `.claude/agents/hq-<role>.md`, plus the matching `roles/<role>.md` template for company roles | each HQ chief |
| Decisions log | `hq/plans/2026-12-13-first-book-sprint/decisions-log.md` | Group Head of Operations |
| Morning briefing | `reports/2026-12-13-morning-briefing.md` | Group Head of Operations |

## Order of work
1. Market Researchers: demand case for 3 candidate first books.
2. Subject Experts: choose one, write the concept and the G0 submission; approve it as Subject Expert.
3. Finance Experts and Marketers: budget draft and marketing outline.
4. Company Heads of Operations: plan, responsibilities, final company review (`APPROVED FOR HQ` or RETURNED).
5. HQ chiefs: G0 reviews; each chief finalises its own responsibilities and its discipline's role template.
6. Group Head of Operations: provisional greenlights (delegated), decisions log, morning briefing.

## Update 13 Dec, 01:00 EAT
- Research v2 is ready: `/mnt/project-files/research/global-childrens-book-market-v2.md` (Google Doc https://docs.google.com/document/d/1qZVg0aw3NjSpTSs7fWDuwE_ogEhZQC3fvYgoQWqvDkY/edit). Headline: Play and Faith show the strongest demand; Stories needs care (middle-grade sales dipped, hits depend on series); there is no reliable global market total.
- ChatGPT is not reachable tonight (Mr P's Mac is closed), so no ChatGPT cross-check was possible.
- First books chosen at step 2 (title folders): little-ones/big-love-little-one, picture-books/hippo-goes-to-bed-at-breakfast, heart/worry-came-too, comics/kinyo-and-haraka-the-big-hide, play/big-lantern-activity-book, discover/our-solar-system-planet-by-planet, faith/a06-the-birth-of-jesus, learning/tam-and-the-big-red-bus, stories/rooftop-detectives-mango-cake.

## Update 13 Dec, 05:05 EAT (compressed schedule)
Work paused from 00:25 to 05:00 EAT because the account hit its usage limit. Step 3 (Finance Expert budget drafts and Marketer outlines) did not run tonight; plans must show those as the next tasks with owners and dates. Briefing is due at 06:00 EAT, so every agent must finish in about 10 minutes and keep files short.
