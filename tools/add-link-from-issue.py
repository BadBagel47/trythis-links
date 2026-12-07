#!/usr/bin/env python3
"""Add a link to links.json from a quick-save issue (F-003).

Run by .github/workflows/add-link.yml with the issue event payload:
    python3 tools/add-link-from-issue.py "$GITHUB_EVENT_PATH"

Writes `added`, `name` and `message` to $GITHUB_OUTPUT (or prints them locally).
The workflow only calls this for issues opened by the repository owner.
"""
import html
import json
import os
import re
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
LINKS = ROOT / "links.json"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
MAX_NOTE = 140


def sections(body):
    """Issue forms render as '### Label' followed by the value."""
    out, label = {}, None
    for line in (body or "").splitlines():
        m = re.match(r"^###\s+(.*)$", line)
        if m:
            label = m.group(1).strip()
            out[label] = []
        elif label:
            out[label].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}


def clean(value):
    value = (value or "").strip()
    return "" if value == "_No response_" else value


def key(url):
    p = urlparse(url.strip())
    host = (p.hostname or "").lower().removeprefix("www.")
    path = p.path.rstrip("/").lower()
    path = re.sub(r"/(videos|featured|streams|shorts)$", "", path)  # YouTube channel tabs
    return host + path


def site_description(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en"})
        with urllib.request.urlopen(req, timeout=20) as r:
            page = r.read(600_000).decode("utf-8", "replace")
    except Exception:
        return ""
    for pat in (r'<meta[^>]+property="og:description"[^>]+content="([^"]*)"',
                r'<meta[^>]+name="description"[^>]+content="([^"]*)"'):
        m = re.search(pat, page, re.I)
        if m:
            return html.unescape(m.group(1)).strip()
    return ""


def shorten(text):
    text = " ".join(text.split())
    if len(text) <= MAX_NOTE:
        return text
    cut = text[:MAX_NOTE].rsplit(" ", 1)[0].rstrip(",;:-")
    return cut + "…"


def output(**kw):
    target = os.environ.get("GITHUB_OUTPUT")
    lines = []
    for k, v in kw.items():
        v = str(v).replace("\r", "")
        lines.append(f"{k}<<__END__\n{v}\n__END__")
    if target:
        with open(target, "a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
    else:
        print("\n".join(lines))


def main():
    event = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    fields = sections(event["issue"].get("body"))
    url = clean(fields.get("Link URL"))
    name = clean(fields.get("Name"))
    group_name = clean(fields.get("Group"))
    note = clean(fields.get("Card text"))

    data = json.loads(LINKS.read_text(encoding="utf-8"))
    groups = {g["name"]: g["id"] for g in data["groups"]}

    if not re.match(r"^https://[^\s/]+\.[^\s]+$", url):
        return output(added="false", name=name, message=f"The link must start with https:// (got: {url or 'nothing'}).")
    if not name or len(name) > 60:
        return output(added="false", name=name, message="The name is missing or longer than 60 characters.")
    if group_name not in groups:
        return output(added="false", name=name, message=f"Unknown group: {group_name or 'none'}. Valid groups: {', '.join(groups)}.")
    for link in data["links"]:
        if key(link["url"]) == key(url):
            return output(added="false", name=name, message=f"Already on the page as **{link['name']}**.")

    note = shorten(note or site_description(url) or name)
    data["links"].append({"name": name, "url": url, "group": groups[group_name], "note": note})
    LINKS.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    output(added="true", name=name, message=f"Added **{name}** to **{group_name}**:\n\n> {note}\n\nThe page updates in a minute or two.")


if __name__ == "__main__":
    main()
