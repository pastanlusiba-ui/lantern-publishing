# Lessons: lantern-learning-it-expert

## 2026-12-16 Tam and the Big Red Bus, decodable_check.py review and runs (done by Claude Duet acting as lantern-learning-it-expert)
- Worked: planted test samples with expected exit codes (7 of 7) made the script review concrete; recording the hash and running python3 -I every time.
- Next time: test any helper that feeds the checker before trusting its results: my manuscript-extraction regex (.+)$ with re.S swallowed the whole file and Run 1's manuscript checks were void. Check the extracted text by eye on one story first, and log a void run honestly rather than delete it.
