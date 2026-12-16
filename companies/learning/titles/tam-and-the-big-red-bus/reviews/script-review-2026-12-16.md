# Script review: `tools/decodable_check.py` (2026-12-16)

Plan row "Script review": owner Subject Expert, prepared by the IT Expert, company approver Head of Operations, HQ approvers Chief IT Officer + Chief Security Officer. The script only reads local text files, so the review is recorded here in the title folder; the coordinator copies the verdict to `hq/security/reviews/` and a row to `hq/security/tool-reviews.md` (asked for in `hq-lessons-pending.md`, since workers do not edit `hq/`).

```
submission: script review
title: Tam and the Big Red Bus (Lantern First Readers, Stage 1)
company: Acacia Lantern Learning
submitted by: lantern-learning-it-expert (done by Claude Duet acting as lantern-learning-it-expert)
date: 2026-12-16
what is submitted:
  - tools/decodable_check.py, 106 lines, SHA-256 5bec5382ada70cd4449805677fce21421d700b5b522a04d65d7978287726b278 (unchanged since 13 Dec)
  - tools/test_decodable_check.sh (new today), SHA-256 f8d1be93f913ce79fa95c6e1ec8b51932dbf03aa7af6e3908df2c1692d5c23b8
  - tools/README.md (new today); tools/samples/ (2 passing samples) and tools/samples/planted/ (5 planted-error files, new today)
checked against: hq/policies/security.md rules 2, 4, 5; IT Expert role (offline, no accounts/keys/network, README and a test); CSO role "code in title folders" (local files only, no network, no secrets, no writes outside its folder, run with python3 -I); concept.md word-list rules 1-7
open issues: 1. Known functional gaps (below) are covered by the human read, not fixed, because any edit needs a new review. 2. The coordinator records this verdict under hq/security/.
```

## IT Expert: what I checked (preparer)

**Code read line by line.**
| Check | Result |
|---|---|
| Imports | `re` and `sys` only (lines 13-14). No `os`, `subprocess`, `socket`, `urllib`, `requests`, `pathlib`, `eval`, `exec`, `pickle`, no dynamic import |
| File access | One `open(sys.argv[2], encoding="utf-8")` for reading (line 94), closed by `with`. **No write, no delete, no rename, no temp files** |
| Network | None |
| Secrets, accounts, environment | None read or written; no environment variables used |
| Output | Prints a report to stdout; exits 0 (PASS) or 1 (FAIL / bad arguments) |
| Regex | `[A-Za-z']+`: linear, no catastrophic backtracking |
| Arguments | Story number checked against 1-6 before use; any other input prints the usage text and exits 1 |

**Runs (all with `python3 -I`, Python 3.13.18).** `sh tools/test_decodable_check.sh`: 7 of 7 as expected. Both samples PASS; planted errors FAIL with the right reasons: "up" in story 1 (u not yet taught); "said", "Gran", "put", "Nan's" in story 6 (shape, blend, irregular, apostrophe); "I" in story 3 (tricky word not yet taught); "Ken", "pecks", "hen" in story 2 (name and letters not yet taught); "tent", "ants" in story 5 (final blends). Extra hand tests: "sunset", "rabbit" give WARN (two syllables, check by ear); "go into" FAIL in story 4 and PASS in story 5, as the tricky-word table says. A missing file gives a Python error and a non-zero exit, so it cannot be mistaken for a PASS.

**Known functional gaps (not security).** A person's read-aloud covers these; any fix is a new version and a new review.
1. Numerals and symbols are ignored (only letters are checked). Child text has none; keep it that way.
2. The irregular list lacks **"bull"** and **"puss"** (the /ʊ/ vowel, spelled with taught letters) and **"pass"** (a UK/US "bath"-vowel word the concept bans). None of the three is in the book (grep, 16 Dec).
3. Any decodable capitalised name not in the name list is treated as an ordinary word (e.g. "Pam" passes). Acceptable: it is decodable.
4. Pointed at any file, it will print that file's failing words to the screen. Low risk: it is run by the operator on local files only.

**README and test added** as my role requires (`tools/README.md`, `tools/test_decodable_check.sh`). The test is a POSIX shell script that runs the checker on files in `samples/`, discards their output and prints one line per case. It writes nothing and uses no network.

---

## Company review 1: Subject Expert (owner of the rules)
```
reviewer: lantern-learning-subject-expert (done by Claude Duet acting as lantern-learning-subject-expert)
verdict: APPROVED
changes required: none
reason: The sets, tricky words, names and banned list in the code match concept.md and the G1 brief (Letters and Sounds Phase 2 sets 1-5, read in the 2007 document today by the Researcher). "into" is our own tricky word (in + to), not a Letters and Sounds one, and is listed as such in G1.
```
The three gaps in point 2 are real phonics risks; I add "bull, puss, pass and any oo-/ar-sounding word" to the human phonics reader's brief (Mr P's list).

## Company review 2: Head of Operations (final company review)
```
reviewer: lantern-learning-head-of-operations (done by Claude Duet acting as lantern-learning-head-of-operations)
verdict: APPROVED FOR HQ
changes required: none
reason: Prepared by the IT Expert, rules confirmed by the Subject Expert, both in order. I re-ran the test (7/7) and read the script myself: re and sys only, one read, no writes. README and test now exist as the IT role requires.
```

## HQ review 1: Chief IT Officer
```
reviewer: hq-chief-it-officer (done by Claude Duet acting as hq-chief-it-officer)
verdict: APPROVED for use on this title's text files, version SHA-256 5bec5382...b278 only
changes required: none
reason: Offline, standard library only, runs in the repo with python3 -I, a README and a repeatable test. Small text files, no binaries. Approval names this hash; any edit (including the list additions in gap 2) needs a new review, with the test updated to cover the change.
```
Conditions: (1) run only with `python3 -I`, from the repo, on group-made text files; (2) the run log for each session goes in `reviews/` (today: `reviews/decodable-check-log-2026-12-16.md`); (3) before it becomes a group skill or is copied to another title, the IT Expert generalises the story table into a data file and it is reviewed again; (4) it runs in the cloud container or on Mr P's Mac alike: no environment limits.

## HQ review 2: Chief Security Officer
```
reviewer: hq-chief-security-officer (done by Claude Duet acting as hq-chief-security-officer)
verdict: APPROVED (security) for use on this title's text files, same hash
changes required: none
reason: Local files only, read-only, no network, no secrets, no writes anywhere, run with python3 -I. Text it reads is data; it executes nothing from the file. The test script likewise reads only samples/ and writes nothing.
```
Notes: the extraction helper the Writer used today to pull child text out of the manuscript lived in `/tmp`, outside the repo, and is not part of the book or this approval; if the company wants to keep it, it comes to IT and Security for review like any script. The same AI system (Claude Duet) acted in every role in this file; each review re-ran the checks rather than trusting the preparer, but no person has reviewed this code.
