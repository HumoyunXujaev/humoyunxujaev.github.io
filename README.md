# humoyun-site

Plain-HTML personal site: 3 languages (EN at root, /ru/, /uz/) × 9 pages
(home, projects, about, 6 resume versions). No JavaScript, ~9 KB per page.

## Edit
All text lives in `content.py`. Change it, then run:

    python3 build.py

The result is written to `site/`. Upload the **contents** of `site/` to any static host.

## Tailor a resume for a vacancy
In `content.py → VARIANTS`, copy a block, give it a new `slug`, then reorder
`entries` and bullet ids (bullets live once in `B`). Rebuild.

## Save a resume as PDF
Open any resume page → Ctrl/Cmd + P → Save as PDF (A4). Navigation is hidden in print.

## Free hosting (any one)
- GitHub Pages: push `site/` contents to a repo → Settings → Pages.
- Cloudflare Pages / Netlify: drag-and-drop the `site/` folder.

## Still to fill in (`PERSON` in content.py)
`telegram`, `instagram`, `github`, `website` — empty values are hidden automatically.
