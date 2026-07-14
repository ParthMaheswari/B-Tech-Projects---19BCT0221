# One Year of Engineering Chaos 🚀
### July 2025 → July 2026 — A Cinematic Engineering Retrospective

A 19-slide, Reveal.js-powered keynote deck built in the style of an Apple WWDC / Google I/O /
Stripe Sessions / Netflix engineering talk — cinematic HD photography, glassmorphism cards,
animated counters, a live matrix-rain background, a GitHub-style P1 heatmap, meme cards for
every month, and a confetti finale.

## View it

The deck is 100% static (no build step). Just serve the folder and open it in a browser:

```bash
cd engineering-chaos-keynote
python3 -m http.server 8080
# then open http://localhost:8080/index.html
```

> Opening `index.html` directly via `file://` also works in most browsers, but a local server
> is recommended so the `<canvas>` background animations and fonts load reliably.

## Controls

| Key | Action |
|---|---|
| `→` / `Space` / click right arrow | Next slide |
| `←` | Previous slide |
| `F` | Fullscreen (recommended for presenting) |
| `S` | Speaker notes window |
| `Esc` / `O` | Slide overview grid |

## Structure

- **Slide 1** — Epic cover with animated hero counters
- **Slide 2** — "Master Scroll of Truth" dashboard (tickets, P1 days, domains)
- **Slide 3** — Horizontal timeline across all 13 months with a live matrix-rain canvas
  background and a GitHub-contribution-style P1 fire-day heatmap
- **Slides 4–16** — One cinematic slide per month (Jul 2025 → Jul 2026), each with its own
  HD background, ticket/P1 stats, delivery cards, a meme card, and a caption
- **Slide 17** — Engineering Impact infographic
- **Slide 18** — Lessons Learned (the funny, hard-earned kind)
- **Slide 19** — Thank You, with a canvas confetti burst

## Tech

- [Reveal.js](https://revealjs.com/) 5.x (vendored locally under `vendor/reveal`, no CDN
  dependency for the core deck)
- Hand-written cinematic theme in `css/theme.css` (glassmorphism, gradients-as-overlays only
  on top of real photography, animated fragments)
- `js/main.js` — animated counters, canvas matrix-rain, canvas confetti, auto slide numbering
- All background photography is real, royalty-free HD photography (Unsplash), downloaded
  into `assets/img/`
- All meme templates are widely-circulated, classic meme templates (This Is Fine, Drake,
  Gru's Plan, Distracted Boyfriend, Success Kid, Surprised Pikachu, etc.), downloaded into
  `assets/memes/` and captioned with original developer-humor captions for this deck
- Icons are [Lucide](https://lucide.dev/) SVGs, self-hosted under `assets/icons/` and
  recolored at runtime via CSS `mask-image` (so any accent color can be applied without
  re-exporting assets)
- Fonts: Inter, Poppins, and JetBrains Mono via Google Fonts

## Regenerating screenshots / QA

```bash
npm install         # installs Playwright (dev-only, for local QA screenshots)
python3 -m http.server 8080 &
node scripts/screenshot.js   # writes shots/slide-01.png ... slide-19.png
```

`node_modules/` and `shots/` are git-ignored — they're local tooling artifacts, not part of
the deliverable.
