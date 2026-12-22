# Hasib | حاسب

Free online calculators & tools in Arabic and English.

## Build

```
python3 build.py
```

Output goes to `dist/`. Cloudflare Pages: build command `python3 build.py`, output directory `dist`.

Optional environment variables:
- `SITE_URL` – final site URL (default https://hasib-tools.pages.dev)
- `ADSENSE_CLIENT` – e.g. `ca-pub-1234567890` (adds AdSense script + ads.txt)

## Structure
- `content.py` – site settings, UI strings, static pages (about, contact, privacy, terms)
- `tools_data/NN_name.py` – one file per tool (`TOOL = {...}`), ordered by file name
- `assets/tools.js` – calculator logic (one function per `data-run` name)

## Add a new tool
Create `tools_data/NN_name.py` with a `TOOL` dict and add its function in `assets/tools.js`.
