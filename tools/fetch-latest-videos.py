#!/usr/bin/env python3
"""Store the latest video of every YouTube channel in links.json (F-005).

For each YouTube link it reads the channel's public feed (no API key), keeps the newest
regular video (Shorts are skipped where YouTube's long-form feed is available), saves its
thumbnail under assets/videos/ and writes `latest` = {id, title, published, image} on the link.
The channel id is looked up once from the channel page and stored as `channel_id`.

Run by .github/workflows/latest-videos.yml on a schedule; can also run locally:
    python3 tools/fetch-latest-videos.py
Needs: Pillow. Prints "changed" on the last line if links.json was updated.
"""
import io
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
LINKS = ROOT / "links.json"
OUT = ROOT / "assets" / "videos"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en", "Cookie": "CONSENT=YES+1"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def channel_id(url):
    page = get(url).decode("utf-8", "replace")
    for pat in (r'<link rel="canonical" href="https://www\.youtube\.com/channel/(UC[\w-]{22})"',
                r'"externalId":"(UC[\w-]{22})"',
                r'<meta itemprop="identifier" content="(UC[\w-]{22})"'):
        m = re.search(pat, page)
        if m:
            return m.group(1)
    raise ValueError("channel id not found")


def newest(feed_url):
    root = ET.fromstring(get(feed_url))
    for entry in root.findall("a:entry", NS):
        vid = entry.findtext("yt:videoId", namespaces=NS)
        if not vid:
            continue
        return {
            "id": vid,
            "title": (entry.findtext("a:title", namespaces=NS) or "").strip(),
            "published": entry.findtext("a:published", namespaces=NS),
        }
    return None


def latest_video(cid):
    # UULF… is the channel's long-form uploads list (no Shorts). Not an official API; fall back if it fails.
    for url in (f"https://www.youtube.com/feeds/videos.xml?playlist_id=UULF{cid[2:]}",
                f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}"):
        try:
            video = newest(url)
            if video:
                return video
        except Exception as e:
            print(f"  feed failed ({url}): {e}")
    return None


THUMB_W = 640  # cards show the thumbnail up to ~460 px wide, so 640 stays sharp on most screens


def save_thumb(video, name):
    img = None
    # sd/hq are 4:3 with black bars; crop the middle 16:9. mq is already 16:9 but only 320 px wide.
    for size in ("sddefault", "hqdefault", "mqdefault"):
        try:
            img = Image.open(io.BytesIO(get(f"https://i.ytimg.com/vi/{video['id']}/{size}.jpg"))).convert("RGB")
            break
        except Exception:
            continue
    if img is None:
        raise ValueError("no thumbnail")
    w, h = img.size
    if h * 16 > w * 9:  # taller than 16:9: crop to the centre
        ch = w * 9 // 16
        img = img.crop((0, (h - ch) // 2, w, (h - ch) // 2 + ch))
    img = img.resize((THUMB_W, THUMB_W * 9 // 16), Image.LANCZOS)
    OUT.mkdir(parents=True, exist_ok=True)
    rel = f"assets/videos/{slug(name)}.webp"
    img.save(ROOT / rel, "WEBP", quality=74, method=6)
    return f"{rel}?v={video['id']}"  # new query string per video, so browsers drop the old picture


def main():
    data = json.loads(LINKS.read_text(encoding="utf-8"))
    changed = False
    for link in data["links"]:
        if "youtube.com/" not in link["url"]:
            continue
        try:
            if not link.get("channel_id"):
                link["channel_id"] = channel_id(link["url"])
                changed = True
            video = latest_video(link["channel_id"])
            if not video:
                print(f"no video: {link['name']}")
                continue
            old = link.get("latest") or {}
            if old.get("id") == video["id"] and old.get("w") == THUMB_W:
                print(f"unchanged: {link['name']}")
                continue
            video["image"] = save_thumb(video, link["name"])
            video["w"] = THUMB_W
            link["latest"] = video
            changed = True
            print(f"new: {link['name']}: {video['title']}")
        except Exception as e:  # keep the last known video; try again next run
            print(f"failed: {link['name']}: {e}")
    if changed:
        LINKS.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("changed" if changed else "unchanged")


if __name__ == "__main__":
    sys.exit(main())
