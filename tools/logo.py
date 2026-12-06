"""Lumen logo: wordmark outlined from Inter Tight 800 (OFL) so the SVG needs no font."""
import os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
HERE = os.path.dirname(os.path.abspath(__file__))
f = instantiateVariableFont(TTFont(os.environ.get("INTER_TIGHT_TTF", os.path.expanduser("~/Library/Fonts/InterTight-VariableFont_wght.ttf"))), {"wght": 800})
gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
upm = f["head"].unitsPerEm
def word(text, size, x0, base, track=-0.045):
    s = size / upm; x = x0; d = ""
    for ch in text:
        g = cmap[ord(ch)]; pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, base)))
        d += pen.getCommands(); x += hmtx[g][0] * s + track * size
    return d, x
H = 100
d, end = word("lumen", 100, 112, 78)
def logo(ink, accent):
    mark = f'<circle cx="44" cy="50" r="40" fill="{ink}"/><circle cx="62" cy="38" r="17" fill="{accent}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {end+4:.0f} {H}" width="{end+4:.0f}" height="{H}">{mark}<path d="{d}" fill="{ink}"/></svg>'
out = os.path.join(HERE, "..")
open(f"{out}/assets/logo.svg", "w").write(logo("#0B0B0C", "#FF4A1C"))
open(f"{out}/assets/logo-white.svg", "w").write(logo("#FFFFFF", "#FF4A1C"))
open(f"{out}/site/images/lumen-logo.svg", "w").write(logo("#0B0B0C", "#FF4A1C"))
open(f"{out}/site/images/lumen-logo-white.svg", "w").write(logo("#FFFFFF", "#FF4A1C"))
open(f"{out}/site/images/favicon.svg", "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="22" fill="#0B0B0C"/><circle cx="46" cy="54" r="30" fill="#fff"/><circle cx="60" cy="42" r="13" fill="#FF4A1C"/></svg>')
print("ok", end)
