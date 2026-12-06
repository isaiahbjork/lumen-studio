"""Identity panels for the six case studies (the "system" figure on each case page).
All type is outlined to SVG paths from OFL fonts, so the files need no web fonts:
Inter Tight (site/fonts), Instrument Serif, Anton, Archivo (assets/fonts, from github.com/google/fonts).
Run: python3 tools/marks.py  ->  site/images/marks/<slug>.svg"""
import os, re, math
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..")
OUT = os.path.join(ROOT, "site", "images", "marks"); os.makedirs(OUT, exist_ok=True)
FD = os.path.join(ROOT, "assets", "fonts")
INTER = os.environ.get("INTER_TIGHT_TTF", os.path.expanduser("~/Library/Fonts/InterTight-VariableFont_wght.ttf"))
if not os.path.exists(INTER): INTER = os.path.join(ROOT, "site", "fonts", "inter-tight.woff2")

_cache = {}
def font(key):
    if key in _cache: return _cache[key]
    if key.startswith("inter"):
        f = instantiateVariableFont(TTFont(INTER), {"wght": int(key[5:])})
    elif key == "serif": f = TTFont(os.path.join(FD, "InstrumentSerif-Regular.ttf"))
    elif key == "anton": f = TTFont(os.path.join(FD, "Anton-Regular.ttf"))
    elif key.startswith("archivo"):
        f = instantiateVariableFont(TTFont(os.path.join(FD, "Archivo[wdth,wght].ttf")), {"wdth": 125, "wght": int(key[7:])})
    _cache[key] = (f.getGlyphSet(), f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm, f["hhea"])
    return _cache[key]

def text(key, s, size, x, base, track=0.0, anchor="start", fill="#000"):
    gs, cmap, hmtx, upm, _ = font(key); sc = size / upm
    w = sum(hmtx[cmap[ord(c)]][0] * sc + track * size for c in s) - track * size
    if anchor == "end": x -= w
    elif anchor == "middle": x -= w / 2
    d = ""
    for c in s:
        g = cmap[ord(c)]; pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, x, base))); d += pen.getCommands()
        x += hmtx[g][0] * sc + track * size
    d = re.sub(r"(\d+\.\d)\d+", r"\1", d)
    return f'<path fill="{fill}" d="{d}"/>', w

def svg(name, w, h, bg, body):
    open(os.path.join(OUT, name + ".svg"), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')
    print("wrote", name, os.path.getsize(os.path.join(OUT, name + ".svg")) // 1024, "KB")

W, H = 1600, 900

# 1. Kestrel Ferries: kestrel-arrow mark, wordmark, pictogram tiles -------------------------------
def kestrel():
    navy, mus, fog = "#14284B", "#E2A72E", "#E9ECEA"
    def mark(x, y, s, col):
        pts = [(0, 30), (16, 50), (0, 70), (50, 61), (36, 96), (100, 50), (36, 4), (50, 39)]
        return '<polygon fill="%s" points="%s"/>' % (col, " ".join(f"{x + px * s / 100:.1f},{y + py * s / 100:.1f}" for px, py in pts))
    b = mark(120, 150, 170, mus)
    t, tw = text("inter700", "Kestrel Ferries", 132, 330, 290, -0.035, fill="#fff"); b += t
    t, _ = text("inter500", "SAN JUAN ISLANDS  ·  SINCE 1974", 22, 334, 345, 0.14, fill=mus); b += t
    tiles = []
    def tile(i, label, draw):
        x, y, s = 120 + i * 403.3, 520, 150
        g = f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{mus}"/>' + draw(x, y, s)
        tt, _ = text("inter500", label, 28, x, y + s + 52, -0.01, fill="#fff")
        return g + tt
    arrow = lambda x, y, s: mark(x + 22, y + 22, s - 44, navy)
    def ferry(x, y, s):
        return (f'<path fill="{navy}" d="M{x+20} {y+92} H{x+130} L{x+112} {y+122} H{x+38} Z"/>'
                f'<rect fill="{navy}" x="{x+48}" y="{y+62}" width="56" height="24"/><rect fill="{navy}" x="{x+64}" y="{y+40}" width="24" height="18"/>')
    def car(x, y, s):
        return (f'<path fill="{navy}" d="M{x+22} {y+96} V{x and y+78} L{x+44} {y+50} H{x+106} L{x+128} {y+78} V{y+96} Z"/>'
                f'<circle fill="{navy}" cx="{x+48}" cy="{y+104}" r="13"/><circle fill="{navy}" cx="{x+102}" cy="{y+104}" r="13"/>'
                f'<rect fill="{mus}" x="{x+54}" y="{y+58}" width="42" height="18"/>')
    def walk(x, y, s):
        return (f'<circle fill="{navy}" cx="{x+80}" cy="{y+34}" r="13"/>'
                f'<path fill="none" stroke="{navy}" stroke-width="13" stroke-linecap="square" stroke-linejoin="miter" d="M{x+76} {y+56} L{x+68} {y+92} L{x+52} {y+124} M{x+68} {y+92} L{x+90} {y+108} L{x+96} {y+126} M{x+74} {y+64} L{x+100} {y+82}"/>')
    b += tile(0, "Ferries", arrow) + tile(1, "Car ferry", ferry) + tile(2, "Vehicles", car) + tile(3, "Walk-on", walk)
    b += f'<rect x="120" y="440" width="1360" height="2" fill="{mus}" opacity=".5"/>'
    svg("kestrel-ferries", W, H, navy, b)

# 2. Tallow: the numbered label system ------------------------------------------------------------
def tallow():
    bg, label, ochre, bark = "#E6D7BD", "#F8F1E4", "#B0742E", "#4A2F22"
    b = ""
    names = [("01", "Cleansing Balm"), ("02", "Barrier Balm"), ("03", "Body Balm")]
    for i, (n, nm) in enumerate(names):
        x, y, w, h = 150 + i * 450, 130, 400, 560
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{label}"/>'
        t, _ = text("serif", "tallow", 84, x + w / 2, y + 140, -0.01, "middle", ochre); b += t
        t, _ = text("serif", n, 230, x + w / 2, y + 380, -0.02, "middle", bark); b += t
        t, _ = text("inter500", nm.upper(), 21, x + w / 2, y + 450, 0.16, "middle", bark); b += t
        b += f'<rect x="{x + 150}" y="{y + 480}" width="100" height="1.5" fill="{bark}" opacity=".5"/>'
        t, _ = text("inter400", "60 ml  ·  2 fl oz  ·  Bend, Oregon", 16, x + w / 2, y + 518, 0.04, "middle", bark); b += t
    t, _ = text("inter500", "ONE STOCK  ·  TWO INKS  ·  ONE NUMBER PER PRODUCT", 20, 800, 800, 0.16, "middle", bark); b += t
    svg("tallow", W, H, bg, b)

# 3. Ledgerline: the "what is owed" home card ---------------------------------------------------
def ledgerline():
    bg, ink, mut, line, paid, over = "#EEF0EC", "#151A1E", "#6A7278", "#DCE0DC", "#2F9E5B", "#D5523A"
    b = ""
    t, _ = text("inter700", "Ledgerline", 44, 120, 140, -0.03, fill=ink); b += t
    b += f'<rect x="76" y="110" width="30" height="5" fill="{ink}"/><rect x="76" y="124" width="30" height="5" fill="{paid}"/>'
    cx, cy, cw, ch = 120, 200, 1360, 600
    b += f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="18" fill="#fff"/><rect x="{cx+.5}" y="{cy+.5}" width="{cw-1}" height="{ch-1}" rx="18" fill="none" stroke="{line}"/>'
    t, _ = text("inter500", "Owed to you", 28, cx + 60, cy + 90, -0.01, fill=mut); b += t
    t, w = text("inter700", "$12,480", 150, cx + 54, cy + 240, -0.04, fill=ink); b += t
    b += f'<circle cx="{cx+70}" cy="{cy+290}" r="9" fill="{paid}"/>'
    t, _ = text("inter500", "Lands Friday, Dec 13, by bank transfer", 28, cx + 92, cy + 300, -0.01, fill=ink); b += t
    rows = [("Fernhill Creative", "INV-0142", "$4,200", "Paid", paid, True), ("Barlow & Co.", "INV-0141", "$6,180", "Due Fri", ink, False), ("Pine Street Studio", "INV-0139", "$2,100", "3 days late", over, False)]
    for i, (client, inv, amt, st, col, fill) in enumerate(rows):
        y = cy + 380 + i * 72
        b += f'<rect x="{cx+60}" y="{y-46}" width="{cw-120}" height="1" fill="{line}"/>'
        t, _ = text("inter500", client, 28, cx + 60, y, -0.01, fill=ink); b += t
        t, _ = text("inter400", inv, 24, cx + 520, y, 0.02, fill=mut); b += t
        t, _ = text("inter500", amt, 28, cx + 980, y, -0.01, "end", ink); b += t
        t, pw = text("inter500", st, 22, 0, 0, 0)
        px = cx + cw - 60 - pw - 36
        b += (f'<rect x="{px}" y="{y-30}" width="{pw+36}" height="40" rx="20" fill="{col if fill else "none"}" stroke="{col}" stroke-width="1.5"/>')
        t, _ = text("inter500", st, 22, px + 18, y - 3, 0, fill="#fff" if fill else col); b += t
    svg("ledgerline", W, H, bg, b)

# 4. Static 98.4: Anton, one yellow, a waveform generated from 98.4 --------------------------------
def static():
    y, k = "#FFD400", "#0B0B0B"
    b = ""
    _, w1 = text("anton", "STATIC", 100, 0, 0); _, w2 = text("anton", "98.4", 100, 0, 0)
    sz = 100 * (1380 - 70) / (w1 + w2)
    t, _ = text("anton", "STATIC", sz, 110, 440, 0.0, fill=k); b += t
    t, _ = text("anton", "98.4", sz, 1490, 440, 0.0, "end", k); b += t
    n, x0, x1, mid = 150, 110, 1490, 640
    step = (x1 - x0) / n
    for i in range(n):
        tt = i / n
        a = abs(math.sin(2 * math.pi * 98.4 * tt * 0.05)) * 0.55 + abs(math.sin(2 * math.pi * 9.84 * tt + 1.3)) * 0.35 + 0.1
        a *= 0.55 + 0.45 * math.sin(math.pi * tt) ** 0.5
        h = 8 + a * 190
        b += f'<rect x="{x0 + i*step:.1f}" y="{mid - h/2:.1f}" width="{step*0.55:.1f}" height="{h:.1f}" fill="{k}"/>'
    t, _ = text("inter700", "VOLUNTEER-RUN COMMUNITY RADIO", 26, 110, 820, 0.08, fill=k); b += t
    t, _ = text("inter700", "EST. 1987", 26, 1490, 820, 0.08, "end", k); b += t
    svg("static-fm", W, H, y, b)

# 5. Pellham & Ross: serif wordmark and the project index -----------------------------------------
def pellham():
    bg, ink, brick, mut = "#EFEBE5", "#26272A", "#8E4A33", "#77736C"
    b = ""
    t, w1 = text("serif", "Pellham ", 170, 110, 250, -0.01, fill=ink); b += t
    t, w2 = text("serif", "&", 170, 110 + w1, 250, 0, fill=brick); b += t
    t, _ = text("serif", " Ross", 170, 110 + w1 + w2, 250, -0.01, fill=ink); b += t
    t, _ = text("inter500", "ARCHITECTS  ·  PITTSBURGH  ·  SINCE 1999", 22, 116, 320, 0.16, fill=mut); b += t
    rows = [("Hill District Library", "Civic", "2023"), ("Strip District Lofts", "Housing", "2022"), ("Allegheny Boathouse", "Recreation", "2021"), ("Point Breeze School", "Education", "2019")]
    for i, (nm, kind, yr) in enumerate(rows):
        yy = 470 + i * 95
        b += f'<rect x="110" y="{yy-62}" width="1380" height="1" fill="{ink}" opacity=".25"/>'
        t, _ = text("inter400", f"0{i+1}", 22, 110, yy, 0, fill=mut); b += t
        t, _ = text("serif", nm, 56, 220, yy, -0.005, fill=ink); b += t
        t, _ = text("inter400", kind, 24, 1100, yy, 0, fill=mut); b += t
        t, _ = text("inter400", yr, 24, 1490, yy, 0, "end", mut); b += t
    b += f'<rect x="110" y="{470 + 4*95 - 62}" width="1380" height="1" fill="{ink}" opacity=".25"/>'
    svg("pellham-ross", W, H, bg, b)

# 6. Outset: one number, set wide -----------------------------------------------------------------
def outset():
    sage, night, conc = "#8FA08A", "#16181A", "#DCD8D0"
    b = ""
    t, w = text("archivo800", "62 mi", 330, 100, 470, -0.03, fill=night); b += t
    t, _ = text("archivo700", "Outset", 62, 104, 160, -0.01, fill=night); b += t
    t, _ = text("inter500", "One charge. Your whole week.", 34, 1500, 158, -0.01, "end", night); b += t
    x0, x1, yb = 104, 1496, 690
    b += f'<rect x="{x0}" y="{yb}" width="{x1-x0}" height="3" fill="{night}"/>'
    for m in range(0, 71, 10):
        x = x0 + (x1 - x0) * m / 70
        b += f'<rect x="{x-1:.1f}" y="{yb-14}" width="2" height="14" fill="{night}"/>'
        t, _ = text("inter400", str(m), 22, x, yb + 44, 0, "middle", night); b += t
    xr = x0 + (x1 - x0) * 62 / 70
    b += f'<rect x="{x0}" y="{yb-6}" width="{xr-x0:.1f}" height="15" fill="{night}"/><circle cx="{xr:.1f}" cy="{yb+1.5}" r="16" fill="{conc}" stroke="{night}" stroke-width="3"/>'
    t, _ = text("inter500", "MILES ON ONE CHARGE, MEASURED ON A REAL COMMUTE", 20, x0, 820, 0.14, fill=night); b += t
    svg("outset", W, H, sage, b)

kestrel(); tallow(); ledgerline(); static(); pellham(); outset()
