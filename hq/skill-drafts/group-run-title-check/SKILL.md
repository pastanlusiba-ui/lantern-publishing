---
name: group-run-title-check
description: Use on day one of every title, and again at G0 and G6, to check the title is not already taken.
---
owner: hq-chief-researcher (with hq-chief-marketing-officer)
level: group (draft)
version: 0.1
last_tested: not yet
status: draft

(done by Claude Duet acting as lantern-group-head-of-operations, 2026-12-16) DRAFT ONLY: not installed, not in skills/REGISTRY.md. Needs the owner chief's craft review and the HQ People & Skills Lead's review before use.

Sources: hq/lessons/chief-researcher.md (13 Dec, 16 Dec), chief-market-researcher.md, chief-marketing-officer.md, chief-it-officer.md (16 Dec); company lessons in most companies' researcher and market-researcher files.

# Steps
1. Run the Google Books API search first thing in the day (the shared key's daily quota often runs out): exact title, reversed, shortened, and the series name.
2. Try books.google.com and Amazon search by fetch. If refused (common: quota 0, HTTP 429, blocked hosts), record which hosts failed and when.
3. Add a general web search for each form.
4. Write research/title-check-YYYY-MM-DD.md: each query, host, result, and a verdict of clear, clash, or "not proven clear".
5. If not proven clear, add an Amazon title search to Mr P's list before Publish.
6. Run the brand name check (no "Lantern" alone, house naming rules) in the same file.

# Checklist before submitting
- [ ] Exact, reversed and short forms searched
- [ ] Every failed host recorded with time
- [ ] Verdict is honest ("not proven clear" if any main source failed)
- [ ] Mr P item added where needed

# Good example / bad example (figures illustrative; check real ones)
- Good: "Google Books API: HTTP 429 at 09:10; Amazon blocked; web search: no exact match. Verdict: not proven clear. Mr P item D-4 added."
- Bad: "No books found with this title."

# Test cases
1. Input: API quota 0. Good output: verdict "not proven clear" and a Mr P item.
2. Input: exact title used by a 2019 picture book. Good output: verdict clash, with the book named and an alternative proposed.
