# Design system (done by Claude Duet acting as Chief Book Designer, with the Communications & Brand Lead)

Phase 2. Built only from our own brand files in `hq/brand/` and the made-by-people checklist (research/03-made-by-people-checklist.md).

## Colour

| Token | Hex | Use |
|---|---|---|
| `--paper` | #FBF6EC | Page background |
| `--ink` | #2F2A25 | Body text, headings |
| `--stroke` | #5B4636 | Rules, borders, secondary text (check contrast per use) |
| `--glass` | #F6E9CC | Panels, the families/groups band, table stripes |
| `--flame` | #E2A13A | Accent only: underline on hover, focus ring outline, small marks. Never body text on paper. |
| `--flame-core` | #F8D27A | Highlight behind a price or a "new" label, with ink text |

Contrast to verify in Phase 3 with a tool (WCAG 2.2 AA): ink on paper, ink on glass, stroke on paper (for small text it must reach 4.5:1), ink on flame-core. Buttons are ink background with paper text, or paper with an ink border. No gradients anywhere.

## Type

- Body and headings: **Alegreya** (SIL Open Font License 1.1, commercial web use allowed). Self-hosted WOFF2, no Google Fonts request, so no third-party call and a strict font-src in the CSP.
- Small caps labels (imprint names, "Ages 2-3"): **Alegreya SC** 500, letter-spacing 0.08em, as the brand guide sets.
- Scale (phone / wide): body 18/19px, line height 1.55; h1 34/48px; h2 26/32px; h3 21/24px; small 15px. Measure kept to about 65 characters.
- Licences recorded in `website/licences.md` in Phase 3.

## Logos

- Header: group horizontal logo at 200px or more; on screens under 380px, the mark alone at 40px with the name in text beside it.
- Company pages: that company's horizontal logo from `hq/brand/companies/<slug>/`.
- Never recoloured, stretched, redrawn or put on a busy background. SVG used directly.

## Layout and parts

- Spacing steps: 4, 8, 12, 16, 24, 32, 48, 72px. Content width 1120px max.
- Corners: 2px on buttons and inputs, 0 on covers and panels. Covers get a 1px stroke-colour border and a soft paper shadow only, so they read as printed objects.
- Book lists are rows on phones and a grid of covers on wide screens. Not one rounded card style everywhere.
- Icons: none at launch except a few drawn line icons (search, menu, close) made by us as inline SVG, recorded in licences.md. No emoji icons, no icon font.
- Decoration: line drawings from our own book art and the lantern mark, used small and sparingly.
- Motion: none beyond a 150ms colour change on hover. Respect `prefers-reduced-motion`.

## Forms

Native inputs with visible labels above, 48px tall touch targets, error text in words under the field (not colour alone), focus ring 3px flame outline with 2px offset.

## Words

House voice from `hq/policies/voice-and-messaging.md`. Every public line passes the humanizer skill and the Comms Lead. Never "Lantern" alone, no "Ltd", Acacia Lantern Books only for the Faith imprint.

## Not used, on purpose

Purple-blue gradients, glassmorphism, blobs, glowing buttons, centred hero with three icon cards, emoji icons, system fonts, stock photos, carousels that move by themselves, fake stock or countdown labels, review stars.
