# Lumen Studio

The website of a three-person brand and product design studio in Portland: home, a work index, six case studies, studio, services and contact. It is a Webflow-ready build: hand-written HTML, CSS and JS that follows Finsweet Client-First, with a 1:1 rebuild blueprint and a CMS import file.

![The dot drops and bounces off "Brands" and "people", the work grid's aperture hover, then clicking through the six identity systems](docs/scroll.gif)

**Case study (54 s)** · click the frame to play

[![Lumen Studio case study video, 54 seconds](docs/case-study-poster.jpg)](https://isaiahbjork.github.io/lumen-studio/case-study.mp4)

**Live site:** https://isaiahbjork.github.io/lumen-studio/

## What's inside

- **The dot.** On load, a vermilion dot drops in from the top left with gravity. It bounces off "Brands", then "people", and lands as the full stop of "remember". Each bounce kicks the next word up into place. Reduced motion shows the finished heading.
- **Six systems, one dot.** You can drag the dot along a line, click a stop or use the keyboard slider. Each stop prints that client's identity board through a circular iris.
- **An aperture on hover.** Hovering a work card opens a circle that shows the project's identity system under its photo. On the work index, a sticky image follows the row in view.
- **Case studies with their own modules.** These include a ferry route picker (sign, pass and timetable), a skincare label switcher with its dieline, a radio-station poster generator with a six-poster wall, a pricing range calculator, and real client screens in a scroll frame.
- **Photography that carries the identities.** The studio's own artwork (sign faces, pictograms, jar labels, a billboard, a phone screen) is warped into the photos by `tools/composite.py`.
- Dot page transitions, view transitions, a custom 404 and a live booking month.

## Screens

| Desktop | |
|---|---|
| ![Hero](docs/screens/desktop-1.jpg) | ![Work index](docs/screens/desktop-2.jpg) |
| ![Six systems, one dot](docs/screens/desktop-3.jpg) | ![Case study](docs/screens/desktop-4.jpg) |

| Mobile | | | |
|---|---|---|---|
| ![Hero](docs/screens/mobile-1.jpg) | ![Selected work](docs/screens/mobile-2.jpg) | ![Systems](docs/screens/mobile-3.jpg) | ![Case study](docs/screens/mobile-4.jpg) |

## Stack

Static HTML, one CSS file (`site/css/lumen.css`) and one vanilla JS file (`site/js/lumen.js`), with no framework and no runtime dependencies. The authoring tools are Python (Pillow) and Node for rendering the client screens.

## How it's built

- **Content is data.** `tools/content.py` holds every word. `tools/build.py` generates the pages, the sitemap and `cms/work-collection.csv` from it, so copy changes never touch markup by hand.
- **Client-First structure.** The nesting is `section_*` › `padding-global` › `container-large` › `component_element`, on Webflow's 991 / 767 / 479 breakpoints. [docs/webflow-port.md](docs/webflow-port.md) is the Designer rebuild: variables, classes, components, interactions (native vs. a small embed), the CMS collection and per-page QA. `cms/work-collection.csv` imports the six case studies with every field.
- **Outlined type for the brand work.** `tools/marks.py` builds the six identity boards as SVG with type outlined from OFL fonts, so they render identically everywhere and need no web fonts. `tools/logo.py` outlines the wordmark.
- **Responsive images.** `tools/photos.py` turns the source photos into WebP at 640 to 2048 px plus 1600 px JPEG for upload. Photos ship with `srcset` and `sizes`, and every `<img>` carries its real width and height.
- **One typeface.** Inter Tight is self-hosted as a variable font. A 12-column grid with hairline rules does the structure: no cards, no shadows.

## Performance

Lighthouse 12.8, mobile, on the live home page (measured 2026-12-06, median of three runs):

| Performance | Accessibility | Best practices | SEO | LCP | TBT | CLS |
|---|---|---|---|---|---|---|
| 100 | 100 | 100 | 100 | 1.3 s | 0 ms | 0 |

## Run locally

```bash
python3 -m http.server -d site 8080   # open http://localhost:8080/
python3 tools/build.py                # regenerate pages, sitemap and the CMS CSV after editing tools/content.py
```

There is no build step. `tools/deploy.sh` publishes `site/` to `gh-pages`. The image tools (`logo.py`, `marks.py`, `composite.py`) need Inter Tight (SIL OFL): set `INTER_TIGHT_TTF` to the variable TTF.

## Credits

The project, studio and team photos were generated for this site with Google Flow, and the team portraits are not real people. The Pellham & Ross building photos come from Unsplash. All fonts are SIL OFL. The details are in [CREDITS.md](CREDITS.md).

Designed and built by [Isaiah Bjorklund](https://isaiahbjork.com).
