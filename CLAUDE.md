# Acacia Lantern Publishing: operating rules

This repo runs Acacia Lantern Publishing's agent organization. Mr P is the CEO and the only human.

## Always
- Read `hq/policies/house-rules.md` before starting work.
- Work moves through the gates in `hq/policies/gates.md`. Use the `lantern-gate-submission` skill for every submission.
- After every task, the agent that did it appends to its lessons log (`lantern-skill-builder` skill).
- Keep Christian values in every book write-up, in all companies, not only Faith: `hq/policies/christian-values.md`.
- Store work for a book under `companies/<slug>/titles/<title-slug>/`.

## Never, without Mr P's written approval in this session
- Publish, upload or submit anything to a retailer, printer, platform or person outside Acacia Lantern Publishing. Standing exception (Mr P in writing, 15 Dec 2026): agents may upload books to Amazon KDP in Mr P's existing, signed-in account and complete every step up to the final Publish button, saving as draft. Only Mr P presses Publish.
- Spend money, sign up for accounts, accept terms, or sign contracts.
- Send email or post on social media.
- Create or close a company, or change the brand.

## Don't
- Edit files in `.claude/agents/lantern-*` by hand: change `roles/` or the profile, then run `tools/make_company.py`.
- Put passwords, keys or personal data in any file.
