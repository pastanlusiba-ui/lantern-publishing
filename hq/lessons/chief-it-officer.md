# Lessons: HQ Chief IT Officer

## 2026-12-12 Co-sign of CSO review: ArtCraft apps, Poppler, Ghostscript
- Worked: Checked the CSO conditions against the evidence file line by line from the IT side (install source, pinning, updates, storage, automation). Co-signed with short IT conditions added to the review file, rather than rewriting the CSO's conditions.
- Returned / went wrong: The CSO conditions had storage gaps. Condition 4 said outside files are "saved into the repo", which would put licensed music and footage in git. Masters had no set home (repo or Drive). The headless CLI was not pinned separately. MCP set-up had no owner. "No shared folders" could be read as banning Drive.
- Next time: For any creative app review, always settle (1) where large binaries live (Drive masters folder plus a `masters.md` manifest in the repo), (2) pinning of every separate component (app, CLI, launcher, plug-ins), (3) who runs updates, (4) who registers MCP servers and how they are bound. Follow-up open: add `work/` and large-binary file types to `.gitignore` before the first ArtCraft use. This was out of scope today because only three files could be edited.

## 2026-12-13 Finalise CIO responsibilities (first-book sprint)
- Worked: Built the responsibilities from tonight's real blockers (company scripts awaiting review, Mac-only A06 build, blocked autocomplete, agents unable to start agents) rather than generic duties.
- Returned / went wrong: Company scripts were written before any IT/CSO review route existed in the IT Expert template; decodable_check.py is still unreviewed.
- Next time: Keep an environment list (container vs Mr P's Mac vs blocked services) up to date, and review company scripts with the CSO as soon as their Head of Operations submits them.

## 2026-12-16 Bookshop website, Phase 1 platforms and payments
- Worked: checking each provider's own help pages (not blogs) settled Uganda eligibility quickly: Stripe, Paystack, Lemon Squeezy, Paddle out; Flutterwave, Pesapal, DPO Pay, Payhip-via-Flutterwave in.
- Returned / went wrong: ChatGPT favoured WooCommerce; rejected on attack-surface grounds. Fee figures disagree across sources (Flutterwave 1.4% to 4.8%), so we budget the high end.
- Next time: ask every gateway for fees in writing before the decision pack, not after.

## 2026-12-16 Bookshop website, Phase 2 (done by Claude Duet acting as Chief IT Officer)
- Domain lookups: the container has no DNS and the proxy blocks rdap.org, but Verisign's own RDAP works through WebFetch for .com. Always run a control lookup on a known domain so a "not found" means something.
- Showing local-currency prices while the checkout charges USD can mislead; label them "about" and name the charged currency next to the Buy button until the processor confirms local-currency charging.

## 2026-12-16 Bookshop website, Phases 3 to 5 (done by Claude Duet acting as Chief IT Officer)
- Check what a hosting feature can bind before designing around it: Cloudflare Pages Functions cannot send email, so the form had to become a separate Worker.
- Make the live build refuse to run while a launch value is missing (checkout links, emails, keys). It turns the go-live checklist into something the computer enforces.
- Payhip has no test mode. Plan a 100% coupon test plus one small real payment that is refunded, and put its cost in the go-live list.

## 2026-12-26 Bookshop website, "where to buy" (done by Claude acting as Chief IT Officer)
- Worked: guessing the country from the browser's time zone needs no server, cookie or tracking, and the buyer can correct it.
- Went wrong: one bad edit broke site.js and left the page usable but on default links. Run `node --check` on the script before the browser tests.
- Next time: check a store's AI-content rule before its fees. It ruled out Draft2Digital and put Kobo in doubt faster than anything else.
