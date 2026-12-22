# Hasib | حاسب

Free online calculators & tools in Arabic and English.

## Build

```
python3 build.py
```

Output goes to `dist/`. Cloudflare Pages settings: build command `python3 build.py`, output directory `dist`.

Environment variables (optional):
- `SITE_URL` – final site URL (default https://hasib-tools.pages.dev)
- `ADSENSE_CLIENT` – e.g. `ca-pub-1234567890` (adds AdSense script + ads.txt)

## Add a new tool
Add an entry to `TOOLS` in `content.py` and a matching function in `assets/tools.js`.
