# Acacia Lantern Publishing agents

Agent definitions, skills and policies for Acacia Lantern Publishing's AI organization:
a central HQ (Mr P as CEO plus 13 agents: 10 chiefs, a Chief Security Officer, a People & Skills Lead and a Communications & Brand Lead) and one "Acacia Lantern X" company per
major children's book category, each with 10 agents.

Design doc: Acacia Lantern Publishing - Agent Organization Design (Google Drive, Acacia Lantern Publishing folder).

## Layout

| Path | What it holds |
|---|---|
| `CLAUDE.md` | Operating rules every session in this repo follows |
| `hq/policies/` | House rules, approval gates, AI and rights, child safety, brand, security |
| `.claude/agents/hq-*.md` | The 13 HQ agents |
| `roles/*.md` | The 10 company role templates (one per role, shared by all companies) |
| `companies/LIST.md` | Working list of companies and their status |
| `companies/<slug>/profile.yaml` | Category profile that fills the templates for one company |
| `.claude/agents/lantern-<slug>-*.md` | Generated company agents (do not edit by hand) |
| `.claude/skills/` | Approved skills (group-level and company-level) |
| `companies/<slug>/skill-drafts/` | Skills drafted by agents, waiting for approval |
| `companies/<slug>/lessons/` | One lessons log per agent |
| `companies/<slug>/titles/` | One folder per book, with its gate submissions |
| `skills/REGISTRY.md` | Every approved skill, its owner, version and last test |
| `reports/` | Weekly reports to Mr P |

## Add or refresh a company

1. Write `companies/<slug>/profile.yaml` (copy `companies/picture-books/profile.yaml`).
2. Run `python3 tools/make_company.py <slug>`.
3. Commit the generated files in `.claude/agents/`.

Edit a role for every company by changing `roles/<role>.md` and re-running the script for each company.

## Pilot

HQ plus Acacia Lantern Picture Books take one book from G0 (idea) to G6 (launch plan).
Nine launch companies are set up (see `companies/LIST.md`); the pilot runs first.
