# Licences for everything on the website (done by Claude Duet acting as Chief Book Designer)

Every font, icon, image and piece of code on the site, with its licence. Checked 2026-12-16.

| Item | Where it comes from | Licence | Commercial web use | Notes |
|---|---|---|---|---|
| Alegreya (400, 400 italic, 700) | npm package @fontsource/alegreya 5.3.1, from The Alegreya Project | SIL Open Font License 1.1 | Yes | Self-hosted WOFF2; licence text in site/src/assets/fonts/OFL.txt |
| Alegreya SC (500) | npm package @fontsource/alegreya-sc, same project | SIL Open Font License 1.1 | Yes | Self-hosted |
| Logos (group mark, group horizontal, Faith, Little Ones) | Our own files in hq/brand/ | Ours | Yes | Used as supplied, not redrawn |
| Book covers | Our own covers (Drive, Kindle 2560 px JPG), resized to WebP and JPG | Ours | Yes | Text and art made with AI tools and approved by Mr P (each title's ai-log.md); see "AI-made art" below |
| Icons | None at launch | n/a | n/a | No icon font, no emoji |
| Site code (build.py, preview.py, site.css, site.js, workers/quote) | Written for us | Ours | Yes | No third-party libraries in the live site |
| Cloudflare Turnstile script | challenges.cloudflare.com, quote page only (live site) | Cloudflare terms, accepted by Mr P with the Cloudflare account | Yes | Not loaded in the preview |

## Tools used only to build or test (not shipped)

| Tool | Licence | Use |
|---|---|---|
| Pillow | MIT-CMU (HPND) | Resizing covers |
| @sparticuz/chromium + playwright-core | MIT / Apache-2.0 | Screenshots and tests of our own local preview |

## AI-made art

The covers and pages of our current titles were made with AI image tools. Under our policy (hq/policies/voice-and-messaging.md) we make no claim about copyright in AI-made parts until Mr P decides (ai-and-rights.md). The site therefore carries no "all rights reserved" claim on the art.
