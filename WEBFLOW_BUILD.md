# Lumen Studio: Webflow build blueprint

This is a **Webflow-ready build**: a hand-built static site whose markup and class names follow Finsweet
**Client-First**, plus this 1:1 blueprint for recreating it in the Webflow Designer. There is no Webflow project
for it yet. The live reference is https://isaiahbjork.github.io/lumen-studio/.

Every class in the HTML is a class you create in Webflow, and its values are in `site/css/lumen.css` under the same
name. Keep that file open in a second tab while you build.

| What | Where |
|---|---|
| Logo (dark / white), favicon | `site/images/lumen-logo.svg`, `lumen-logo-white.svg`, `favicon.svg` (PNG: `assets/`) |
| Photos (6 projects, studio, team) | `site/images/*.jpg` (1600 px, for upload) and `*-<width>.webp` (what the live site serves) |
| Font | Inter Tight (Google Fonts, OFL), variable 400–800. The live site self-hosts `site/fonts/inter-tight.woff2` |
| CMS import | `cms/work-collection.csv` (6 items, every field, image URLs on the live site) |
| Copy | `tools/content.py` holds every word |
| Styles | `site/css/lumen.css` (ordered: variables → tags → globals → components → sections → interactions → breakpoints) |
| Behaviour | `site/js/lumen.js`, numbered blocks 1–8. §6 says which are native Interactions and which need a small embed |

---

## 0. Plan

The free Starter plan allows 2 static pages plus CMS template pages. Two ways to lay it out:

- **Starter (free):** Home (hero, Selected work, Studio, Services, On the desk, Quote) + Contact + the **Work** CMS
  template. Nav links become anchors (`#work`, `#studio`, `#services`).
- **Basic / CMS plan:** all five static pages exactly as in `site/*.html`: Home, Work (index), Studio, Services, Contact.

The hero bounce (§6, #1) and the cursor label (#4) are custom code. Page-level custom code needs a paid site plan;
on Starter, keep the hero's native fallback (words rise, dot fades in) described in §6.

## 1. Project setup

1. Blank site, name `Lumen Studio`.
2. Site settings → Fonts: Google Font **Inter Tight**, weights 400, 500, 600, 700.
3. Favicon: `site/images/favicon.svg` (or a 256 px PNG from `assets/`).
4. Assets panel: upload `site/images/*.jpg` and the two logos. Webflow makes its own responsive WebP sizes.
5. Breakpoints: defaults. The CSS uses Webflow's 991 / 767 / 479.

## 2. Variables

| Variable | Value | Use |
|---|---|---|
| `ink` | `#121211` | text, rules, footer background |
| `paper` | `#F4F2EE` | page background (warm off-white) |
| `paper-2` | `#EBE8E2` | image placeholders |
| `line` | `rgba(18,18,17,.16)` | hairline rules |
| `muted` | `#5E5C57` | secondary text (6:1 on `paper`) |
| `accent` | `#FF4A1C` | the dot: logo, hero full stop, CTA bullet, cursor, index marker. Nothing else |
| `gutter` | `clamp(1.25rem, 2.6vw, 2.5rem)` | column gap and page padding |

## 3. Tag styles

- **Body**: Inter Tight 400, 17 px, line-height 1.5, letter-spacing −0.005 em, color `ink`, background `paper`.
  Mobile: 16 px.
- **All H1–H4**: weight 600, letter-spacing −0.03 em, line-height 1.05, margin 0.
- **All paragraphs, figures, blockquotes, lists**: margin 0, padding 0.
- **All links**: inherit color, no underline. **All images**: block, max-width 100 %.

## 4. Global classes

- `page-wrapper` (overflow: clip) › `main-wrapper`.
- `padding-global`: left/right `gutter`.
- `container-large`: max-width 100 rem, centred.
- `padding-section-large` clamp(6, 12 vw, 11) rem top/bottom; `padding-section-medium` clamp(4.5, 8 vw, 8) rem;
  `padding-section-small` clamp(2.5, 4 vw, 4) rem.
- `text-color-secondary` (`muted`), `text-color-accent` (`accent`).
- `text-link`: inline-flex, gap .5 rem, weight 500. Underline is a 1 px background-image that grows from 0 to 100 %
  width on hover (500 ms, `cubic-bezier(.2,.75,.15,1)`). Holds an `icon-arrow` (20 × 20 SVG, 1.5 px stroke) that
  moves 0.25 em right on hover.
- `button`: inline-flex, padding 1.05 / 1.5 rem, bg `ink`, text `paper`, weight 500, **radius 0**. Hover bg `accent`.
- **The grid.** Almost every section is a 12-column grid (`grid-template-columns: repeat(12, 1fr)`, column gap
  `gutter`). In Webflow, make a Grid with 12 columns and place children by column span as listed below.

### Section head (component: `Section head`, props: number, label, right slot)
```
section-head_component      12-col grid, border-top 1px ink, padding-top 1rem, margin-bottom clamp(2.5rem,5vw,4.5rem), 15px
  h2.section-head_label     cols 1–6, weight 500   → span.section-head_num "(01)" in muted + label text
  div.section-head_right    cols 7–12, justify end → a text-link or a muted note
```
This replaces the old eyebrow + italic-serif headline pattern. One rule, one numbered label, then the content.

## 5. Shared components

### Navbar (native Navbar element)
```
navbar_component           sticky top 0, z 50, bg rgba(244,242,238,.88), backdrop blur 14px saturate 1.4,
                           border-bottom 1px transparent → `line` once scrolled (class is-scrolled, §6 #2)
  padding-global > container-large > navbar_container   12-col grid, height 4.75rem (mobile 4rem)
    navbar_logo-link  cols 1–3  → img navbar_logo (lumen-logo.svg, 100 px wide)
    navbar_tagline    cols 4–7  "Brand, product & Webflow studio / Portland, Oregon", 14px muted (hidden ≤991)
    navbar_menu       cols 8–12, justify end, gap 2rem, 15px weight 500
      navbar_link ×3  Work · Studio · Services — 1px underline scales in from the left on hover; w--current keeps it
      navbar_link is-cta  "Start a project" with an 8px accent dot before it
    navbar_menu-button  (≤767) two 1.5px lines that rotate into an X
```
Mobile menu (≤767): `navbar_menu` becomes a fixed full-height sheet below the bar, bg `paper`, links at 2.6 rem
weight 600 with hairlines between them. It fades/slides 8 px in.

### Footer
```
footer_component           bg ink, text paper, padding clamp(5rem,9vw,8rem) 0 1.75rem
  footer_cta
    footer_label           "Have something to launch?"  (#A3A19B, 14px)
    a.footer_email         "hello@lumenstudio" + span.text-color-accent "." + "co"
                           clamp(2.2rem, 7.4vw, 8.25rem), weight 700, ls −0.045em (mobile 9.1vw), 2px underline grows on hover
  footer_grid              4 cols (mobile 2), border-top 1px #34332F, 15px
    Studio address | Portland time (span data-clock, §6 #7) | Pages | Say hello (email)
  footer_bottom            "© 2026 Lumen Studio" · "Set in Inter Tight"
  On Contact, footer_cta gets the combo is-hidden (the page already leads with the email).
```

### Cursor (custom code, §6 #4)
`cursor` is a fixed 84 px accent circle. It follows the pointer as a 10 px dot (scale .12, the same dot as the logo and the hero)
and grows to full size with `cursor_label` ("View" / "Next") over any element with `data-cursor`. Desktop pointer only.

## 6. Interactions

| # | Name | Native or code | Build |
|---|---|---|---|
| 1 | **Hero dot bounce** | Embed (code) | `lumen.js` block 1. The dot drops from the top-left with gravity, lands on the "s" of *Brands* (which dips 0.05 em), bounces onto the last "e" of *people*, then drops into the full-stop slot after *remember*, with squash on contact and stretch in flight. *Brands* rises to meet the first drop; each bounce kicks the next word up. Paste the script into Page settings → Before `</body>` (paid plan). Reduced motion: no flight, everything shown at once. |
| 1b | Hero fallback (Starter) | Native | Page load → `home-hero_word`: Move Y 135 % → 0, 620 ms, ease out, stagger 450 ms. Then `home-hero_dot` opacity 0 → 1 at 1.6 s, and `home-hero_meta` opacity 0 → 1 + Y 12 px → 0. |
| 2 | Nav hairline | Native | Page scroll → `navbar_component`: at 1 % scroll, border-bottom color `line`. |
| 3 | Scroll reveal | Native | Scroll into view (offset 6 %) → every element marked `data-reveal` in the HTML: opacity 0 → 1, Move Y 28 px → 0, 1000 ms, ease `cubic-bezier(.2,.75,.15,1)`. Work cards also scale `work-card_image` 1.12 → 1 over 1600 ms. Play once. |
| 4 | Cursor label | Embed (code) | `lumen.js` block 4. Without it, Webflow's default cursor is fine. |
| 5 | Index preview | Native (approx.) or embed | `lumen.js` block 5. Hover a `index-row_component`: the row brightens, the others fade to 32 %, and a 4:3 preview follows the pointer. Native: Mouse move over element → move `index-preview`. |
| 6 | Work filter | Native | Use a **Tabs** element: All / Brand / Product / Web as `work-filter_button` (combo `is-active`); each pane holds the same Collection List filtered by Category. |
| 7 | Portland clock | Embed (code) | `lumen.js` block 7 (Intl.DateTimeFormat, America/Los_Angeles). |
| 8 | FAQ | Native | Click `faq_question`: `faq_answer` height 0 → auto 550 ms, `faq_icon` rotate 45°. Second click reverses. |
| 9 | Hover states | Native | `work-card_image` scale 1.045 over 1400 ms; `index-row_title` move X 0.42 em while a 0.2 em accent dot scales in before it; `team_image` grayscale 100 % → 0. |

Respect reduced motion: tick it on every interaction. The CSS does the same with `prefers-reduced-motion`.

## 7. CMS: "Work" collection

Create the fields first (names must match the CSV headers), then Collection → Import → `cms/work-collection.csv`.

| Field | Type | Notes |
|---|---|---|
| Name, Slug | default | |
| Category | Option: Brand, Product, Web | drives the Tabs filter |
| Services, Year, Client, Summary, Team | Plain text | |
| Challenge, Approach, Outcome | Rich text | |
| Result 1–3 Number / Label | Plain text × 6 | |
| Quote, Quote Author | Plain text | Author is "Name, Role" |
| Cover Image, Image 2, Image 3 | Image | Image 3 is empty for Pellham & Ross and Outset |
| Identity Panel | Image | the SVG from `site/images/marks/` (made by `tools/marks.py`, all type outlined) |
| Mark Caption | Plain text | |
| Flip Figures | Switch | on for items 2, 4, 6: add the `is-flipped` combo with conditional classes |
| Caption 1–3 | Plain text | the "Fig. 0n" captions |
| Palette | Plain text | "Name #HEX; Name #HEX" (render as 4 swatches; see below) |
| Type Note, Tone | Plain text | Tone is a hex used as the image placeholder color |
| Featured | Switch | |
| Sort Order | Number | 1–6 |

Swatches: Webflow can't split a text field, so add four optional **Color** fields (`Swatch 1–4`) plus four plain-text
names if you want true swatches; bind each `system_chip` background to a Color field and hide empty ones with
conditional visibility.

### Home › Selected work (`section_home-work`, id `work`)
```
section-head (01, "Selected work", text-link "Full index (06)")
Collection List  work-grid_list  — 12-col grid, row gap clamp(4rem,8vw,8.5rem); Featured = on, sort Sort Order
  work-card_component (Link Block → template page)        placement by item order (use nth-child combos:
     1 is-full  cols 1–12, image 16:8                       Webflow: set each child's grid area in the
     2 is-left  cols 1–7, 4:5      3 is-right cols 9–12, 4:5, align end    Collection Item's
     4 is-left-small cols 1–5, 4:5, margin-top 9rem   5 is-right-wide cols 6–12, 4:3   nth-child settings)
     6 is-inset cols 3–12, 16:9
    work-card_image-wrapper (overflow hidden, bg Tone) > work-card_image ← Cover Image (object-fit cover)
    work-card_caption  grid 2.5rem auto 1fr auto: num (01) · title ← Name · meta ← Services (muted) · year
```
Mobile: every card spans the full width at 4:3, and the services line is hidden.

### Work index page (`work.html`) — or a second Collection List on Home on Starter
```
page-header_component: h1.page-header_title "Index" (clamp(4rem,13vw,13.5rem), 700, ls −0.048em, lh .84)
page-header_bottom (border-top line): lede cols 1–5 · work-filter_list cols 7–12
index-row_head (No. / Project / Services / Type / Year, 13px muted)
Collection List index-row_list → index-row_component (Link Block, 12-col grid, border-top line)
  index-row_num col 1 · index-row_thumb col 2 (4:3 Cover Image) · index-row_title cols 3–7 (clamp(2rem,4.4vw,4.25rem), 600)
  index-row_meta cols 8–9 · index-row_cat cols 10–11 · index-row_year col 12
```
Mobile: number · title · year on one line, the thumbnail full width under it (16:10).

### Work template (case study)
```
section_case-hero
  case-hero_back  text-link "← Index"
  case-hero_grid: h1.case-hero_title ← Name (cols 1–8, clamp(3.5rem,10vw,10.5rem)) · p.case-hero_summary ← Summary (cols 9–12)
  dl.case-hero_meta (4 cols, border-top): Client · Services · Year · Team
section_case-cover  figure.case-cover_figure (full bleed, 16:9) ← Cover Image + figcaption "Fig. 01 — " + Caption 1
section_case-brief  case-text_component: label "The brief" cols 1–3 · case-text_body is-large ← Challenge (cols 4–12, clamp(1.5rem,2.7vw,2.6rem), 500)
section_case-mark   figure.case-mark_figure (16:9) ← Identity Panel (the SVG in site/images/marks/<slug>.svg) + caption ← Mark Caption
section_case-figs   case-figs_grid: figure.case-fig is-wide (cols 1–7, 4:3) ← Image 2 · figure.case-fig is-narrow (cols 9–12, 4:5) ← Image 3
                    (no Image 3 → is-wide spans cols 2–11). Combo is-flipped (every second project) swaps the sides.
section_case-approach  case-text_component "Approach" ← Approach (cols 4–10, 19px)
                    case-system_component "The system": system_swatches (4 cols of system_swatch: chip 1:1, name, hex) + system_type ← Type Note
section_case-results  case-results_label "Results" + case-results_list (3 cols, border-top ink): case-results_number (clamp(3.5rem,8vw,8.5rem), 600, tabular) + label
section_case-outcome  "Outcome" ← Outcome + quote_component is-case ← Quote / Quote Author
section_case-next   case-next_component (border-top ink): "Next project" + big name + arrow · next cover image (cols 9–12)
                    Webflow: a Collection List of 1 item, sorted by Sort Order, offset by the current item (or Finsweet CMS Next)
```

## 8. Static sections

**Home hero** (`section_home-hero` › `home-hero_component`, 12-col grid, padding-top clamp(2.5rem,5vw,4.5rem))
- `h1.home-hero_heading` (cols 1–12): font-size clamp(4rem, 14.2vw, 15rem) (mobile 17.2vw), weight 700,
  letter-spacing −0.046 em, line-height .84. Three `home-hero_line` blocks, each `overflow: hidden` with
  padding `0 .12em .22em .02em` and margin `0 0 −.22em −.02em`. **That padding is what keeps the last letter of each
  word and the descenders from being clipped.** Line 2 is indented 1.42 em (mobile 1.06 em), line 3 0.78 em
  (mobile 0.44 em), so the words step down and to the right for the dot.
- Each line holds a `home-hero_word` (inline-block). The third word ends with `home-hero_dot-slot`
  (inline-block .2 em square, margin-left .045 em) holding `home-hero_dot` (accent circle).
- `home-hero_intro` cols 8–12 of the same row (≤991: below the heading).
- `home-hero_meta` 4 cols, border-top `line`: Since 2017 · Disciplines · Now booking January 2027 · "Selected work ↓".

**Studio** (`section_home-studio`): section head (02); `home-studio_statement` cols 1–10 at clamp(1.75rem,3.6vw,3.6rem)
weight 500; `home-studio_figure is-large` cols 1–8 (16:10) and `is-small` cols 10–12 (4:3, aligned to the bottom);
captions 14 px muted.

**Services rows** (`service-row_component`, 12-col, border-top `line`): num col 1 · title cols 2–5 ·
line cols 6–9 · deliverables cols 10–12 as plain comma text (no pills).

**On the desk** (`desk_row`): project cols 1–6 · place 7–8 · kind 9–10 · status 11–12 with a pulsing 8 px accent dot.

**Quote** (`quote_component`): `quote_text` cols 2–11, clamp(2rem,4.6vw,4.75rem), weight 500, text-indent −.42 em so
the opening quote mark hangs.

**Services page**: service rows (detailed), `process_list` (4 cols, hairline tops), `pricing_list` (3 cols, hairline
tops; the featured one has a 2 px accent rule and "Most asked for"), FAQ.

**Studio page**: page header, full-bleed studio photo (21:9), `team_list` (3 cols, 4:5 portraits in grayscale that
color on hover), `values_list` (2 cols), `clients_list` (2 cols of `clients_row`: name · what we made · year, hairline rows; 1 col on mobile).

**Contact**: `contact_grid`: intro cols 1–5 with `contact_details` (hairline rows) · `form_block` cols 7–12.
Form Block with `form_component`: name + email in a `form_row`, company, two radio groups as square hairline
chips (`form_radio`, checked = ink fill, nothing pre-selected), message, submit `button`. Inputs have only a bottom border
(`rgba(18,18,17,.35)`, ink on focus) and no fill. Error state: wrapper combo `is-invalid` turns the rule red (#B3261E) and shows `form_error`
("Tell us who we are talking to.", "We need an email address to reply to.", "A sentence or two is plenty."). In Webflow, use the
Form Block's native required fields plus these messages; the live site opens the visitor's email app with the note filled in.
Success state `form_success`.

## 9. SEO

| Page | Title | Description |
|---|---|---|
| Home | Lumen Studio: brand, product and Webflow design, Portland | Lumen is a three-person design studio in Portland, Oregon, making identities, product interfaces and Webflow sites. |
| Work | Work \| Lumen Studio | Identity, product design and Webflow projects by Lumen Studio, Portland. |
| Studio | Studio \| Lumen Studio | Lumen is Mara Lindqvist, Theo Akande and Jun Park … |
| Services | Services \| Lumen Studio | Brand identity, product design and Webflow websites … |
| Contact | Contact \| Lumen Studio | Start a project with Lumen Studio, Portland. |
| Work template | `{Name}: {Services} \| Lumen Studio` | `{Summary}` |

Open Graph image: `site/images/studio-1.jpg`.

## 10. QA

- [ ] Hero: no letter is clipped at any width (check the "s" of Brands, the "e" of people, the descenders).
- [ ] Hero bounce plays once; with reduced motion the heading and dot are simply there.
- [ ] Desktop, tablet, mobile landscape and portrait: no horizontal scroll.
- [ ] All 6 CMS items open, with their images and captions; Image 3 hides when empty.
- [ ] Tabs filter: 3 Brand / 1 Product / 2 Web.
- [ ] Form success state shows; the submission arrives in Site settings → Forms.
- [ ] Lighthouse mobile ≥ 95.
