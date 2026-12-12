# Approval gates

| Gate | Produced by | Company approval | HQ approval |
|---|---|---|---|
| G0 Idea and demand case | Subject Expert + Market Researcher | Subject Expert, then Head of Operations | Chief Subject Expert + Chief Market Researcher, then **Mr P greenlights** |
| G1 Research brief | Researchers | Subject Expert, then Head of Operations | Chief Researcher (where facts matter) |
| G2 Budget | Finance Expert | Head of Operations | Chief Finance Officer; **Mr P above limit** |
| G3 Manuscript | Writer | Subject Expert, then Head of Operations | Chief Writer + Chief Subject Expert |
| G4 Characters and storyboard | Illustrator | Subject Expert + Book Designer, then Head of Operations | Chief Illustrator |
| G5 Final art and layout | Illustrator + Book Designer | Subject Expert, then Head of Operations | Chief Illustrator + Chief Book Designer |
| G6 Launch plan and metadata | Marketer | Head of Operations | Chief Marketing Officer |
| G7 Publish | Head of Operations | Head of Operations | Group Head of Operations, then **Mr P signs off** |

**Head of Operations signs off last at company level, on every gate.** The company Head of Operations is accountable for all company work. Nothing goes to an HQ chief without the Head of Operations' approval, and only the Head of Operations sends it to HQ. HQ chiefs return any submission that arrives without it.

HQ spending limit without Mr P: **not set yet (ask Mr P)**. Until it is set, every cost goes to Mr P.

## Submission form
Save as `companies/<slug>/titles/<title-slug>/G<n>-submission-v<k>.md`:

```
gate: G<n> <name>
title: <working title>
company: Acacia Lantern <X>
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

The company Head of Operations adds a final company review (`reviewer: lantern-<slug>-head-of-operations`, `verdict: APPROVED FOR HQ`) before the file goes to HQ.
