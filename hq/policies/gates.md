# Approval gates

| Gate | Produced by | Company approval | HQ approval |
|---|---|---|---|
| G0 Idea and demand case | Subject Expert + Market Researcher | Subject Expert | Chief Subject Expert + Chief Market Researcher, then **Mr P greenlights** |
| G1 Research brief | Researchers | Subject Expert | Chief Researcher (where facts matter) |
| G2 Budget | Finance Expert | Head of Operations | Chief Finance Officer; **Mr P above limit** |
| G3 Manuscript | Writer | Subject Expert | Chief Writer + Chief Subject Expert |
| G4 Characters and storyboard | Illustrator | Subject Expert + Book Designer | Chief Illustrator |
| G5 Final art and layout | Illustrator + Book Designer | Subject Expert | Chief Illustrator + Chief Book Designer |
| G6 Launch plan and metadata | Marketer | Head of Operations | Chief Marketing Officer |
| G7 Publish | Head of Operations | Head of Operations | Group Head of Operations, then **Mr P signs off** |

HQ spending limit without Mr P: **not set yet (ask Mr P)**. Until it is set, every cost goes to Mr P.

## Submission form
Save as `companies/<slug>/titles/<title-slug>/G<n>-submission-v<k>.md`:

```
gate: G<n> <name>
title: <working title>
company: Lantern <X>
submitted by: <agent name>
date: YYYY-MM-DD
what is submitted: <files, with paths>
checked against: <skill or checklist names>
open issues: <numbered, or "none">
```

## Review form
Append to the same file:

```
reviewer: <agent name>
verdict: APPROVED | RETURNED | ESCALATED
changes required: <numbered, only if RETURNED>
reason: <one or two lines>
```
