# "Made by people, not AI": what makes a site look template-made, and our checklist

(done by Claude Duet acting as Chief Book Designer, with the Communications & Brand Lead)

Status: research, 16 December 2026. This is about how the site looks and reads. It is not about hiding AI use: our approved line on AI stays on the About page (hq/policies/voice-and-messaging.md).

## What designers say the tells are (2025 to 2026)

| Tell | Source (read 16 Dec 2026) |
|---|---|
| Generic fonts (Inter, Roboto, Arial, system fonts; Space Grotesk again and again) | Anthropic, "Improving frontend design through Skills", 12 Nov 2025, [claude.com/blog](https://claude.com/blog/improving-frontend-design-through-skills) |
| Purple gradients on white | Same Anthropic article; "indigo-500" purple buttons and hero text, [dev.to/alanwest](https://dev.to/alanwest/why-every-ai-built-website-looks-the-same-blame-tailwinds-indigo-500-3h2p) |
| Rounded corners on everything, faint shadows, three-column icon feature grid | dev.to/alanwest (above) |
| Predictable, cookie-cutter layouts that could belong to any business | Anthropic (above): designs should feel "genuinely designed for the context" |
| Sector sameness: everyone in a sector borrows the same palette and hero; "AI is an averaging engine" | Vanessa Porter, Creative Bloq, 6 Jun 2026, [creativebloq.com](https://www.creativebloq.com/ai/everything-looks-the-same-now-what) |
| Unfinished template text, invented numbers, unsourced praise | Seen live on 16 Dec 2026 in our teardown: placeholder names on Barefoot Books, conflicting numbers on Text Book Centre and Bookshop.org, an unsourced "9.5 out of 10" on Cubitts (website/research/02-site-teardown.md) |
| Vague, swollen copy ("unlock a world of imagination", "seamless experience") | ChatGPT summary of UX-writing sources; matches our own humanizer skill rules. Treat as practice guidance, not science |

The handover also names: glassmorphism (frosted glass panels), glowing buttons, blob shapes, emoji used as icons, a centred hero with three icon cards beneath, and the same rounded card used for everything.

## How good sites avoid it

- Their own work is the decoration (Flying Eye, Ceramicah). No stock or generated "lifestyle" images.
- Real, specific facts in the copy (Cubitts names suppliers and production stages; Uganda Bookshop names its street, hours and delivery towns).
- A reference beyond other websites: Creative Bloq suggests books, print, architecture and older work. Ours is the printed picture book itself.

## Our checklist (every page must pass before review)

**Look**
- [ ] Fonts: Alegreya for text, Alegreya SC for headings and labels, self-hosted, licence recorded. No Inter, Roboto, Arial or system-font stacks as the visible face.
- [ ] Colours only from our brand: Paper #FBF6EC background, Ink #2F2A25 text, strokes #5B4636, glass #F6E9CC, flame #E2A13A, flame core #F8D27A. No purple or blue gradients, no gradients at all except a flame-light glow on the logo if the brand files already have it.
- [ ] No glassmorphism, blobs, glowing buttons, neon shadows, emoji icons.
- [ ] Home page is not "centred headline + three icon cards". It opens with real book covers and a plain line saying what we sell, for whom, from where.
- [ ] Cards only where they group a real thing (a book). Section layouts vary with the content: a shelf of covers, a two-column story block, a plain list for policies.
- [ ] Every image is ours: covers, spreads, logo files from hq/brand. No stock photos. No made-up scenes.
- [ ] Details that come from print: thin rules, small caps labels, page-like margins, a colophon-style footer.

**Words** (humanizer rules)
- [ ] Says what it is: "Picture books for children 0 to 14, made in Kampala" beats "Unlock a world of stories".
- [ ] No hype words (unlock, embark, seamless, curated experiences, empower, vibrant, magical journey). No "Oops!".
- [ ] No rule-of-three padding, no "not just X, but Y", no em-dash chains.
- [ ] Every claim true and checkable. No reviews, awards, sales numbers, testimonials, stock counters or countdown timers we do not have.
- [ ] Buttons say what happens: "Buy the e-book (USD 4.99)", "Ask for a school quote".
- [ ] Each book description is written for that book (from its approved kdp-metadata.md), never a shared template paragraph.

**States people actually hit**
- [ ] Empty cart, sold out, "coming soon", payment cancelled, payment failed, form error, form sent, 404: each has its own honest message.

**Proof**
- [ ] Blind check: a fresh ChatGPT chat and a separate Claude review see screenshots without being told who made them, and are asked "Does this look AI-generated or template-made? Point to anything." Results recorded in website/ai-log.md and fixed.
