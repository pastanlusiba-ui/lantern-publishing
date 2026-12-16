# Bookshop website care plan

(done by Claude Duet acting as Chief IT Officer, 16 December 2026)

This is how the site stays safe, correct and cheap once it is live. Nothing here starts until Mr P has done the go-live steps in GO-LIVE.md.

## Who looks after what

| Job | Owner | How often |
|---|---|---|
| Add a new book or change a price | Chief IT Officer, using hq/skill-drafts/group-add-a-book-to-the-website | When a title passes G7 or a price changes |
| Check every Buy link opens the right Payhip or Amazon page | Chief IT Officer | First Monday of each month |
| Check the approved AI line is on every page, word for word | Comms & Brand Lead | Each time the site changes |
| Read new group-price requests and reply within two working days | Head of Operations | Daily on working days |
| Check Payhip sales against Payhip payouts | CFO | Monthly |
| Review security headers, the form Worker and the access register | Chief Security Officer | Every three months, and after any incident |
| Renew the domain (auto-renew on) | Mr P | Yearly, Cloudflare emails first |

## Monthly check (about 30 minutes)

1. Open the live home page, the shop, two book pages and the group-price page on a phone.
2. Press each Buy button and stop on the Payhip or Amazon page. Do not pay.
3. Send one test group-price request using a team address, and check it arrives.
4. Run the accessibility check and the passive scan against the preview build (never against other people's sites).
5. Look at Payhip's sales list for refunds or disputes, and tell the CFO.
6. Write one line in website/testing/care-log.md: date, who, what was found.

## Every three months (Chief Security Officer)

- Re-check the security headers with securityheaders.com and Mozilla Observatory on our own domain only.
- Confirm only Mr P and named staff hold Cloudflare and Payhip access (hq/security/access-register.md).
- Confirm the Turnstile secret and Payhip settings have not changed, and that 2-step sign-in is still on for every account.
- Re-read hq/security/website-incident-plan.md and update any names or numbers.

## When something breaks

Follow hq/security/website-incident-plan.md. In short: if a Buy link points somewhere wrong, or the site shows text we did not write, Mr P rolls the site back in Cloudflare to the last good deployment (Workers & Pages, the project, Deployments), or removes the custom domain to take it offline, and the Chief Security Officer starts the incident log.

## Running cost

Free on Cloudflare's free plan for this size of site. The only fixed cost is the domain, about US$10 to US$11 a year. Payhip takes 5% of each sale on its free plan, plus the payment processor's fee. See GO-LIVE.md for the sources and dates of these prices.
