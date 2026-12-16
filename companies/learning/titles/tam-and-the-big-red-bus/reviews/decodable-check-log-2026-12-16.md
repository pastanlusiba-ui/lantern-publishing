# Decodable check log, 2026-12-16: Tam and the Big Red Bus

(done by Claude Duet acting as lantern-learning-writer, with the IT Expert's runner)
Every run of `tools/decodable_check.py` today, in order, with its full output. Runs are made after every change to `manuscript/story1.txt`-`story6.txt` or the manuscript file.

**How the manuscript file is checked.** The script takes one story number and one text file, so a whole manuscript (which also holds grown-up headings, notes and art notes that are not child text and are not limited to taught sounds) cannot be checked in one call. For each story, a small read-only helper outside the title folder (`/tmp/tamcheck/extract.py`, not part of the book) copies the child text of that story out of the manuscript: the title line, every story line, and the "Words to sound out" and "Tricky words" lists (with the "(a sound word: the horn)" note removed). The checker then runs on that text with the story's number. Grown-up text is set in the grown-ups' style and is not checked (manuscript Designer note).
The runner records the first 16 characters of the script's SHA-256 so each run can be tied to the reviewed version (`reviews/script-review-2026-12-16.md`, full hash 5bec5382...b278).

## Run: 1. Baseline before any change today (v2 text; story files + manuscript-v2.md)
Time (UTC): 2026-12-16T08:57:52Z. Script SHA-256: 5bec5382ada70cd4...
```
$ python3 -I tools/decodable_check.py 1 manuscript/story1.txt
Story 1: 48 words, 15 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 2 manuscript/story2.txt
Story 2: 68 words, 23 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 3 manuscript/story3.txt
Story 3: 74 words, 25 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 4 manuscript/story4.txt
Story 4: 74 words, 29 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 5 manuscript/story5.txt
Story 5: 65 words, 27 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 6 manuscript/story6.txt
Story 6: 87 words, 36 different
RESULT: PASS (now read it aloud)
exit 0
[Void manuscript-v2 output removed from this log to keep it readable: six runs on wrongly extracted text, 10117 FAIL lines and 104 WARN lines, every one on a grown-up or change-log word; each of the six ended RESULT: FAIL, exit 1.]
```

**Note on run 1 (honest record):** the six story-file runs above are valid (all PASS). The manuscript-v2 runs in run 1 are **void**: my extraction helper had a bug (its title pattern swallowed the rest of the file), so it fed the checker the whole manuscript, grown-up text and change log included, and the FAILs are grown-up words such as "order", "list", "review". The helper was fixed (title pattern limited to one line) and checked by eye on stories 1 and 6 before run 2. Nothing in the book changed between runs 1 and 2.

## Run: 2. Baseline repeated with the fixed extraction helper (v2 text; story files + manuscript-v2.md)
Time (UTC): 2026-12-16T08:58:25Z. Script SHA-256: 5bec5382ada70cd4...
```
$ python3 -I tools/decodable_check.py 1 manuscript/story1.txt
Story 1: 48 words, 15 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 2 manuscript/story2.txt
Story 2: 68 words, 23 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 3 manuscript/story3.txt
Story 3: 74 words, 25 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 4 manuscript/story4.txt
Story 4: 74 words, 29 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 5 manuscript/story5.txt
Story 5: 65 words, 27 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 6 manuscript/story6.txt
Story 6: 87 words, 36 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 1 <child text of Story 1 extracted from manuscript/manuscript-v2.md: title, story lines, word lists>
Story 1: 63 words, 15 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 2 <child text of Story 2 extracted from manuscript/manuscript-v2.md: title, story lines, word lists>
Story 2: 91 words, 23 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 3 <child text of Story 3 extracted from manuscript/manuscript-v2.md: title, story lines, word lists>
Story 3: 99 words, 25 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 4 <child text of Story 4 extracted from manuscript/manuscript-v2.md: title, story lines, word lists>
Story 4: 103 words, 29 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 5 <child text of Story 5 extracted from manuscript/manuscript-v2.md: title, story lines, word lists>
Story 5: 92 words, 27 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 6 <child text of Story 6 extracted from manuscript/manuscript-v2.md: title, story lines, word lists>
Story 6: 123 words, 36 different
RESULT: PASS (now read it aloud)
exit 0
```

## Run: 3. After manuscript-v3.md was made (art notes, grown-up line, Designer note changed; story files untouched)
Time (UTC): 2026-12-16T09:02:21Z. Script SHA-256: 5bec5382ada70cd4...
```
$ python3 -I tools/decodable_check.py 1 manuscript/story1.txt
Story 1: 48 words, 15 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 2 manuscript/story2.txt
Story 2: 68 words, 23 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 3 manuscript/story3.txt
Story 3: 74 words, 25 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 4 manuscript/story4.txt
Story 4: 74 words, 29 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 5 manuscript/story5.txt
Story 5: 65 words, 27 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 6 manuscript/story6.txt
Story 6: 87 words, 36 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 1 <child text of Story 1 extracted from manuscript/manuscript-v3.md: title, story lines, word lists>
Story 1: 63 words, 15 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 2 <child text of Story 2 extracted from manuscript/manuscript-v3.md: title, story lines, word lists>
Story 2: 91 words, 23 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 3 <child text of Story 3 extracted from manuscript/manuscript-v3.md: title, story lines, word lists>
Story 3: 99 words, 25 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 4 <child text of Story 4 extracted from manuscript/manuscript-v3.md: title, story lines, word lists>
Story 4: 103 words, 29 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 5 <child text of Story 5 extracted from manuscript/manuscript-v3.md: title, story lines, word lists>
Story 5: 92 words, 27 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 6 <child text of Story 6 extracted from manuscript/manuscript-v3.md: title, story lines, word lists>
Story 6: 123 words, 36 different
RESULT: PASS (now read it aloud)
exit 0
```

## Run: 4. Sound chart example words in manuscript-v3.md (sets 1-2 as story 1, set 3 as story 2, set 4 as story 3, set 5 as story 4), and .md against .txt
Time (UTC): 2026-12-16T09:02:33Z. Script SHA-256: 5bec5382ada70cd4...
```
$ python3 -I tools/decodable_check.py 1 <chart words: tap pat taps tin Nan mad sips>
Story 1: 7 words, 7 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 2 <chart words: pot cat cap>
Story 2: 3 words, 3 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 3 <chart words: peck Peg up red>
Story 3: 4 words, 4 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 4 <chart words: hen bus puff hill mess>
Story 4: 5 words, 5 different
RESULT: PASS (now read it aloud)
exit 0
$ compare story lines in manuscript-v3.md with story1-6.txt (script)
story 1: md lines 16, txt lines 16: IDENTICAL
story 2: md lines 17, txt lines 17: IDENTICAL
story 3: md lines 20, txt lines 20: IDENTICAL
story 4: md lines 19, txt lines 19: IDENTICAL
story 5: md lines 17, txt lines 17: IDENTICAL
story 6: md lines 20, txt lines 20: IDENTICAL
```

## Run: Run 5: closing check after the G4 v2 art and design edits (no story text or manuscript changed since Run 4; run to confirm)
Time (UTC): 2026-12-16T09:15:41Z. Script SHA-256: 5bec5382ada70cd4...
```
$ python3 -I tools/decodable_check.py 1 manuscript/story1.txt
Story 1: 48 words, 15 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 2 manuscript/story2.txt
Story 2: 68 words, 23 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 3 manuscript/story3.txt
Story 3: 74 words, 25 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 4 manuscript/story4.txt
Story 4: 74 words, 29 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 5 manuscript/story5.txt
Story 5: 65 words, 27 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 6 manuscript/story6.txt
Story 6: 87 words, 36 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 1 <child text of Story 1 extracted from manuscript/manuscript-v3.md: title, story lines, word lists>
Story 1: 63 words, 15 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 2 <child text of Story 2 extracted from manuscript/manuscript-v3.md: title, story lines, word lists>
Story 2: 91 words, 23 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 3 <child text of Story 3 extracted from manuscript/manuscript-v3.md: title, story lines, word lists>
Story 3: 99 words, 25 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 4 <child text of Story 4 extracted from manuscript/manuscript-v3.md: title, story lines, word lists>
Story 4: 103 words, 29 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 5 <child text of Story 5 extracted from manuscript/manuscript-v3.md: title, story lines, word lists>
Story 5: 92 words, 27 different
RESULT: PASS (now read it aloud)
exit 0
$ python3 -I tools/decodable_check.py 6 <child text of Story 6 extracted from manuscript/manuscript-v3.md: title, story lines, word lists>
Story 6: 123 words, 36 different
RESULT: PASS (now read it aloud)
exit 0
```
