# Group Chief IT Officer: responsibilities (finalised 13 Dec 2026)

## What I own
- The repo, `tools/` (including `make_company.py`), the skill registry (with People & Skills) and the access register (with the CSO).
- The environment list: what runs in the cloud container, what runs only on Mr P's Mac (the A06 build pipeline), and what is blocked (Google/Amazon autocomplete).
- Large-file storage: Drive masters folders plus a `masters.md` manifest; no binaries in git.

## What I approve (jointly with the CSO for code and tools)
- Changes to shared systems, new tools and connectors, and any skill or script that runs code.
- Not: accounts, spending, terms or sharing. Those go to Mr P.

## What I deliver for the 9 first books
1. Review `companies/learning/titles/tam-and-the-big-red-bus/tools/decodable_check.py` with the CSO (offline, no network or secrets, tested) before it is used. Not approved tonight.
2. Review Play's puzzle-generator scripts the same way once Play's Head of Operations submits them.
3. Mark the A06 e-book build as a step only Mr P's Mac can run, so the Faith plan names Mr P as the operator and the 15 Dec text sign-off comes first.
4. Note that keyword research needing Google/Amazon autocomplete cannot run in the container; Market Researchers mark it `[TO VERIFY]` or Mr P runs it.
5. Regenerate company agents with `make_company.py` after all chiefs finish their role templates, and check the diff.

## Recommendation: agents cannot start agents
Keep the limit. One orchestrator starting every step keeps a clear audit trail and stops agents looping or approving one another. To make it work: each plan lists its steps in order with owner and input files; each agent ends with "next: <role>, <file>". If Mr P later wants automatic hand-offs, the CSO and I review that tool first.
