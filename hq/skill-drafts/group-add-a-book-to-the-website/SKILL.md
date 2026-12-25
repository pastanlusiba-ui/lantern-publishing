---
name: group-add-a-book-to-the-website
description: Use when a title has passed G7 (or is live on KDP) and a company wants it shown or sold on the Acacia Lantern Publishing bookshop website.
---
owner: hq-chief-it-officer
level: group
version: 0.2 (draft; shop links added 26 Dec 2026 by Claude acting as Chief IT Officer)
last_tested: 2026-12-16, dry run with I Stay Beside You (already in the site data)
status: draft. The People & Skills Lead and the Chief Security Officer clear it before it spreads.

# Before you start
- The title must be approved at G7, or already live on KDP. Never add a title before that, except to the Coming soon list (title and company only).
- Prices come from the title's approved kdp-metadata.md or a CFO decision. Never invent a price, a review, a stock number or an award.
- Mr P adds the Payhip product himself. You never sign in to Payhip, Cloudflare or KDP.

# Steps
1. Open website/site/data/books.json. Copy an existing book of the same company as a starting point.
2. Fill in: slug (lowercase words with hyphens), title and subtitle exactly as on the cover, company, series (leave empty if the public spelling is not confirmed), age and age_label, pages, language, bible (Faith titles only), status (live_on_kdp or approved) and sort (position in the shop).
3. Description: two short paragraphs written from the book's own text or its approved kdp-metadata.md. Check every fact against the manuscript (number of animals, Bible passage, what the back matter holds). Run the humanizer checklist: no "vibrant", "journey", "unlock", no em dashes, no false ranges.
4. how_made: the title's AI record says how it was made. Use the approved wording ("The words and pictures were created with AI tools, then read, checked and approved by our team.") or what the Comms & Brand Lead approves for this title. Never claim "handmade" or "100% human".
5. Cover: export the final front cover as a 2560 px JPG into a work folder, then make 360, 720 and 1080 px WebP files and one 1200x630 JPG for sharing, named <cover>-<size>.webp and <cover>-og.jpg, in website/site/src/assets/covers/, and put the same <cover> name in the book's cover field. Write cover_alt from the book's own image description.
6. Editions: one entry per format (ebook, paperback) with label and detail. price_usd from the approved source; price_gbp and price_eur only from approved KDP prices. Leave price_usd null if not approved: the page then says the book is not on sale in this shop yet.
7. checkout_url (inside each edition): leave empty until Mr P sends the Payhip link. amazon_id: the 10-character code after /dp/ in the book's Amazon address, for the Kindle e-book and the paperback; the site opens the right country's store from it. stores: links at other shops, using the names in data/stores.json. The build refuses any other site.
8. KDP Select: confirm with Mr P that it is off for this e-book before a Payhip link or any other e-book shop goes in. If it is on, set kdp_select true.
9. Build and test: `python3 -I website/site/build.py`, then `python3 website/site/preview.py 8080`, open the new book page on a phone-width window, and run the accessibility check and the passive security scan (website/security/tests/passive_scan.py).
10. Remove the title from the coming_soon list if it was there.
11. Commit on a branch with a message naming the title. A reviewer (Comms & Brand Lead for words, Chief Book Designer for the cover) checks the page before merge.

# Checklist
- [ ] Title is G7-approved or live on KDP
- [ ] Every fact in the description found in the book
- [ ] Prices from an approved source, or left empty
- [ ] AI wording approved; approved public AI line untouched in the footer
- [ ] Cover alt text written; three WebP sizes and one share image
- [ ] Build passes; 0 accessibility errors; passive scan 0 findings
- [ ] No passwords, keys or personal data in any file
