# Code review: bookshop website scripts

(done by Claude Duet acting as Chief Security Officer, 16 Dec 2026; co-signed by the Chief IT Officer)

| File | What it does | Network | Secrets | Writes | Verdict |
|---|---|---|---|---|---|
| website/site/build.py | Builds the static site from data/books.json and src/ | None | None | Only website/site/dist/ (deleted and rebuilt each time) | CLEARED. Run with python3 -I |
| website/site/preview.py | Local preview server with a mock form | Listens on 127.0.0.1 only | None | Nothing | CLEARED for local use only; never deployed |
| website/site/workers/quote/src/handler.js and index.js | Group-price form Worker | Calls Cloudflare's person-check service; sends one email through Cloudflare's binding to our own inbox | Reads TURNSTILE_SECRET from Cloudflare's secret store at run time; none in code | Nothing stored | CLEARED. 15 tamper tests pass (website/security/SECURITY-TESTS.md) |
| website/site/src/assets/js/site.js | Currency guide and shop filter in the browser | None | None | Nothing; no cookies or storage; currency kept only in the address | CLEARED |
| website/security/tests/passive_scan.py | Security scan | Refuses any host except 127.0.0.1 or localhost | None | Nothing | CLEARED |
