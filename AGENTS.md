# trythis-links – working instructions

> **Global agent rules:** https://raw.githubusercontent.com/BadBagel47/agent-rules/main/AGENTS.md (fallback: the file `AGENTS.md` in the repo `BadBagel47/agent-rules` via GitHub). Read them at the start of every session; they apply before the project rules below. This is a web project, so `WEB.md` in the same repo applies too.
> **Handoff:** `docs/HANDOFF.md` · **Backlog:** `docs/BACKLOG.md` · **Decisions:** the "Decisions" section in `docs/HANDOFF.md`

## What the project is
A structured link page: hand-picked channels and sites in groups. During development it is published on GitHub Pages (https://badbagel47.github.io/trythis-links/); a subdomain of `trythis.one` is parked (F-002). The main site `trythis.one` lives in the separate repo `BadBagel47/trythis.one`; this repo only holds the link page.

## Structure
- `index.html`: the whole page (HTML, CSS and JS in one file, no build step, no dependencies)
- `links.json`: all groups and links; the page renders from it. Add links here.
- `assets/fonts/`: Inter, bundled locally with its OFL licence
- `assets/images/`: card pictures. After adding links, run `python3 tools/fetch-images.py` (needs Pillow) to fetch them. If a site's own icon cannot be fetched, draw an own SVG icon in `assets/own-icons/` and set it as the link's `icon` (decision 2026-12-15).
- `favicon.svg`, `favicon.ico`, `apple-touch-icon.png`, `og-image.jpg`: icons and share image (the share image is a screenshot of the page; retake it after big visual changes). The `og:` URLs point at GitHub Pages and must change if the page moves (F-002).
- `save.html`: the quick-save bookmark page (F-003), published but not linked from the page
- `tools/`: development tools, never published (`fetch-images.py`, `fetch-latest-videos.py`, `add-link-from-issue.py`)
- `.github/ISSUE_TEMPLATE/add-link.yml` + `.github/workflows/add-link.yml`: quick-save. An "Add link" issue opened by the owner is added to `links.json` and published automatically. Keep the template's Group options in sync with the group names in `links.json`.
- `.github/workflows/latest-videos.yml`: every six hours stores each YouTube channel's latest video (`latest` in `links.json`, thumbnails in `assets/videos/`) and fills in missing card pictures
- `.github/workflows/pages.yml`: publishes only the site files (`index.html`, `save.html`, `links.json`, `assets/`, icons and share image) to GitHub Pages on every push to `main`; the two automations start it explicitly
- `.assetsignore`: files Cloudflare must not publish (for later, F-002). Anything new that is not part of the site goes in it in the same commit.

Note: the quick-save and latest-video workflows commit to `main` on their own, so fetch and merge `main` before changing `links.json`.

## Project rules

### Links the owner sends are added directly (approved 2026-11-27)
- When the owner sends links in the chat and they fit an existing group, add them to `links.json`, write a short English card text, run `python3 tools/fetch-images.py`, verify and publish without waiting for "Kör".
- A new group, renaming a group, or any other change to the page follows the normal workflow (backlog + run proposal).
- Check each site's own description before writing the card text; never guess facts.
