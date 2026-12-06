"""Puts the real Lumen-designed artwork into the client photos, so the photography matches the identity
systems on the same page:
  - Kestrel cover: the dock sign gets the kestrel-arrow mark, the wordmark and the Pier 3 arrow tile.
  - Kestrel detail: the ticket-hall band gets the four system pictograms (ferries, car ferry, vehicles, walk-on)
    instead of the train and tram icons.
  - Tallow cover: each jar gets the numbered label (tallow / 01 / Cleansing Balm ...), wrapped round the jar.
The artwork is drawn here with the same fonts and colours as tools/marks.py, perspective- or cylinder-warped
onto the surface, re-lit with the surface's own light (text removed) and given the photo's grain.
Run: python3 tools/composite.py   (writes photos-incoming/*-c.jpg; then python3 tools/photos.py)"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import median_filter, gaussian_filter

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..")
SRC = os.path.join(ROOT, "photos-incoming")
INTER = os.environ.get("INTER_TIGHT_TTF", os.path.expanduser("~/Library/Fonts/InterTight-VariableFont_wght.ttf"))
SERIF = os.path.join(ROOT, "assets", "fonts", "InstrumentSerif-Regular.ttf")
SS = 3  # supersampling for the flat artwork


def inter(size, wght):
    f = ImageFont.truetype(INTER, size)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f


def serif(size): return ImageFont.truetype(SERIF, size)


def text(d, xy, s, font, fill, track=0.0, anchor="ls"):
    """Draw text with letter-spacing (track in em). anchor: ls / ms (left or middle, baseline)."""
    x, y = xy
    widths = [d.textlength(c, font=font) for c in s]
    total = sum(widths) + track * font.size * (len(s) - 1)
    if anchor[0] == "m": x -= total / 2
    for c, w in zip(s, widths):
        d.text((x, y), c, font=font, fill=fill, anchor="ls"); x += w + track * font.size
    return total


def coeffs(src, dst):
    """Perspective coefficients mapping output (photo) points dst back to input (art) points src."""
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


def warp(art, quad, size):
    w, h = art.size
    out = art.convert("RGBA").transform(size, Image.PERSPECTIVE, coeffs([(0, 0), (w, 0), (w, h), (0, h)], quad), Image.BICUBIC)
    a = out.getchannel("A").filter(ImageFilter.GaussianBlur(1.2)); out.putalpha(a)
    return out


def surface_light(photo, mask, keep, sigma):
    """Light falling on a surface, measured only on the pixels that are surface (keep), not printed text."""
    L = np.asarray(photo.convert("L"), float) / 255
    k = keep & mask
    num = gaussian_filter(L * k, sigma); den = gaussian_filter(k.astype(float), sigma) + 1e-6
    light = num / den
    ref = np.median(L[k]) if k.any() else 1
    return np.clip(light / ref, 0.55, 1.35)


def finish(photo, layer, light, grain=4.0, blur=0.6, seed=1):
    """Re-light the warped artwork, soften it to the photo's focus, add grain, and composite."""
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    arr = np.asarray(layer, float)
    rgb, a = arr[..., :3], arr[..., 3:] / 255
    rgb = rgb * light[..., None] ** 0.85
    rng = np.random.default_rng(seed)
    rgb = rgb + rng.normal(0, grain, rgb.shape)
    base = np.asarray(photo.convert("RGB"), float)
    out = base * (1 - a) + np.clip(rgb, 0, 255) * a
    return Image.fromarray(out.astype(np.uint8))


def sample(photo, box, dark=True):
    """Median colour of the darker (or lighter) half of a region, i.e. the paint, not the print on it."""
    px = np.asarray(photo.crop(box).convert("RGB"), float).reshape(-1, 3)
    L = px.mean(1); sel = px[L <= np.median(L)] if dark else px[L >= np.median(L)]
    return tuple(int(v) for v in np.median(sel, 0))


def poly_mask(size, quad):
    m = Image.new("L", size, 0); ImageDraw.Draw(m).polygon([tuple(p) for p in quad], fill=255)
    return np.asarray(m) > 127


# ---------------- pictograms (tools/marks.py, redrawn for PIL) ----------------
def kestrel_mark(d, x, y, s, col):
    pts = [(0, 30), (16, 50), (0, 70), (50, 61), (36, 96), (100, 50), (36, 4), (50, 39)]
    d.polygon([(x + px * s / 100, y + py * s / 100) for px, py in pts], fill=col)


def picto(d, kind, x, y, s, navy, mus):
    k = s / 150
    P = lambda a, b: (x + a * k, y + b * k)
    if kind == "ferries": kestrel_mark(d, x + 22 * k, y + 22 * k, s - 44 * k, navy)
    elif kind == "ferry":
        d.polygon([P(20, 92), P(130, 92), P(112, 122), P(38, 122)], fill=navy)
        d.rectangle([P(48, 62), P(104, 86)], fill=navy); d.rectangle([P(64, 40), P(88, 58)], fill=navy)
    elif kind == "car":
        d.polygon([P(22, 96), P(22, 78), P(44, 50), P(106, 50), P(128, 78), P(128, 96)], fill=navy)
        for cx in (48, 102): d.ellipse([P(cx - 13, 104 - 13), P(cx + 13, 104 + 13)], fill=navy)
        d.rectangle([P(54, 58), P(96, 76)], fill=mus)
    elif kind == "walk":
        d.ellipse([P(67, 21), P(93, 47)], fill=navy)
        w = int(13 * k)
        d.line([P(76, 56), P(68, 92), P(52, 124)], fill=navy, width=w, joint="curve")
        d.line([P(68, 92), P(90, 108), P(96, 126)], fill=navy, width=w, joint="curve")
        d.line([P(74, 64), P(100, 82)], fill=navy, width=w)


# ---------------- Kestrel cover: the dock sign ----------------
def kestrel_cover():
    ph = Image.open(os.path.join(SRC, "kestrel-cover.jpg")).convert("RGB")
    S = ph.width / 1000
    quad = [(p[0] * S, p[1] * S) for p in [(129, 81), (538, 137), (541, 590), (138, 647)]]
    navy = sample(ph, tuple(int(v * S) for v in (150, 560, 400, 600)))
    mus = sample(ph, tuple(int(v * S) for v in (200, 478, 380, 520)), dark=False)
    white = (236, 236, 230)
    W, H = 860 * SS, 1100 * SS
    art = Image.new("RGB", (W, H), navy); d = ImageDraw.Draw(art)
    u = SS
    kestrel_mark(d, 70 * u, 64 * u, 180 * u, mus)
    f = inter(178 * u, 700)
    text(d, (62 * u, 430 * u), "Kestrel", f, white, -0.035)
    text(d, (62 * u, 605 * u), "Ferries", f, white, -0.035)
    text(d, (68 * u, 668 * u), "SAN JUAN ISLANDS  ·  FRIDAY HARBOR", inter(30 * u, 500), mus, 0.14)
    d.rectangle([70 * u, 720 * u, 790 * u, 722 * u], fill=tuple(int(c * 0.6 + n * 0.4) for c, n in zip(mus, navy)))
    d.rectangle([70 * u, 790 * u, 300 * u, 1020 * u], fill=mus)
    picto(d, "ferries", 70 * u, 790 * u, 230 * u, navy, mus)
    text(d, (350 * u, 880 * u), "Pier", inter(96 * u, 600), white, -0.02)
    text(d, (345 * u, 1020 * u), "3", inter(170 * u, 700), white, -0.03)
    text(d, (560 * u, 885 * u), "Island Line", inter(40 * u, 500), mus, 0)
    text(d, (560 * u, 935 * u), "Walk-on", inter(40 * u, 500), white, 0)
    art = art.resize((W // SS, H // SS), Image.LANCZOS)
    layer = warp(art, quad, ph.size)
    mask = poly_mask(ph.size, quad)
    L = np.asarray(ph.convert("L"), float)
    keep = L < np.percentile(L[mask], 55)  # the navy paint, not the old white letters or yellow arrow
    light = surface_light(ph, mask, keep, 26 * S)
    out = finish(ph, layer, light, grain=4.5, blur=0.7)
    # the four screws go back on top of the new face
    for sx, sy in [(361, 125), (368, 588), (529, 141), (133, 92)]:
        r = 15 * S; box = (int(sx * S - r), int(sy * S - r), int(sx * S + r), int(sy * S + r))
        m = Image.new("L", (box[2] - box[0], box[3] - box[1]), 0); ImageDraw.Draw(m).ellipse([3, 3, m.width - 3, m.height - 3], fill=255)
        out.paste(ph.crop(box), box[:2], m.filter(ImageFilter.GaussianBlur(2)))
    out.save(os.path.join(SRC, "kestrel-cover-c.jpg"), quality=93)
    print("kestrel-cover-c.jpg", navy, mus)


# ---------------- Kestrel detail: the band's pictograms ----------------
def kestrel_detail():
    ph = Image.open(os.path.join(SRC, "kestrel-detail.jpg")).convert("RGB")
    S = ph.width / 1000
    quad = [(p[0] * S, p[1] * S) for p in [(281, 318), (462, 296), (462, 431), (281, 410)]]
    mus = sample(ph, tuple(int(v * S) for v in (690, 400, 960, 460)), dark=False)
    navy = sample(ph, tuple(int(v * S) for v in (560, 520, 700, 560)))
    tile, gap = 150, 14
    W, H = (4 * tile + 3 * gap + 2 * gap) * SS, (tile + 2 * gap) * SS
    art = Image.new("RGB", (W, H), navy); d = ImageDraw.Draw(art)
    for i, k in enumerate(["ferries", "ferry", "car", "walk"]):
        x, y = (gap + i * (tile + gap)) * SS, gap * SS
        d.rectangle([x, y, x + tile * SS, y + tile * SS], fill=mus)
        picto(d, k, x, y, tile * SS, navy, mus)
    art = art.resize((W // SS, H // SS), Image.LANCZOS)
    # weather it like the tiles beside it: low-frequency grime and a little fading
    a = np.asarray(art, float)
    rng = np.random.default_rng(7)
    grime = gaussian_filter(rng.normal(0, 1, a.shape[:2]), 9); grime = 1 - 0.09 * grime / grime.std()
    a = a * grime[..., None]
    grey = a.mean(2, keepdims=True); a = a * 0.86 + grey * 0.14
    art = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    layer = warp(art, quad, ph.size)
    mask = poly_mask(ph.size, quad)
    L = np.asarray(ph.convert("L"), float)
    keep = L > np.percentile(L[mask], 40)
    light = surface_light(ph, mask, keep, 18 * S)
    out = finish(ph, layer, light, grain=5.0, blur=1.4, seed=2)
    out.save(os.path.join(SRC, "kestrel-detail-c.jpg"), quality=93)
    print("kestrel-detail-c.jpg", mus, navy)


# ---------------- Tallow cover: the numbered labels, wrapped round each jar ----------------
LABELS = [  # 1000-scale: label x0, x1, top, bottom, jar centre and radius, number, product
    (173, 361, 381, 527, 258, 112, "01", "CLEANSING BALM"),
    (416, 582, 380, 519, 484, 104, "02", "BARRIER BALM"),
    (629, 776, 369, 499, 690, 94, "03", "BODY BALM"),
    (839, 927, 381, 487, 877, 54, "", "THE OIL"),
]


def tallow_label(num, product, w, h):
    paper, ochre, bark = (246, 238, 222), (176, 116, 46), (74, 47, 34)
    W, H = w * SS, h * SS
    im = Image.new("RGB", (W, H), paper); d = ImageDraw.Draw(im)
    u = H / 620
    if num:
        text(d, (W / 2, 150 * u), "tallow", serif(int(118 * u)), ochre, -0.01, "ms")
        text(d, (W / 2, 392 * u), num, serif(int(250 * u)), bark, -0.02, "ms")
        text(d, (W / 2, 470 * u), product, inter(int(30 * u), 500), bark, 0.16, "ms")
        d.rectangle([W / 2 - 70 * u, 505 * u, W / 2 + 70 * u, 507 * u], fill=(150, 126, 110))
        text(d, (W / 2, 560 * u), "60 ml  ·  2 fl oz  ·  Bend, Oregon", inter(int(24 * u), 400), bark, 0.04, "ms")
    else:
        text(d, (W / 2, 250 * u), "tallow", serif(int(150 * u)), ochre, -0.01, "ms")
        text(d, (W / 2, 380 * u), product, inter(int(40 * u), 500), bark, 0.16, "ms")
        text(d, (W / 2, 470 * u), "30 ml  ·  1 fl oz", inter(int(32 * u), 400), bark, 0.04, "ms")
    return np.asarray(im.resize((w * 2, h * 2), Image.LANCZOS), float)


def tallow_cover():
    ph = Image.open(os.path.join(SRC, "tallow-cover.jpg")).convert("RGB")
    S = ph.width / 1000
    base = np.asarray(ph, float).copy()
    L = np.asarray(ph.convert("L"), float)
    Hh, Ww = L.shape
    for (x0, x1, t, b, cx, R, num, prod) in LABELS:
        X0, X1, T, B, CX, RR = (v * S for v in (x0, x1, t, b, cx, R))
        th0 = np.arcsin(np.clip((X0 - CX) / RR, -0.999, 0.999)); th1 = np.arcsin(np.clip((X1 - CX) / RR, -0.999, 0.999))
        arc = (th1 - th0) * RR  # flat label width that wraps the visible part
        flat = tallow_label(num, prod, int(arc / S * 3), int((B - T) / S * 3 * 1.0))
        fh, fw = flat.shape[:2]
        ys, xs = np.mgrid[int(T) - 6:int(B) + 7, int(X0):int(X1) + 1]
        th = np.arcsin(np.clip((xs - CX) / RR, -0.999, 0.999))
        uu = (th - th0) / (th1 - th0)
        bulge = (1 - np.cos(th)) * 0.035 * (B - T)  # the label's top and bottom edges curve with the jar
        top, bot = T - bulge * 0.4, B + bulge
        vv = (ys - top) / (bot - top)
        inside = (uu >= 0) & (uu <= 1) & (vv >= 0) & (vv <= 1)
        fx = np.clip(uu * (fw - 1), 0, fw - 1).astype(int); fy = np.clip(vv * (fh - 1), 0, fh - 1).astype(int)
        col = flat[fy, fx]
        # the jar's own light on the label: the old label's brightness with its print removed
        reg = L[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        # light across the jar (per column) and down the label (per row), from the paper only: high percentiles skip the old print
        rows = np.where(inside.any(1))[0]; cols = np.where(inside.any(0))[0]
        r0, r1 = rows.min() + int(4 * S), rows.max() - int(4 * S)
        colp = np.percentile(reg[r0:r1], 80, axis=0); colp = gaussian_filter(colp, 3 * S)
        c0, c1 = cols.min() + int(4 * S), cols.max() - int(4 * S)
        rowp = np.percentile(reg[:, c0:c1], 80, axis=1); rowp = gaussian_filter(rowp, 3 * S)
        shade = (colp[None, :] / np.percentile(colp[c0:c1], 90)) * (rowp[:, None] / np.percentile(rowp[r0:r1], 90))
        shade = np.clip(shade, 0.45, 1.08)
        col = col * shade[..., None] ** 0.9
        alpha = gaussian_filter(inside.astype(float), 0.8)[..., None]
        sub = base[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        sub[:] = sub * (1 - alpha) + gaussian_filter(col, (0.5, 0.5, 0)) * alpha
    rng = np.random.default_rng(3)
    out = np.clip(base + rng.normal(0, 1.5, base.shape), 0, 255).astype(np.uint8)
    Image.fromarray(out).save(os.path.join(SRC, "tallow-cover-c.jpg"), quality=93)
    print("tallow-cover-c.jpg")


ANTON = os.path.join(ROOT, "assets", "fonts", "Anton-Regular.ttf")
ARCHIVO = os.path.join(ROOT, "assets", "fonts", "Archivo[wdth,wght].ttf")


def archivo(size, wdth=125, wght=800):
    f = ImageFont.truetype(ARCHIVO, size)
    try: f.set_variation_by_axes([wght, wdth])  # axis order in this file: weight, width
    except Exception: pass
    return f


def static_bars(d, x0, y0, w, h, seed="98.4", col=(11, 11, 11)):
    """The Static waveform: mirrored bars built from 98.4 MHz (same rule as the site's generator)."""
    hh = 984
    for c in seed: hh = (hh * 31 + ord(c)) & 0xFFFFFFFF
    k1, k2, ph, amp2 = 3 + hh % 5, 7 + (hh >> 3) % 9, (hh % 628) / 100, 0.25 + ((hh >> 7) % 50) / 100
    n = 70
    for i in range(n):
        u = (i + .5) / n; env = np.sin(np.pi * u) ** .55
        v = env * (0.28 + 0.72 * abs(np.sin(u * k1 * 2 * np.pi + ph) * (1 - amp2) + np.sin(u * k2 * 2 * np.pi + ph * 2) * amp2))
        bh = max(2, v * h / 2); x = x0 + i * w / n
        d.rectangle([x, y0 + h / 2 - bh, x + w / n * 0.55, y0 + h / 2 + bh], fill=col)


# ---------------- Static: the poster on the studio wall is the real template ----------------
def static_third():
    ph = Image.open(os.path.join(SRC, "static-fm-third.jpg")).convert("RGB")
    S = ph.width / 1000
    quad = [(p[0] * S, p[1] * S) for p in [(186, 63), (440, 69), (437, 244), (190, 241)]]
    yellow = sample(ph, tuple(int(v * S) for v in (200, 215, 420, 235)), dark=False)
    W, H = 1400 * SS, 980 * SS
    art = Image.new("RGB", (W, H), yellow); d = ImageDraw.Draw(art); u = SS
    text(d, (70 * u, 330 * u), "STATIC 98.4", ImageFont.truetype(ANTON, 300 * u), (14, 14, 14), 0)
    static_bars(d, 70 * u, 400 * u, 1260 * u, 330 * u)
    text(d, (72 * u, 880 * u), "VOLUNTEER-RUN COMMUNITY RADIO", inter(40 * u, 700), (14, 14, 14), 0.08)
    text(d, (1330 * u, 880 * u), "EST. 1987", inter(40 * u, 700), (14, 14, 14), 0.08, "ls") if False else None
    w87 = d.textlength("EST. 1987", font=inter(40 * u, 700)) + 0.08 * 40 * u * 8
    text(d, (1330 * u - w87, 880 * u), "EST. 1987", inter(40 * u, 700), (14, 14, 14), 0.08)
    art = art.resize((W // SS, H // SS), Image.LANCZOS)
    layer = warp(art, quad, ph.size)
    mask = poly_mask(ph.size, quad)
    L = np.asarray(ph.convert("L"), float)
    keep = L > np.percentile(L[mask], 45)
    light = surface_light(ph, mask, keep, 30 * S)
    # the mic arm and cable cross the bottom of the poster: keep them in front
    yy = np.arange(ph.height)[:, None] / S
    occl = mask & (yy > 212) & (L < 105)
    occl = gaussian_filter(occl.astype(float), 1.2) > 0.3
    a = np.asarray(layer, float); a[..., 3] *= ~occl; layer = Image.fromarray(a.astype(np.uint8), "RGBA")
    out = finish(ph, layer, light, grain=3.5, blur=1.0, seed=4)
    out.save(os.path.join(SRC, "static-fm-third-c.jpg"), quality=93)
    print("static-fm-third-c.jpg", yellow)


# ---------------- Kestrel totem: the mark, the wordmark and the chunky arrow tiles ----------------
def kestrel_third():
    ph = Image.open(os.path.join(SRC, "kestrel-third.jpg")).convert("RGB")
    S = ph.width / 1000
    quad = [(p[0] * S, p[1] * S) for p in [(428, 119), (566, 123), (568, 598), (429, 598)]]
    navy = sample(ph, tuple(int(v * S) for v in (440, 420, 560, 470)))
    mus = (214, 160, 62); white = (234, 236, 232)
    W, H = 560 * SS, 1940 * SS
    art = Image.new("RGB", (W, H), navy); d = ImageDraw.Draw(art); u = SS
    kestrel_mark(d, 46 * u, 60 * u, 150 * u, mus)
    f = inter(104 * u, 700)
    text(d, (44 * u, 330 * u), "Kestrel", f, white, -0.035); text(d, (44 * u, 440 * u), "Ferries", f, white, -0.035)
    d.rectangle([46 * u, 500 * u, 514 * u, 503 * u], fill=tuple(int(c * .55 + n * .45) for c, n in zip(mus, navy)))
    rows = [("Boarding", "Gates", "ferries", 1), ("Passenger", "Terminal", "walk", -1), ("Vehicle", "Lanes 1–4", "car", 1)]
    for k, (a1, a2, pic, dirn) in enumerate(rows):
        y = (580 + k * 330) * u
        tx = 46 * u
        d.rectangle([tx, y, tx + 170 * u, y + 170 * u], fill=mus)
        if dirn > 0: picto(d, "ferries", tx, y, 170 * u, navy, mus)
        else:
            # a left arrow: the kestrel arrow mirrored
            pts = [(0, 30), (16, 50), (0, 70), (50, 61), (36, 96), (100, 50), (36, 4), (50, 39)]
            s_ = (170 - 50) * u; ox, oy = tx + 25 * u, y + 25 * u
            d.polygon([(ox + (100 - px) * s_ / 100, oy + py * s_ / 100) for px, py in pts], fill=navy)
        text(d, (250 * u, y + 75 * u), a1, inter(60 * u, 600), white, -0.02)
        text(d, (250 * u, y + 150 * u), a2, inter(60 * u, 600), white, -0.02)
    d.rectangle([46 * u, 1600 * u, 514 * u, 1603 * u], fill=tuple(int(c * .55 + n * .45) for c, n in zip(mus, navy)))
    text(d, (44 * u, 1760 * u), "Pier 3", inter(110 * u, 700), white, -0.03)
    text(d, (48 * u, 1850 * u), "ISLAND LINE  ·  WALK-ON", inter(30 * u, 500), mus, 0.12)
    art = art.resize((W // SS, H // SS), Image.LANCZOS)
    layer = warp(art, quad, ph.size)
    mask = poly_mask(ph.size, quad)
    L = np.asarray(ph.convert("L"), float)
    keep = L < np.percentile(L[mask], 60)
    light = surface_light(ph, mask, keep, 20 * S)
    out = finish(ph, layer, light, grain=4.0, blur=1.0, seed=5)
    out.save(os.path.join(SRC, "kestrel-third-c.jpg"), quality=93)
    print("kestrel-third-c.jpg", navy)


# ---------------- Outset billboard: "62 mi" set wide, as on the board; the bike stays in front ----------------
def outset_cover(lift_png):
    ph = Image.open(os.path.join(SRC, "outset-cover.jpg")).convert("RGB")
    S = ph.width / 1000
    quad = [(p[0] * S, p[1] * S) for p in [(411, 93), (1230, 96), (1230, 504), (412, 503)]]
    paper = sample(ph, tuple(int(v * S) for v in (420, 420, 700, 480)), dark=False)
    ink = (24, 26, 27)
    W, H = 1640 * SS, 816 * SS
    art = Image.new("RGB", (W, H), paper); d = ImageDraw.Draw(art); u = SS
    text(d, (48 * u, 640 * u), "62 mi", archivo(560 * u, 125, 800), ink, -0.03)
    text(d, (52 * u, 120 * u), "Outset", archivo(78 * u, 125, 800), ink, -0.01)
    # the range bar, as on the board
    y = 720 * u; x0, x1 = 52 * u, 1240 * u
    d.rectangle([x0, y - 6 * u, x0 + (x1 - x0) * 62 / 70, y + 6 * u], fill=ink); d.rectangle([x0, y - 1 * u, x1, y + 1 * u], fill=ink)
    for k in range(8):
        xx = x0 + (x1 - x0) * k / 7; d.rectangle([xx - 1.5 * u, y - 16 * u, xx + 1.5 * u, y], fill=ink)
    kx = x0 + (x1 - x0) * 62 / 70; d.ellipse([kx - 20 * u, y - 20 * u, kx + 20 * u, y + 20 * u], fill=paper, outline=ink, width=5 * u)
    art = art.resize((W // SS, H // SS), Image.LANCZOS)
    layer = warp(art, quad, ph.size)
    mask = poly_mask(ph.size, quad)
    L = np.asarray(ph.convert("L"), float)
    keep = L > np.percentile(L[mask], 55)
    light = surface_light(ph, mask, keep, 14 * S)  # small sigma keeps the bike's shadow on the paper
    # the bike: Vision cut-out, found in the photo by matching, kept in front of the new print
    lift = Image.open(lift_png).convert("RGBA"); la = np.asarray(lift, float)
    base = np.asarray(ph, float); best = (1e18, 0, 0)
    gx, gy = int(78 * S), int(362 * S)
    sub = la[::4, ::4]; m = sub[..., 3] > 200
    for dx in range(gx - 24, gx + 25, 2):
        for dy in range(gy - 24, gy + 25, 2):
            win = base[dy:dy + la.shape[0]:4, dx:dx + la.shape[1]:4]
            if win.shape[:2] != m.shape: continue
            e = np.abs(win[m] - sub[..., :3][m]).mean()
            if e < best[0]: best = (e, dx, dy)
    _, bx, by = best
    occl = np.zeros(L.shape, bool)
    occl[by:by + la.shape[0], bx:bx + la.shape[1]] = la[..., 3] > 128
    occl = gaussian_filter(occl.astype(float), 1.0) > 0.5
    a = np.asarray(layer, float); a[..., 3] *= ~occl; layer = Image.fromarray(a.astype(np.uint8), "RGBA")
    out = finish(ph, layer, light, grain=3.0, blur=0.8, seed=6)
    out.save(os.path.join(SRC, "outset-cover-c.jpg"), quality=93)
    print("outset-cover-c.jpg", paper, "bike at", bx, by, round(best[0], 1))


# ---------------- Ledgerline: the designed pay page on the phone in hand ----------------
def ledgerline_detail():
    ph = Image.open(os.path.join(SRC, "ledgerline-detail.jpg")).convert("RGB")
    S = ph.width / 1000
    quad = [(p[0] * S, p[1] * S) for p in [(381, 238), (521, 219), (626, 511), (471, 549)]]
    scr = Image.open(os.path.join(ROOT, "site", "images", "screens", "ledgerline-phone.webp")).convert("RGB")
    w, h = scr.size
    art = scr.resize((w, h), Image.LANCZOS).convert("RGBA")
    m = Image.new("L", (w, h), 0); md = ImageDraw.Draw(m); md.rounded_rectangle([0, 0, w - 1, h - 1], radius=int(w * 0.11), fill=255)
    nd = ImageDraw.Draw(art); nd.rounded_rectangle([w * 0.3, -w * 0.06, w * 0.7, w * 0.075], radius=int(w * 0.05), fill=(8, 8, 8, 255))
    art.putalpha(m)
    layer = warp(art.convert("RGBA"), quad, ph.size)
    # the warp drops alpha outside; keep the rounded-corner alpha by warping it too
    am = m.transform(ph.size, Image.PERSPECTIVE, coeffs([(0, 0), (w, 0), (w, h), (0, h)], quad), Image.BICUBIC)
    la = np.asarray(layer, float); la[..., 3] = np.minimum(la[..., 3], np.asarray(am, float))
    base = np.asarray(ph, float)
    R, G, B = base[..., 0], base[..., 1], base[..., 2]
    skin = (R > G + 12) & (R > B + 22) & (R > 90)
    skin = gaussian_filter(skin.astype(float), 2) > 0.4
    la[..., 3] *= ~skin
    layer = Image.fromarray(la.astype(np.uint8), "RGBA")
    light = np.ones(base.shape[:2]) * 0.97
    out = finish(ph, layer, light, grain=2.5, blur=0.7, seed=7)
    out.save(os.path.join(SRC, "ledgerline-detail-c.jpg"), quality=93)
    print("ledgerline-detail-c.jpg")


if __name__ == "__main__":
    import sys
    kestrel_cover(); kestrel_detail(); tallow_cover()
    static_third(); kestrel_third(); ledgerline_detail()
    lift = sys.argv[1] if len(sys.argv) > 1 else None
    if lift: outset_cover(lift)
