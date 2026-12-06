"""Builds the Lumen Studio site into ../site and the Webflow CMS CSV into ../cms.
Class names follow Finsweet Client-First (section_*, padding-global, container-large, component_element),
so the HTML maps 1:1 onto a Webflow Designer build (see docs/webflow-port.md).
Run: python3 tools/build.py"""
import os, csv, html, glob
from content import STUDIO, WORK, SERVICES, PROCESS, PRICING, FAQ, TEAM, VALUES, CLIENTS, CLIENT_ROWS, EXTRA, CURRENTLY

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "..", "site")
CMS = os.path.join(HERE, "..", "cms")
BASE_URL = "https://isaiahbjork.github.io/lumen-studio/"
os.makedirs(os.path.join(SITE, "work"), exist_ok=True); os.makedirs(CMS, exist_ok=True)

ARROW = '<svg class="icon-arrow" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M3 10h13M11 4.5 16.5 10 11 15.5" stroke="currentColor" stroke-width="1.5"/></svg>'
PLUS = '<svg class="faq_icon" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 3v14M3 10h14" stroke="currentColor" stroke-width="1.5"/></svg>'


def widths(name):
    have = sorted(int(p.rsplit("-", 1)[1][:-5]) for p in glob.glob(os.path.join(SITE, "images", f"{name}-[0-9]*.webp")))
    return have or [1280]


def pic(r, name, alt, sizes, cls="", lazy=True, ratio="4/3", eager_hi=False):
    ws = widths(name)
    srcset = ", ".join(f"{r}images/{name}-{w}.webp {w}w" for w in ws)
    mid = 1080 if 1080 in ws else ws[-1]
    w, h = (1600, 1200) if ratio == "4/3" else (1600, 2000)
    load = 'loading="lazy" decoding="async"' if lazy else ('fetchpriority="high"' if eager_hi else "")
    return f'<img class="{cls}" src="{r}images/{name}-{mid}.webp" srcset="{srcset}" sizes="{sizes}" alt="{alt}" width="{w}" height="{h}" {load}>'


def page(r, title, desc, current, body, path="", og="studio-1"):
    nav = [("Work", "work.html"), ("Studio", "about.html"), ("Services", "services.html")]
    links = "".join(f'<a href="{r}{h}" class="navbar_link{" w--current" if current == h else ""}"{" aria-current=\"page\"" if current == h else ""}>{t}</a>' for t, h in nav)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{BASE_URL}{path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{BASE_URL}{path}"><meta property="og:image" content="{BASE_URL}images/{og}.jpg">
<meta name="theme-color" content="#f4f2ee">
<link rel="icon" href="{r}images/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{r}fonts/inter-tight.woff2" as="font" type="font/woff2" crossorigin>
<style>.is-arriving body::before{{content:"";position:fixed;inset:0;background:#ff4a1c;z-index:499;animation:arrive-safety 0s 1.4s forwards}}@keyframes arrive-safety{{to{{visibility:hidden}}}}</style>
<link rel="stylesheet" href="{r}css/lumen.css">
<script>document.documentElement.classList.add("js");try{{if(sessionStorage.getItem("lumen-dot")==="1"&&!matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("is-arriving")}}catch(e){{}}</script>
</head>
<body class="page-{(path or "index.html").split("/")[0].replace(".html","")}">
<a class="skip-link" href="#main">Skip to content</a>
<div class="page-wrapper">
  <header class="navbar_component">
    <div class="padding-global"><div class="container-large"><div class="navbar_container">
      <a href="{r}index.html" class="navbar_logo-link" aria-label="Lumen Studio, home"><img src="{r}images/lumen-logo.svg" alt="" class="navbar_logo" width="100" height="26"></a>
      <div class="navbar_tagline">Brand, product &amp; Webflow studio, Portland<br><span class="navbar_booking"><span class="navbar_booking-dot" aria-hidden="true"></span><span data-booking>Booking January 2027</span></span></div>
      <nav class="navbar_menu" id="menu" aria-label="Main">{links}<a href="{r}contact.html" class="navbar_link is-cta{" w--current" if current == "contact.html" else ""}"{' aria-current="page"' if current == "contact.html" else ""}>Start a project</a><div class="navbar_menu-meta"><a href="mailto:{STUDIO["email"]}">{STUDIO["email"]}</a><span>{STUDIO["address"].replace(" · ", "<br>")}</span></div></nav>
      <button class="navbar_menu-button" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><span></span><span></span></button>
    </div></div></div>
  </header>
  <main class="main-wrapper" id="main">
{body}
  </main>
  <footer class="footer_component">
    <div class="padding-global"><div class="container-large">
      <div class="footer_cta{" is-hidden" if current == "contact.html" else ""}">
        <div class="footer_label">Have something to launch?</div>
        <a class="footer_email" href="mailto:{STUDIO["email"]}">hello@lumenstudio<span class="text-color-accent">.</span>co</a>
      </div>
      <div class="footer_grid">
        <div><div class="footer_label">Studio</div><p>{STUDIO["address"].replace(" · ", "<br>")}</p></div>
        <div><div class="footer_label">Portland time</div><p><span data-clock>9:00 AM</span><br>Mon–Thu, 9–5</p></div>
        <div><div class="footer_label">Pages</div><div class="footer_link-list"><a class="footer_link" href="{r}work.html">Work</a><a class="footer_link" href="{r}about.html">Studio</a><a class="footer_link" href="{r}services.html">Services</a><a class="footer_link" href="{r}contact.html">Contact</a></div></div>
        <div><div class="footer_label">Say hello</div><div class="footer_link-list"><a class="footer_link" href="mailto:{STUDIO["email"]}">{STUDIO["email"]}</a></div></div>
      </div>
      <div class="footer_bottom"><span>© 2026 Lumen Studio. Client names, quotes and figures on this site are illustrative.</span><span>Set in Inter Tight</span></div>
    </div></div>
  </footer>
</div>
<div class="cursor" aria-hidden="true"><span class="cursor_label">View</span></div>
<script src="{r}js/lumen.js" defer></script>
</body>
</html>'''


def section(cls, inner, pad="padding-section-large", sid=""):
    idattr = f' id="{sid}"' if sid else ""
    return f'''    <section class="{cls}"{idattr}>
      <div class="padding-global"><div class="container-large"><div class="{pad}">
{inner}
      </div></div></div>
    </section>'''


def head_row(num, label, right=""):
    return f'<div class="section-head_component" data-reveal><h2 class="section-head_label"><span class="section-head_num">({num})</span> {label}</h2><div class="section-head_right">{right}</div></div>'


def project_card(w, i, r, layout):
    x = EXTRA[w["slug"]]
    sizes = "(max-width: 767px) 100vw, " + ("92vw" if layout in ("is-full", "is-inset") else "58vw")
    return f'''<a href="{r}work/{w["slug"]}.html" class="work-card_component {layout}" data-cursor="View" data-reveal>
  <div class="work-card_image-wrapper{" is-contain" if x.get("contain") else ""}" style="--tone:{x["tone"]}">{pic(r, w["slug"] + "-1", w["name"] + ": " + x["figs"][0], sizes, "work-card_image")}<img class="work-card_system" src="{r}images/marks/{w["slug"]}.svg" alt="" width="1600" height="900" loading="lazy" decoding="async" aria-hidden="true"></div>
  <div class="work-card_caption"><span class="work-card_num">{i + 1:02d}</span><span class="work-card_title">{w["name"]}</span><span class="work-card_meta">{w["services"]}</span><span class="work-card_year">{w["year"]}</span></div>
</a>'''


def hero_words():
    return ('<span class="home-hero_line"><span class="home-hero_word" data-word="1">Brands</span></span>'
            '<span class="home-hero_line"><span class="home-hero_word" data-word="2">people</span></span>'
            '<span class="home-hero_line"><span class="home-hero_word" data-word="3">remember<span class="home-hero_dot-slot"><span class="home-hero_dot"></span></span></span></span>')


# ---------------- Home ----------------
def home():
    r = ""
    hero = f'''    <section class="section_home-hero">
      <div class="padding-global"><div class="container-large"><div class="home-hero_component">
        <h1 class="home-hero_heading" aria-label="Brands people remember.">{hero_words()}</h1>
        <p class="home-hero_intro">Lumen is a three-person brand and product design studio in Portland. We make identities, interfaces and Webflow sites for companies that would rather be clear than loud.</p>
        <div class="home-hero_meta is-proof">
          <a href="work/kestrel-ferries.html" class="proof_item"><span class="proof_num">−38%</span><span class="proof_label">wrong-lane boardings</span><span class="proof_client">Kestrel Ferries {ARROW}</span></a>
          <a href="work/ledgerline.html" class="proof_item"><span class="proof_num">23.1→9.4</span><span class="proof_label">days to get paid</span><span class="proof_client">Ledgerline {ARROW}</span></a>
          <a href="work/outset.html" class="proof_item"><span class="proof_num">1,800</span><span class="proof_label">pre-orders before launch</span><span class="proof_client">Outset {ARROW}</span></a>
          <a href="work/tallow.html" class="proof_item"><span class="proof_num">42</span><span class="proof_label">stores in one quarter</span><span class="proof_client">Tallow {ARROW}</span></a>
        </div>
      </div></div></div>
    </section>'''
    L = ["is-full", "is-left", "is-right", "is-left-small", "is-right-wide", "is-inset"]
    work = head_row("01", "Selected work", f'<a class="text-link" href="work.html">Full index (06) {ARROW}</a>')
    work += '<div class="work-grid_list">' + "".join(project_card(w, i, r, L[i]) for i, w in enumerate(WORK)) + '</div>'
    # signature moment: drag the hero's dot along a track; each stop prints that client's identity system
    stops = "".join(f'<button type="button" class="systems_stop" data-i="{i}" style="--p:{i / (len(WORK) - 1):.4f}" tabindex="-1"><span class="systems_stop-num">{i + 1:02d}</span><span class="systems_stop-name">{w["name"]}</span></button>' for i, w in enumerate(WORK))
    boards = "".join(f'<img class="systems_board{" is-active" if i == 0 else ""}" data-i="{i}" src="images/marks/{w["slug"]}.svg" alt="{w["name"]} identity system: {EXTRA[w["slug"]]["mark"]}" width="1600" height="900" loading="lazy" decoding="async">' for i, w in enumerate(WORK))
    infos = "".join(f'<div class="systems_info{" is-active" if i == 0 else ""}" data-i="{i}"><div class="systems_info-name">{w["name"]}</div><p class="systems_info-line">{w["summary"]}</p><p class="systems_info-result"><b>{w["r1"]}</b> {w["r1l"].lower() if not w["r1l"].startswith("Average") else w["r1l"]}</p><a class="text-link" href="work/{w["slug"]}.html">Open the case {ARROW}</a></div>' for i, w in enumerate(WORK))
    systems = head_row("02", "Six systems, one dot", '<span class="text-color-secondary">Drag the dot along the line</span>')
    systems += f'''<div class="systems_component" data-systems>
  <div class="systems_stage">{boards}</div>
  <div class="systems_side" aria-live="polite">{infos}</div>
  <div class="systems_track" role="slider" tabindex="0" aria-label="Choose a project" aria-valuemin="1" aria-valuemax="{len(WORK)}" aria-valuenow="1" aria-valuetext="{WORK[0]["name"]}">
    <span class="systems_line" aria-hidden="true"></span>{stops}<span class="systems_dot" aria-hidden="true"></span>
  </div>
</div>'''
    studio = head_row("03", "Studio")
    studio += f'''<div class="home-studio_grid">
  <p class="home-studio_statement" data-reveal>Two designers and a developer at one long table in an old printworks on the east side of Portland. The people in your first call are the people who make the work, from the first sketch to the last handover.</p>
  <figure class="home-studio_figure is-large" data-reveal>{pic(r, "studio-1", "The Lumen studio: one long table under industrial windows", "(max-width: 767px) 100vw, 64vw", "home-studio_image")}<figcaption>The studio, SE Water Ave.</figcaption></figure>
  <figure class="home-studio_figure is-small" data-reveal>{pic(r, "studio-2", "Identity proofs, swatches and a logo sketch on the studio table", "(max-width: 767px) 100vw, 30vw", "home-studio_image")}<figcaption>Proofs on the table, week three.</figcaption></figure>
  <a class="text-link home-studio_link" href="about.html" data-reveal>Meet the three of us {ARROW}</a>
</div>'''
    svc = head_row("04", "Services", f'<a class="text-link" href="services.html">Engagements and prices {ARROW}</a>')
    svc += '<div class="service-row_list">' + "".join(f'''<div class="service-row_component" data-reveal><div class="service-row_num">{s["n"]}</div><h3 class="service-row_title">{s["name"]}</h3><p class="service-row_line">{s["line"]}</p><p class="service-row_items">{", ".join(s["items"][:5])}</p></div>''' for s in SERVICES) + '</div>'
    now = head_row("05", "On the desk", '<span class="text-color-secondary" data-month>December 2026</span>')
    now += '<div class="desk_list">' + "".join(f'<div class="desk_row" data-reveal><span class="desk_title">{a}</span><span class="desk_place">{b}</span><span class="desk_kind">{c}</span><span class="desk_status"><span class="desk_pulse" aria-hidden="true"></span>In progress</span></div>' for a, b, c in CURRENTLY) + '</div>'
    w0 = WORK[2]
    quote = f'''<figure class="quote_component" data-reveal>
  <blockquote class="quote_text">“{w0["quote"]}”</blockquote>
  <figcaption class="quote_author"><span>{w0["quote_by"][:1].upper() + w0["quote_by"][1:]}</span><span class="text-color-secondary">Ledgerline</span><a class="text-link" href="work/ledgerline.html">Read the case study {ARROW}</a></figcaption>
</figure>'''
    body = "\n".join([hero, section("section_home-work", work, "padding-section-medium", "work"),
                      section("section_systems", systems, "padding-section-medium", "systems"),
                      section("section_home-studio", studio, "padding-section-medium", "studio"), section("section_home-services", svc, "padding-section-medium", "services"),
                      section("section_home-desk", now, "padding-section-small"), section("section_home-quote", quote, "padding-section-large")])
    return page(r, "Lumen Studio: brand, product and Webflow design, Portland", "Lumen is a three-person design studio in Portland, Oregon, making identities, product interfaces and Webflow sites.", "index.html", body)


# ---------------- Work index ----------------
def work_index():
    r = ""
    cats = ["Brand", "Product", "Web"]
    filt = '<div class="work-filter_list" role="group" aria-label="Filter projects"><button class="work-filter_button is-active" data-filter="all" aria-pressed="true">All <sup>6</sup></button>' + "".join(
        f'<button class="work-filter_button" data-filter="{c.lower()}" aria-pressed="false">{c} <sup>{sum(1 for w in WORK if w["category"] == c)}</sup></button>' for c in cats) + '</div>'
    headx = f'''    <section class="section_page-header"><div class="padding-global"><div class="container-large"><div class="page-header_component">
      <h1 class="page-header_title" data-reveal>Index</h1>
      <div class="page-header_bottom" data-reveal><p class="page-header_lede">Six recent projects across identity, product and web. Each one started with a single sentence everyone agreed on.</p>{filt}</div>
    </div></div></div></section>'''
    res = lambda w: w["r1l"].lower() if not w["r1l"].startswith("Average") else w["r1l"]
    rows = "".join(f'''<a href="work/{w["slug"]}.html" class="index-row_component" data-i="{i}" data-category="{w["category"].lower()}" data-cursor="View" data-reveal>
  <span class="index-row_num">{i + 1:02d}</span>
  <span class="index-row_main"><span class="index-row_title">{w["name"]}</span><span class="index-row_sub">{w["services"]}</span><span class="index-row_result"><b>{w["r1"]}</b> {res(w)}</span></span>
  <span class="index-row_side"><span class="index-row_cat">{w["category"]}</span><span class="index-row_year">{w["year"]}</span></span>
  <span class="index-row_thumb">{pic(r, w["slug"] + "-1", "", "(max-width: 767px) 100vw, 160px", "index-row_thumb-image")}</span>
</a>''' for i, w in enumerate(WORK))
    media = "".join(f'<img class="index_media-img{" is-active" if i == 0 else ""}" data-i="{i}" src="images/{w["slug"]}-1-1080.webp" alt="" width="1600" height="1200" style="object-position:{EXTRA[w["slug"]].get("pos", "50% 50%")}" {"" if i == 0 else "loading=\"lazy\" "}decoding="async">' for i, w in enumerate(WORK))
    caps = "".join(f'<span class="index_media-cap{" is-active" if i == 0 else ""}" data-i="{i}"><b>{w["name"]}</b> · {EXTRA[w["slug"]]["figs"][0]}</span>' for i, w in enumerate(WORK))
    lst = f'<div class="index_layout"><div class="index_list-col"><div class="index-row_list">{rows}</div></div><div class="index_media" aria-hidden="true"><div class="index_media-sticky"><div class="index_media-frame">{media}</div><div class="index_media-caps">{caps}</div></div></div></div>'
    return page(r, "Work | Lumen Studio", "Identity, product design and Webflow projects by Lumen Studio, Portland.", "work.html", headx + "\n" + section("section_work-index", lst, "padding-section-small"), "work.html")


# ---------------- Case study (CMS template) ----------------
def case(i):
    r = "../"; w = WORK[i]; x = EXTRA[w["slug"]]; nxt = WORK[(i + 1) % len(WORK)]
    headx = f'''    <section class="section_case-hero"><div class="padding-global"><div class="container-large"><div class="case-hero_component">
      <a href="../work.html" class="text-link case-hero_back">← Index</a>
      <div class="case-hero_grid"><h1 class="case-hero_title" data-reveal>{w["name"]}</h1><p class="case-hero_summary" data-reveal>{w["summary"]}</p></div>
      <dl class="case-hero_meta" data-reveal>
        <div><dt>Client</dt><dd>{w["client"]}</dd></div><div><dt>Services</dt><dd>{w["services"]}</dd></div><div><dt>Year</dt><dd>{w["year"]}</dd></div><div><dt>Team</dt><dd>{w["team"]}</dd></div>
      </dl>
    </div></div></div></section>
    <section class="section_case-cover"><figure class="case-cover_figure{" is-contain" if x.get("contain") else ""}" style="--pos:{x.get("pos", "50% 50%")}">{pic(r, w["slug"] + "-1", w["name"] + ": " + x["figs"][0], "100vw", "case-cover_image", lazy=False, eager_hi=True)}<figcaption class="padding-global">Fig. 01 — {x["figs"][0]}</figcaption></figure></section>'''
    def text(label, body, big=False):
        return f'<div class="case-text_component" data-reveal><h2 class="case-text_label">{label}</h2><p class="case-text_body{" is-large" if big else ""}">{body}</p></div>'
    mark = f'''<figure class="case-mark_figure" data-reveal><img class="case-mark_image" src="../images/marks/{w["slug"]}.svg" alt="{w["name"]} identity: {x["mark"]}" width="1600" height="900" loading="lazy" decoding="async"><figcaption>The system — {x["mark"]}</figcaption></figure>'''
    flip = i % 2 and len(x["figs"]) > 2
    n2, n3 = ("03", "02") if flip else ("02", "03")
    figs = f'<figure class="case-fig is-wide" data-reveal>{pic(r, w["slug"] + "-2", x["figs"][1], "(max-width: 767px) 100vw, " + ("80vw" if len(x["figs"]) < 3 else "60vw"), "case-fig_image")}<figcaption>Fig. {n2} — {x["figs"][1]}</figcaption></figure>'
    if len(x["figs"]) > 2:
        figs += f'<figure class="case-fig is-narrow" data-reveal>{pic(r, w["slug"] + "-3", x["figs"][2], "(max-width: 767px) 100vw, 36vw", "case-fig_image")}<figcaption>Fig. {n3} — {x["figs"][2]}</figcaption></figure>'
    swatches = "".join(f'<div class="system_swatch{" is-band" if h.lower() == x["tone"].lower() else ""}" style="--c:{h}"><span class="system_chip"></span><span class="system_name">{n}{" <em>(this band)</em>" if h.lower() == x["tone"].lower() else ""}</span><span class="system_hex">{h}</span></div>' for n, h in x["palette"])
    system = f'''<div class="case-system_component" data-reveal>
  <h2 class="case-text_label">Palette and type</h2>
  <div><div class="system_swatches">{swatches}</div><p class="system_type">{x["type"]}</p></div>
</div>'''
    results = f'''<div class="case-results_list">
  <div class="case-results_item" data-reveal><div class="case-results_number">{w["r1"]}</div><p>{w["r1l"]}</p></div>
  <div class="case-results_item" data-reveal><div class="case-results_number">{w["r2"]}</div><p>{w["r2l"]}</p></div>
  <div class="case-results_item" data-reveal><div class="case-results_number">{w["r3"]}</div><p>{w["r3l"]}</p></div>
</div>'''
    quote = f'''<figure class="quote_component is-case" data-reveal><blockquote class="quote_text">“{w["quote"]}”</blockquote><figcaption class="quote_author"><span>{w["quote_by"][:1].upper() + w["quote_by"][1:]}</span><span class="text-color-secondary">{w["name"]}</span></figcaption></figure>'''
    nextb = f'''<a href="{nxt["slug"]}.html" class="case-next_component" data-cursor="Next">
  <div class="case-next_text"><div class="case-next_label">Next project</div><div class="case-next_row"><span class="case-next_title">{nxt["name"]}</span>{ARROW}</div></div>
  <div class="case-next_image">{pic(r, nxt["slug"] + "-1", "", "(max-width: 767px) 100vw, 40vw", "case-next_img")}</div>
</a>'''
    parts = {
        "brief": section("section_case-brief", text("The brief", w["challenge"], True), "padding-section-medium"),
        "mark": section("section_case-mark", mark, "padding-section-small"),
        "figs": section("section_case-figs", f'<div class="case-figs_grid{" is-flipped" if i % 2 else ""}{" is-pair" if len(x["figs"]) < 3 else ""}">{figs}</div>', "padding-section-small"),
        "approach": section("section_case-approach", text("Approach", w["approach"]), "padding-section-medium"),
        "system": system_band(w, x, swatches),
        "module": modules(w["slug"]),
        "results": section("section_case-results", '<h2 class="case-text_label case-results_label">Results</h2>' + results, "padding-section-medium"),
        "outcome": section("section_case-outcome", text("Outcome", w["outcome"]) + quote, "padding-section-medium"),
    }
    # each case tells its story in its own order: the module goes where the story needs it
    ORDER = {
        "kestrel-ferries": ["brief", "figs", "module", "mark", "approach", "system", "results", "outcome"],
        "tallow": ["brief", "module", "approach", "figs", "mark", "system", "results", "outcome"],
        "ledgerline": ["brief", "module", "approach", "mark", "figs", "system", "results", "outcome"],
        "static-fm": ["module", "brief", "figs", "approach", "mark", "system", "results", "outcome"],
        "pellham-ross": ["module", "brief", "approach", "figs", "mark", "system", "results", "outcome"],
        "outset": ["brief", "module", "figs", "approach", "mark", "system", "results", "outcome"],
    }[w["slug"]]
    out = "\n".join([headx] + [parts[k] for k in ORDER if parts[k]] + [section("section_case-next", nextb, "padding-section-small")])
    return page(r, f'{w["name"]}: {w["services"]} | Lumen Studio', w["summary"], "work.html", out, f'work/{w["slug"]}.html', og=w["slug"] + "-1")


def lum(h):
    h = h.lstrip("#"); r_, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r_ + 0.7152 * g + 0.0722 * b


def system_band(w, x, swatches):
    """The brand system, full-bleed in the client's own colour."""
    tone = x["tone"]; dark = lum(tone) < 0.45
    return f'''    <section class="section_case-system{" is-dark" if dark else ""}" style="--band:{tone}">
      <div class="padding-global"><div class="container-large"><div class="padding-section-medium">
<div class="case-system_component" data-reveal>
  <h2 class="case-text_label">Palette and type</h2>
  <div><div class="system_swatches">{swatches}</div><p class="system_type">{x["type"]}</p></div>
</div>
      </div></div></div>
    </section>'''


def frame(src, title, alt, tall_ratio):
    """A browser window with a fixed 16:10 viewport; the full page moves up through it as the section scrolls."""
    return f'''<figure class="scroll-frame_component" data-scroll-frame style="--page-ratio:{tall_ratio}">
  <div class="scroll-frame_bar" aria-hidden="true"><span></span><span></span><span></span><em>{title}</em></div>
  <div class="scroll-frame_window"><img class="scroll-frame_page" src="../images/screens/{src}.webp" alt="{alt}" width="1440" height="{int(1440 * tall_ratio)}" loading="lazy" decoding="async"></div>
</figure>'''


def modules(slug):
    """Per-project modules, so each case has its own structure (Webflow: conditional sections / custom code embeds)."""
    if slug == "ledgerline":
        inner = head_row("A", "The product", '<span class="text-color-secondary">Home screen and the pay page, as shipped</span>')
        inner += f'''<div class="screens_grid">
  <div class="screens_main" data-reveal>{frame("ledgerline-app", "Ledgerline · Home", "Ledgerline home screen: $48,320 owed, $31,900 landing this week, a five-day cash calendar, late invoices and the four-step send flow", 1188 / 1440)}</div>
  <figure class="screens_phone" data-reveal><img src="../images/screens/ledgerline-phone.webp" alt="The client's pay page on a phone: $7,500 due Friday, pay by bank" width="390" height="844" loading="lazy" decoding="async"><figcaption>The client’s side: one amount, one date, pay by bank.</figcaption></figure>
</div>'''
        return section("section_case-module", inner, "padding-section-medium")
    if slug == "pellham-ross":
        inner = head_row("A", "The site", '<span class="text-color-secondary">Home page, scroll through it</span>')
        inner += f'<div data-reveal>{frame("pellham-site", "Pellham &amp; Ross · Projects", "The Pellham &amp; Ross home page: Buildings for the long run, a full-bleed project photograph, three selected projects and the project index", 2664 / 1440)}</div>'
        return section("section_case-module", inner, "padding-section-medium")
    if slug == "outset":
        inner = head_row("A", "The pre-order page", '<span class="text-color-secondary">One number, then your commute</span>')
        inner += f'<div data-reveal>{frame("outset-site", "Outset · Pre-order", "The Outset pre-order page: 62 mi in wide type, the frame in sage, the range calculator and the reservation panel", 2340 / 1440)}</div>'
        inner += '''<div class="calc_component" data-reveal data-calc>
  <div class="calc_inputs">
    <h3 class="calc_title">Try the range calculator</h3>
    <label class="calc_label" for="calc-miles">Your commute, one way <output data-out="miles">8.5 mi</output></label>
    <input class="calc_range" id="calc-miles" type="range" min="1" max="30" step="0.5" value="8.5">
    <label class="calc_label" for="calc-days">Days a week <output data-out="days">5</output></label>
    <input class="calc_range" id="calc-days" type="range" min="1" max="7" step="1" value="5">
  </div>
  <div class="calc_result" aria-live="polite"><div class="calc_big" data-out="every">Every 7 days</div><div class="calc_bar"><i data-out="bar"></i></div><p data-out="note">85 of 62 miles a week. One charge on Sunday night.</p></div>
</div>'''
        return section("section_case-module is-outset", inner, "padding-section-medium")
    if slug == "static-fm":
        inner = head_row("A", "Make your show’s poster", '<span class="text-color-secondary">The generator volunteers use, live</span>')
        inner += '''<div class="wave_component" data-reveal data-wave>
  <div class="wave_controls">
    <label class="calc_label" for="wave-name">Show name <output class="wave_count" data-wave-count>23 / 40</output></label>
    <input class="wave_input" id="wave-name" value="Saturday Afternoon Dust" maxlength="40" autocomplete="off" spellcheck="false">
    <p class="wave_note">Every letter nudges the bars built from 98.4 MHz, so each show gets its own wave and the station keeps one look. Print it on any photocopier.</p>
  </div>
  <div class="wave_poster" data-wave-poster></div>
</div>
<div class="poster-wall" data-poster-wall aria-label="Six show posters made with the generator" role="img"></div>
<p class="poster-wall_cap">Six of the station’s shows, each poster made by the same rule: Anton, Static Yellow, the show’s own wave.</p>'''
        return section("section_case-module is-static", inner, "padding-section-medium")
    if slug == "kestrel-ferries":
        routes = [("Island Line", "Anacortes", "Friday Harbor", "10:15", "B", "#E2A72E", "#14284B", "06:30 1 h 05|08:10 1 h 05|10:15 1 h 10|12:40 1 h 05|15:05 1 h 05|17:50 1 h 15"), ("Orcas Line", "Anacortes", "Orcas Village", "11:40", "C", "#3E8E7E", "#FFFFFF", "07:05 1 h 20|09:25 1 h 20|11:40 1 h 25|14:10 1 h 20|16:35 1 h 20|19:00 1 h 25"), ("Lopez Line", "Anacortes", "Lopez Island", "12:05", "A", "#D0643E", "#FFFFFF", "06:50 45 min|09:00 45 min|12:05 50 min|14:30 45 min|17:15 45 min|20:05 50 min"), ("Shaw Shuttle", "Orcas Village", "Shaw Island", "14:20", "D", "#8FA6D6", "#14284B", "08:00 12 min|10:10 12 min|12:15 12 min|14:20 12 min|16:30 12 min|18:40 12 min")]
        btns = "".join(f'<button type="button" class="route_button{" is-active" if k == 0 else ""}" aria-pressed="{"true" if k == 0 else "false"}" data-route=\'{{"name":"{n}","from":"{a}","to":"{b}","time":"{t}","gate":"{g}","c":"{c}","ink":"{ink}","tt":"{tt}"}}\' style="--c:{c}"><span class="route_swatch"></span>{n}</button>' for k, (n, a, b, t, g, c, ink, tt) in enumerate(routes))
        inner = head_row("A", "One colour per route", '<span class="text-color-secondary">Pick a route: the sign, the pass and the timetable follow</span>')
        inner += f'''<div class="route_component" data-routes data-reveal style="--route:#E2A72E; --route-ink:#14284B">
  <div class="route_buttons" role="group" aria-label="Routes">{btns}</div>
  <div class="route_board">
    <div class="route_sign" aria-hidden="true"><svg class="route_mark" viewBox="0 0 100 100"><polygon points="0,30 16,50 0,70 50,61 36,96 100,50 36,4 50,39"/></svg><div class="route_sign-text"><span data-r="name">Island Line</span><b>Gate <i data-r="gate">B</i></b></div><svg class="route_arrow" viewBox="0 0 60 40"><path d="M4 20h44M34 6l16 14-16 14"/></svg></div>
    <div class="route_pass">
      <div class="route_pass-main">
        <div class="route_pass-brand"><svg viewBox="0 0 100 100"><polygon points="0,30 16,50 0,70 50,61 36,96 100,50 36,4 50,39"/></svg>Kestrel Ferries</div>
        <div class="route_pass-line" data-r="name">Island Line</div>
        <div class="route_pass-trip"><span data-r="from">Anacortes</span><svg viewBox="0 0 60 40" aria-hidden="true"><path d="M4 20h44M34 6l16 14-16 14"/></svg><span data-r="to">Friday Harbor</span></div>
        <dl class="route_pass-meta"><div><dt>Departs</dt><dd data-r="time">10:15</dd></div><div><dt>Gate</dt><dd data-r="gate">B</dd></div><div><dt>Lane</dt><dd>3</dd></div><div><dt>Fare</dt><dd>Walk-on</dd></div></dl>
      </div>
      <div class="route_pass-stub"><span data-r="time">10:15</span><span>Walk-on</span></div>
    </div>
    <div class="route_table">
      <div class="route_table-head"><span data-r="name">Island Line</span><span>Daily, from 1 June</span></div>
      <ol class="route_table-rows" data-r-rows>{"".join(f'<li><span>{h}</span><span>Friday Harbor</span><span>{d}</span></li>' for h, d in [("06:30", "1 h 05"), ("08:10", "1 h 05"), ("10:15", "1 h 10"), ("12:40", "1 h 05"), ("15:05", "1 h 05"), ("17:50", "1 h 15")])}</ol>
    </div>
  </div>
</div>'''
        return section("section_case-module is-kestrel", inner, "padding-section-medium")
    if slug == "tallow":
        prods = [("01", "Cleansing Balm", "Beef tallow, olive oil, chamomile", "60 ml"), ("02", "Barrier Balm", "Beef tallow, beeswax, calendula", "60 ml"), ("03", "Body Balm", "Beef tallow, jojoba, lavender", "120 ml"), ("Oil", "The Oil", "Tallow-infused jojoba, rosemary", "30 ml")]
        btns = "".join(f'<button type="button" class="label_button{" is-active" if k == 0 else ""}" aria-pressed="{"true" if k == 0 else "false"}" data-label=\'{{"n":"{n}","name":"{nm}","ing":"{ing}","vol":"{v}"}}\'><span>{n}</span>{nm}</button>' for k, (n, nm, ing, v) in enumerate(prods))
        inner = head_row("A", "One label, four products", '<span class="text-color-secondary">Switch the product: only the number and the words change</span>')
        inner += f'''<div class="label_component" data-labels data-reveal>
  <div class="label_buttons" role="group" aria-label="Products">{btns}</div>
  <div class="label_stage">
    <div class="label_flat" aria-live="polite">
      <div class="label_word">tallow</div>
      <div class="label_num" data-l="n">01</div>
      <div class="label_name" data-l="name">Cleansing Balm</div>
      <div class="label_rule"></div>
      <div class="label_ing" data-l="ing">Beef tallow, olive oil, chamomile</div>
      <div class="label_vol"><span data-l="vol">60 ml</span> · Bend, Oregon</div>
    </div>
    <div class="label_dieline" aria-hidden="true">
      <div class="label_die-face"><span class="die_word">tallow</span><span class="die_num" data-l="n">01</span><span class="die_name" data-l="name">Cleansing Balm</span><span class="die_tag">Front</span></div>
      <div class="label_die-side"><span class="die_bars"></span><span class="die_tag">Wrap</span></div>
      <div class="label_die-back"><span class="die_ing" data-l="ing">Beef tallow, olive oil, chamomile</span><span class="die_batch">Batch No. <i>____</i></span><span class="die_small">Made in small batches in Bend, Oregon. Store cool. Use within 12 months of opening.</span><span class="die_tag">Back</span></div>
    </div>
    <p class="label_note">Dieline: 160 × 62 mm, wraps 300°. One uncoated stock, two inks (ochre and bark). The founders’ hand-stamped batch number stays, in the white box on the back.</p>
  </div>
</div>'''
        return section("section_case-module is-tallow", inner, "padding-section-medium")
    return ""


# ---------------- Services ----------------
def services():
    r = ""
    headx = '''    <section class="section_page-header"><div class="padding-global"><div class="container-large"><div class="page-header_component">
      <h1 class="page-header_title" data-reveal>Services</h1>
      <div class="page-header_bottom" data-reveal><p class="page-header_lede">We do three things. Most clients start with one and come back for the second a year later.</p></div>
    </div></div></div></section>'''
    lst = '<div class="service-row_list is-detailed">' + "".join(f'''<div class="service-row_component" data-reveal><div class="service-row_num">{s["n"]}</div><h3 class="service-row_title">{s["name"]}</h3><div class="service-row_body"><p class="service-row_line">{s["line"]}</p><p class="service-row_text">{s["body"]}</p></div><p class="service-row_items">{"<br>".join(s["items"])}</p></div>''' for s in SERVICES) + '</div>'
    proc = head_row("02", "How a project runs", '<span class="text-color-secondary">Six weeks, four steps</span>')
    proc += '<div class="process_list">' + "".join(f'<div class="process_item" data-reveal><div class="process_step">{a}</div><h3 class="process_title">{b}</h3><p>{c}</p></div>' for a, b, c in PROCESS) + '</div>'
    price = head_row("03", "Engagements", '<span class="text-color-secondary">Fixed prices, written down</span>')
    price += '<div class="pricing_list">' + "".join(f'''<div class="pricing_item{" is-featured" if feat else ""}" data-reveal><h3 class="pricing_name">{n}{' <span class="pricing_flag">Most asked for</span>' if feat else ""}</h3><div class="pricing_price"><span class="pricing_from">From</span> {p}</div><div class="pricing_term">{d}</div><ul class="pricing_includes">{"".join(f"<li>{x}</li>" for x in inc)}</ul></div>''' for (n, p, d, inc, feat) in PRICING) + '</div>'
    faq = head_row("04", "Questions people ask first")
    faq += '<div class="faq_list">' + "".join(f'<div class="faq_item" data-reveal><h3 class="faq_heading"><button class="faq_question" aria-expanded="false" aria-controls="faq-{k}">{q}{PLUS}</button></h3><div class="faq_answer" id="faq-{k}"><div><p>{a}</p></div></div></div>' for k, (q, a) in enumerate(FAQ)) + '</div>'
    body = "\n".join([headx, section("section_services-list", head_row("01", "What we do") + lst, "padding-section-small"), section("section_process", proc, "padding-section-medium"),
                      section("section_pricing", price, "padding-section-medium"), section("section_faq", faq, "padding-section-medium")])
    return page(r, "Services | Lumen Studio", "Brand identity, product design and Webflow websites from Lumen Studio in Portland.", "services.html", body, "services.html")


# ---------------- About ----------------
def about():
    r = ""
    headx = f'''    <section class="section_page-header"><div class="padding-global"><div class="container-large"><div class="page-header_component">
      <h1 class="page-header_title" data-reveal>Studio</h1>
      <div class="page-header_bottom" data-reveal><p class="page-header_lede is-wide">Lumen started in 2017 when Mara and Theo got tired of agencies where the people who sold the work were not the people who made it. Jun joined in 2019 and we have stayed three ever since.</p></div>
    </div></div></div></section>
    <section class="section_about-photo"><figure class="case-cover_figure">{pic(r, "studio-1", "The Lumen studio in an old brick printworks", "100vw", "case-cover_image", lazy=False, eager_hi=True)}<figcaption class="padding-global">One long table, 1120 SE Water Ave.</figcaption></figure></section>'''
    team = head_row("01", "The three of us")
    team += '<div class="team_list">' + "".join(f'<figure class="team_item" data-reveal><div class="team_portrait">{pic(r, img, n + ", " + role, "(max-width: 767px) 100vw, 30vw", "team_image", ratio="4/5")}</div><figcaption><div class="team_name">{n}</div><div class="team_role">{role}</div><p class="team_bio">{bio}</p></figcaption></figure>' for (n, role, bio, img) in TEAM) + '</div>'
    vals = head_row("02", "What we hold to")
    vals += '<div class="values_list">' + "".join(f'<div class="values_item" data-reveal><span class="values_num">{i + 1:02d}</span><h3 class="values_title">{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(VALUES)) + '</div>'
    clients = head_row("03", "Clients, past and present")
    clients += '<ul class="clients_list" data-reveal>' + "".join(f'<li class="clients_row"><span class="clients_name">{n}</span><span class="clients_what">{wh}</span><span class="clients_year">{y}</span></li>' for n, wh, y in CLIENT_ROWS) + '</ul>'
    body = "\n".join([headx, section("section_team", team, "padding-section-medium"), section("section_values", vals, "padding-section-medium"), section("section_clients", clients, "padding-section-medium")])
    return page(r, "Studio | Lumen Studio", "Lumen is Mara Lindqvist, Theo Akande and Jun Park: a three-person design studio in Portland, Oregon.", "about.html", body, "about.html")


# ---------------- Contact ----------------
def contact():
    r = ""
    radios = lambda name, opts: '<div class="form_radio-group">' + "".join(f'<label class="form_radio"><input type="radio" name="{name}" value="{o}"><span>{o}</span></label>' for i, o in enumerate(opts)) + '</div>'
    form = f'''<div class="contact_grid">
  <div class="contact_intro" data-reveal>
    <h1 class="page-header_title is-contact">Start a project</h1>
    <p class="page-header_lede">Tell us a little about what you are making. We reply within two working days, usually with a few questions and a time for a call.</p>
    <dl class="contact_details">
      <div><dt>Email</dt><dd><a class="text-link" href="mailto:{STUDIO["email"]}">{STUDIO["email"]}</a></dd></div>
      <div><dt>Studio</dt><dd>{STUDIO["address"].replace(" · ", "<br>")}</dd></div>
      <div><dt>Next opening</dt><dd data-booking-month>January 2027</dd></div>
    </dl>
  </div>
  <div class="form_block" data-reveal>
    <form class="form_component" name="project-inquiry" data-name="Project inquiry" novalidate>
      <div class="form_row"><div class="form_field-wrapper"><label class="form_field-label" for="name">Your name</label><input class="form_input" id="name" name="name" required autocomplete="name" aria-describedby="name-error"><span class="form_error" id="name-error">Tell us who we are talking to.</span></div>
      <div class="form_field-wrapper"><label class="form_field-label" for="email">Email</label><input class="form_input" id="email" name="email" type="email" required autocomplete="email" aria-describedby="email-error"><span class="form_error" id="email-error" data-empty="We need an email address to reply to." data-bad="That address looks incomplete. Check the part after the @.">We need an email address to reply to.</span></div></div>
      <div class="form_field-wrapper"><label class="form_field-label" for="company">Company</label><input class="form_input" id="company" name="company" autocomplete="organization"></div>
      <fieldset class="form_field-wrapper"><legend class="form_field-label">What do you need?</legend>{radios("service", ["Brand identity", "Product design", "Webflow website", "Not sure yet"])}</fieldset>
      <fieldset class="form_field-wrapper"><legend class="form_field-label">Budget</legend>{radios("budget", ["$9–15k", "$15–30k", "$30k+", "Monthly retainer"])}</fieldset>
      <div class="form_field-wrapper"><label class="form_field-label" for="message">Tell us about the project</label><textarea class="form_input is-text-area" id="message" name="message" rows="4" required aria-describedby="message-error"></textarea><span class="form_error" id="message-error" data-empty="Tell us a little about the project." data-bad="A little more, please: a sentence or two is plenty.">Tell us a little about the project.</span></div>
      <div><button type="submit" class="button">Send inquiry {ARROW}</button></div>
    </form>
    <div class="form_success" role="status" tabindex="-1"><div class="form_success-title">Almost there<span class="text-color-accent">.</span></div><p>Your email app should have opened with your note filled in. Press send there and one of us will reply within two working days. Nothing opened? Write to <a class="text-link" href="mailto:{STUDIO["email"]}">{STUDIO["email"]}</a>.</p></div>
  </div>
</div>'''
    return page(r, "Contact | Lumen Studio", "Start a project with Lumen Studio, Portland.", "contact.html", section("section_contact", form, "padding-section-medium"), "contact.html")


def write(path, s):
    open(os.path.join(SITE, path), "w").write(s); print("wrote", path)


def notfound():
    body = f'''    <section class="section_404"><div class="padding-global"><div class="container-large"><div class="nf_component">
      <h1 class="nf_title">Not here<span class="text-color-accent nf_dot">.</span></h1>
      <p class="page-header_lede">This page fell off the grid. The work, the studio and a way to reach us are all one click away.</p>
      <div class="nf_links"><a class="button" href="/lumen-studio/index.html">Home {ARROW}</a><a class="text-link" href="/lumen-studio/work.html">See the work {ARROW}</a></div>
    </div></div></div></section>'''
    return page("/lumen-studio/", "Page not found | Lumen Studio", "This page does not exist.", "", body, "404.html")


write("404.html", notfound())
write("index.html", home()); write("work.html", work_index()); write("services.html", services()); write("about.html", about()); write("contact.html", contact())
for i, w in enumerate(WORK): write(f"work/{w['slug']}.html", case(i))
open(os.path.join(SITE, ".nojekyll"), "w").write("")
urls = ["", "work.html", "about.html", "services.html", "contact.html"] + [f"work/{w['slug']}.html" for w in WORK]
open(os.path.join(SITE, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE_URL}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(SITE, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}sitemap.xml\n")

# Webflow CMS CSV (Collections > Work > Import). Image fields take public URLs, so they point at the live site.
IMG = BASE_URL + "images/"
cols = ["Name", "Slug", "Category", "Services", "Year", "Client", "Summary", "Challenge", "Approach", "Outcome",
        "Result 1 Number", "Result 1 Label", "Result 2 Number", "Result 2 Label", "Result 3 Number", "Result 3 Label",
        "Quote", "Quote Author", "Team", "Cover Image", "Image 2", "Image 3", "Caption 1", "Caption 2", "Caption 3",
        "Palette", "Type Note", "Tone", "Identity Panel", "Mark Caption", "Flip Figures", "Featured", "Sort Order"]
with open(os.path.join(CMS, "work-collection.csv"), "w", newline="") as f:
    wr = csv.writer(f); wr.writerow(cols)
    for i, w in enumerate(WORK):
        x = EXTRA[w["slug"]]; un = html.unescape; figs = x["figs"] + [""] * (3 - len(x["figs"]))
        wr.writerow([un(w["name"]), w["slug"], w["category"], w["services"], w["year"], w["client"], w["summary"], "<p>" + w["challenge"] + "</p>", "<p>" + w["approach"] + "</p>", "<p>" + w["outcome"] + "</p>",
                     w["r1"], w["r1l"], w["r2"], w["r2l"], w["r3"], w["r3l"], w["quote"], w["quote_by"], w["team"],
                     IMG + w["slug"] + "-1.jpg", IMG + w["slug"] + "-2.jpg", (IMG + w["slug"] + "-3.jpg") if len(x["figs"]) > 2 else "",
                     figs[0], figs[1], figs[2], "; ".join(f"{n} {h}" for n, h in x["palette"]), x["type"], x["tone"], IMG + "marks/" + w["slug"] + ".svg", x["mark"], "true" if i % 2 else "false", "true", i + 1])
print("wrote cms/work-collection.csv")
