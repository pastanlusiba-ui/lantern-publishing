---
name: project-artcraft-skill
description: Group design skill for ArtCraft apps (trial v0.1, 2026-12-12) must be reconciled with the CSO conditions file once it exists
metadata:
  type: project
---
Wrote group-design-books-with-designcraft-pdfcraft v0.1 (status trial) on 2026-12-12 before the CSO's conditions file hq/security/reviews/2026-12-12-artcraft-apps.md existed.

**Why:** the skill defers to the CSO file; the apps are alpha with no PDF/X export, so preflight with external tools is mandatory.

**How to apply:** when the CSO file appears, re-check the skill against it and bump to 0.2; run its test cases on a real title before leaving trial.
