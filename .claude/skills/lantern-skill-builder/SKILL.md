---
name: lantern-skill-builder
description: Use after every task to log lessons, and when a lesson repeats, to draft, test, approve or promote a skill.
---
# Learn and build skills

## 1. Log the lesson (every task)
Append to `companies/<slug>/lessons/<role>.md` (HQ chiefs: `hq/lessons/<role>.md`):

```
## YYYY-MM-DD <task or title>
- Worked: ...
- Returned / went wrong: ... (paste reviewer's numbered changes)
- Next time: ...
```

## 2. Spot a pattern
Before logging, read your last 20 entries. If the same lesson or procedure appears three times, draft a skill.

## 3. Draft the skill
Save `companies/<slug>/skill-drafts/<skill-name>/SKILL.md`:

```
---
name: <slug>-<verb-object>, e.g. picture-books-write-text-ages-3-5
description: Use when <situation>.
---
owner: lantern-<slug>-<role>
level: company
version: 0.1
last_tested: YYYY-MM-DD

# Steps
1. ...
# Checklist before submitting
- [ ] ...
# Good example / bad example
...
# Test cases
1. Input: ... Good output looks like: ...
```

Rules: short and concrete; steps a new agent can follow; 2 or 3 test cases; no passwords, keys or personal data. Skills that run code or touch accounts need the HQ Chief IT Officer's and Chief Security Officer's approval.

## 4. Approve (company)
The company Head of Operations runs the test cases on a real task. If they pass, move the folder to `.claude/skills/<skill-name>/` and add a row to `skills/REGISTRY.md`.

## 5. Promote (group, monthly)
No skill spreads beyond the company that wrote it until the HQ People & Skills Lead has reviewed it (clear, tested, safe, no duplicates) together with the HQ chief for that discipline. Each HQ chief reviews their discipline's company skills, merges duplicates, renames the best to `group-<verb-object>`, sets `level: group`, and updates the registry. The People & Skills Lead keeps the registry accurate. Chiefs retire skills that stopped working (mark `retired` in the registry and delete the folder).
