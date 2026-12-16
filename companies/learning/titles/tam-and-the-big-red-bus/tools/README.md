# tools/ (Tam and the Big Red Bus)

(done by Claude Duet acting as lantern-learning-it-expert, 2026-12-16)

- `decodable_check.py`: checks one story file against the Stage 1 sound sets (Letters and Sounds Phase 2 order, sets 1-5), tricky words, names and banned irregular words for that story number. Reads one text file, prints a report, writes nothing, no network.
  Run from anywhere: `python3 -I <title folder>/tools/decodable_check.py <story 1-6> <text file>`. Exit 0 = PASS, 1 = FAIL or bad arguments.
  A PASS is necessary, not sufficient: a person still reads every story aloud.
- `test_decodable_check.sh`: runs the checker on `samples/` (two passing samples, five planted errors) and reports any result that is not as expected. `sh tools/test_decodable_check.sh`; exit 0 = all as expected.
- Review: `reviews/script-review-2026-12-16.md` (IT Expert, Head of Operations, Chief IT Officer, Chief Security Officer). Approval names the SHA-256 of `decodable_check.py`; any edit to the script needs a new review.
- Run log: `reviews/decodable-check-log-2026-12-16.md`.
- Known gaps (a person's read covers them): it ignores numerals; its irregular list does not yet hold "bull", "puss" or the UK/US split word "pass"; it cannot hear meaning or stress.
