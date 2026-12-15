#!/usr/bin/env python3
"""Fetch a picture for every link in links.json and store it under assets/images/ (F-004).

YouTube channels get the channel avatar (og:image). Other sites get their app icon
(apple-touch-icon, then the largest PNG icon, then og:image). Pictures are saved
locally so visitors never contact the linked sites just by opening the page.

A link may set "icon" to a picture URL, or to a local file such as an own icon in assets/own-icons/,
to use instead (for sites that block automated visits; decision 2026-12-15: draw an own icon then).

Usage:  python3 tools/fetch-images.py            # only links without a picture
        python3 tools/fetch-images.py --force    # refetch all
Needs:  Pillow (pip install pillow). SVG icons are rendered with Node + Playwright
        (Chromium) when available. Not published (tools/ is excluded).
"""
import base64
import io
import json
import re
import subprocess
import sys
import tempfile
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
LINKS = ROOT / "links.json"
OUT = ROOT / "assets" / "images"
SIZE = 160  # px, square; shown at 52-60 px, so sharp on 2x screens
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.geturl(), r.read()


class Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.og = None
        self.icons = []  # (score, href)

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "meta" and "og:image" in (a.get("property", ""), a.get("name", "")) and not self.og:
            self.og = a.get("content")
        if tag == "link":
            rel = a.get("rel", "").lower()
            href = a.get("href")
            if not href:
                return
            m = re.match(r"(\d+)x\d+", a.get("sizes", "")) or re.search(r"(\d+)x\d+", href)
            size = int(m.group(1)) if m else 0
            if "apple-touch-icon" in rel or "apple-icon" in href:
                self.icons.append((1000 + (size or 180), href))
            elif "icon" in rel and ".ico" in href:
                self.icons.append((2, href))  # .ico: usually small, but better than a cropped banner
            elif "icon" in rel:
                self.icons.append((size or 3, href))


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def pick_image(url):
    final, body = get(url)
    head = Head()
    head.feed(body.decode("utf-8", "replace"))
    host = urlparse(final).hostname or ""
    if host.endswith("youtube.com"):
        candidates = [head.og]
    else:
        candidates = [h for _, h in sorted(head.icons, reverse=True)] + ["/favicon.ico", head.og]
    for c in candidates:
        if c:
            return urljoin(final, c)
    return None


RENDER_SVG = r"""
const { chromium } = require('playwright');
(async () => {
  const [svgPath, outPath, size] = process.argv.slice(2);
  const svg = require('fs').readFileSync(svgPath, 'base64');
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +size, height: +size } });
  await p.setContent(`<body style="margin:0;display:grid;place-items:center;height:100vh">
    <img src="data:image/svg+xml;base64,${svg}" style="width:78%;height:78%;object-fit:contain"></body>`);
  await p.screenshot({ path: outPath, omitBackground: true });
  await b.close();
})();
"""


def render_svg(raw):
    with tempfile.TemporaryDirectory() as tmp:
        svg, png, js = (Path(tmp) / n for n in ("in.svg", "out.png", "render.cjs"))
        svg.write_bytes(raw)
        js.write_text(RENDER_SVG)
        subprocess.run(["node", str(js), str(svg), str(png), str(SIZE)], check=True, timeout=60)
        return Image.open(io.BytesIO(png.read_bytes()))


def accent(img):
    """A card colour from the picture: the average of its most colourful pixels, lifted for a dark page."""
    import colorsys
    small = img.convert("RGBA").resize((32, 32))
    pixels = small.get_flattened_data() if hasattr(small, "get_flattened_data") else small.getdata()
    px = [p for p in pixels if p[3] > 128]
    if not px:
        return "#9be4ee"
    scored = sorted(px, key=lambda p: max(p[:3]) - min(p[:3]), reverse=True)[: max(1, len(px) // 4)]
    r, g, b = (sum(p[i] for p in scored) / len(scored) / 255 for i in range(3))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    r, g, b = colorsys.hls_to_rgb(h, min(max(l, 0.6), 0.72), min(s, 0.85) if s > 0.12 else 0.0)
    return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))


def square(img):
    img = img.convert("RGBA")
    w, h = img.size
    s = min(w, h)
    img = img.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s))
    return img.resize((SIZE, SIZE), Image.LANCZOS)


def main():
    force = "--force" in sys.argv
    data = json.loads(LINKS.read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    changed = False
    for link in data["links"]:
        if link.get("image") and not force:
            continue
        try:
            src = link.get("icon") or pick_image(link["url"])  # "icon": optional override when the site blocks us
            if not src:
                print(f"no picture found: {link['name']}")
                continue
            if src.startswith(("http://", "https://", "data:")):
                _, raw = get(src)
            else:  # a local file, e.g. an own icon in assets/own-icons/ when the real one is out of reach
                raw = (ROOT / src).read_bytes()
            pic = render_svg(raw) if raw.lstrip()[:200].lower().find(b"<svg") != -1 else Image.open(io.BytesIO(raw))
            if pic.format == "ICO":
                pic = pic.ico.getimage(max(pic.ico.sizes()))
            img = square(pic)
            rel = f"assets/images/{slug(link['name'])}.webp"
            img.save(ROOT / rel, "WEBP", quality=86, method=6)
            link["image"] = rel
            link.setdefault("color", accent(img))
            changed = True
            print(f"ok: {link['name']} <- {src}")
        except Exception as e:  # keep going; the page falls back to initials
            print(f"failed: {link['name']}: {e}")
    if changed:
        LINKS.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
