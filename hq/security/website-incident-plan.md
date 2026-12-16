# Incident plan: bookshop website

(done by Claude Duet acting as Chief Security Officer, 16 Dec 2026)

Use this when something looks wrong with the shop. Write each incident in hq/security/incidents/YYYY-MM-DD-<name>.md and tell Mr P the same day.

## If the site shows something we did not put there

1. Mr P (or anyone with Cloudflare access) rolls back to the last good deploy: Cloudflare, Workers & Pages, the project, Deployments, the last good one, Rollback.
2. Check GitHub for changes nobody approved; if found, change the GitHub password, check two-step sign-in and remove unknown access tokens.
3. Check that every Buy link still opens our own Payhip store.

## If a Buy link sends people somewhere else

1. Take the site down to a holding page (roll back, or turn off the Pages project's custom domain).
2. Check Payhip for changed payout details. Contact Payhip and Flutterwave support.
3. Warn recent buyers by email only after Mr P approves the wording.

## If an account may be taken over (registrar, Cloudflare, Payhip, Flutterwave, email, GitHub)

1. From a clean device, change the password and sign out all other sessions.
2. Check two-step sign-in is still on and the recovery email and phone are ours.
3. Check payout and bank details in Payhip and Flutterwave have not changed. A change we did not make is treated as fraud: contact the provider at once.
4. In Cloudflare, check DNS records, the registrar lock and new API tokens.

## If the group-price form is flooded with spam

1. Tighten the Cloudflare rate-limiting rule, or switch the Worker route off for a day.
2. Do not reply to spam messages and do not open links in them.

## If e-book files appear on a pirate site

1. Note the address and take a screenshot (no personal data in it).
2. Send a takedown notice through the site's own form. Mr P approves and sends it.

## If someone reports a security problem (security.txt)

1. Thank them within 3 working days.
2. Do not test their claim on any system that is not ours.
3. Fix, then tell them it is fixed. No payment or "bounty" is promised.

## After every incident

Write what happened, what we changed, and one lesson in hq/lessons/chief-security-officer.md.
