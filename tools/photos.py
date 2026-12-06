"""Converts the photos in ../photos-incoming (Google Flow, Nano Banana) into responsive WebP files in ../site/images.
Run: python3 tools/photos.py"""
import os
from PIL import Image, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "photos-incoming"); OUT = os.path.join(HERE, "..", "site", "images")
WIDTHS = [640, 800, 1080, 1440, 2048]
# source file -> output name (crop ratio w/h or None to keep)
MAP = {
    "kestrel-cover-c.jpg": "kestrel-ferries-1", "kestrel-detail-c.jpg": "kestrel-ferries-2", "kestrel-third-c.jpg": "kestrel-ferries-3",
    "tallow-cover-c.jpg": "tallow-1", "tallow-detail.jpg": "tallow-2", "tallow-third.jpg": "tallow-3",
    "ledgerline-cover.jpg": "ledgerline-1", "ledgerline-detail-c.jpg": "ledgerline-2", "ledgerline-third.jpg": "ledgerline-3",
    "static-fm-cover.jpg": "static-fm-1", "static-fm-third-c.jpg": "static-fm-2",
    "pellham-cover.jpg": "pellham-ross-1", "pellham-detail.jpg": "pellham-ross-2",
    "outset-cover-c.jpg": "outset-1", "outset-detail.jpg": "outset-2",
    "studio.jpg": "studio-1", "studio-table.jpg": "studio-2",
    "team-mara.jpg": "team-mara", "team-theo.jpg": "team-theo", "team-jun.jpg": "team-jun",
}
def main():
    for src, name in MAP.items():
        p = os.path.join(SRC, src)
        if not os.path.exists(p): print("missing", src); continue
        im = ImageOps.exif_transpose(Image.open(p)).convert("RGB")
        for w in WIDTHS:
            if w > im.width: continue
            r = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            r.save(os.path.join(OUT, f"{name}-{w}.webp"), "WEBP", quality=74, method=6)
        im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS).save(os.path.join(OUT, f"{name}.jpg"), "JPEG", quality=82, optimize=True, progressive=True)
        print(name, im.size)
if __name__ == "__main__": main()
