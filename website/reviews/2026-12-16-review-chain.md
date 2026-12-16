# Bookshop website: review chain

Preview checked: branch claude/bookshop-website, 16 December 2026, local test-mode build (no real domain, no live payments). Reviews in the order the handover asks for. Each review was done by Claude Duet acting in that role, from the files and the built pages; no outside reviewer has seen it yet.

## 1. Subject Expert (done by Claude Duet acting as Subject Expert)

Checked every factual claim on the six book pages against the book files.
- Big Love: the seven animals (penguin, kangaroo, elephant, sea otter, orangutan, swan, polar bear) and the lift-the-flap ending match manuscript-v3.
- Jesus Welcomes the Children, both editions: the quote "Let the little children come to me" and Mark 10:13-16 match the build kit text.
- From Nazareth to the Manger: subtitles, the map in the Ages 4 to 6 edition and the sparrow match ages-4-6-final and kdp-metadata.
- I Stay Beside You: description matches the final text.
- Open: I Stay Beside You's series name is "B Loved Just Right" in the repo. It stays hidden until Faith confirms the public spelling.

Verdict: passed, one open question (series spelling).

## 2. Comms & Brand Lead (done by Claude Duet acting as Communications & Brand Lead)

- The approved AI line is on all 22 pages, word for word.
- No "Ltd" or "Inc", no awards, reviews, sales numbers, testimonials, stock counters or countdown timers.
- Site name reads "Acacia Lantern Publishing" in titles and sharing tags. "Acacia Lantern Books" appears only for Faith titles.
- Public copy went through the humanizer checklist in Phase 3.
- Finding: "Lantern" alone appears in the series name "Lantern Bible Stories" (four Faith pages) and in the coming-soon title "The Big Lantern Activity Book". Both are names already on the books, so the site shows them as they are. This is decision D-008, still open with Mr P. If he says no, the series line is one field in books.json.

Verdict: passed. Update 16 Dec: Mr P chose to keep both names (D-008), so nothing changes.

## 3. Chief Book Designer (done by Claude Duet acting as Chief Book Designer)

- Brand colours and the self-hosted Alegreya fonts are used throughout; licences in website/licences.md.
- Covers come from our own final files, in three sizes.
- Phone and desktop layouts checked in the screenshot tour (website/screenshots/).
- Accessibility check: 0 problems on every page. Lighthouse mobile: 100 for speed, accessibility and best practice.
- Finding: a blind design check in Phase 3 said the site looks unfinished without inside pages. D-020 asks Mr P for two spreads per book.

Verdict: passed for the preview; inside pages wanted before launch (D-020).

## 4. Chief Marketing Officer and Chief Finance Officer (done by Claude Duet acting as CMO and CFO)

- Launch scope matches D-019: 4 books, 6 editions, with 7 titles on the Coming soon shelf.
- Prices shown only where approved: Big Love e-book US$4.99 and paperback US$10.99, From Nazareth to the Manger e-books US$2.99. The three live KDP e-books show "not on sale in this shop yet" because their live KDP prices are not in the repo (D-018).
- Shilling amounts are labelled as a guide; customers pay in US dollars.
- KDP Select must be off for each e-book before it sells here (D-016).
- Costs to go live: domain about US$10 to US$11 a year; Payhip takes 5% of each sale plus processor fees; testing the checkout costs about US$1 to US$2 in fees. No spending has happened.

Verdict: passed, subject to D-016 and D-018.

## 5. Chief IT Officer (done by Claude Duet acting as Chief IT Officer)

- The site builds from one Python file with no outside packages. The live build stops if the checkout links, contact email, security email or Turnstile key are missing.
- Buy links can only point to payhip.com or Amazon over https.
- The group-price form runs as a separate Cloudflare Worker; 15 of 15 tests pass.
- GO-LIVE.md gives 10 steps with costs. CARE-PLAN.md and the skill draft "add a book to the website" are ready.
- Finding: the site needs a real email address before launch (D-021).

Verdict: passed.

## 6. Chief Security Officer (done by Claude Duet acting as Chief Security Officer)

- SECURITY-SIGNOFF.md: approved for the test-mode preview, with 8 conditions before launch.
- Re-checked today after the last changes: passive scan of the local preview 0 findings on 20 pages; secret scan clean; Worker tests 15 of 15.
- No keys, passwords or personal data in any file or commit.
- Nothing outside our own preview was scanned. OWASP ZAP could not be downloaded here, so it is step 9 of GO-LIVE.md, run against our own staging address.

Verdict: passed for the preview. Launch only after the 8 conditions.

## 7. HQ Head of Operations (done by Claude Duet acting as Head of Operations)

All six reviews passed with their open items listed. Nothing was bought, signed up for, accepted or published. Questions for Mr P are on the dashboard: D-008, D-015, D-016, D-018, D-020, D-021 (and D-009 for Big Love's title).

**READY FOR MR P**
