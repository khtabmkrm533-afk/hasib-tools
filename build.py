#!/usr/bin/env python3
"""Static site generator for Hasib Tools. Run: python3 build.py  -> dist/"""
import os, shutil, json, datetime, glob, importlib.util
from content import PAGES, UI, SITE_NAME, TAGLINE, CONTACT_EMAIL, PUBLISHED

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.environ.get("SITE_URL", "https://hasib-tools.pages.dev").rstrip("/")
ADSENSE_CLIENT = os.environ.get("ADSENSE_CLIENT", "").strip()
OUT = os.path.join(ROOT, "dist")
PRE = {"ar": "", "en": "/en"}
LANGS = ["ar", "en"]
TODAY = datetime.date.today().isoformat()
URLS = []


def load_tools():
    out = []
    for fp in sorted(glob.glob(os.path.join(ROOT, "tools_data", "*.py"))):
        spec = importlib.util.spec_from_file_location("tool_" + os.path.basename(fp)[:-3], fp)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        out.append(m.TOOL)
    return out


TOOLS = load_tools()


def other(l):
    return "en" if l == "ar" else "ar"


def url(l, p):
    return PRE[l] + p


def write(path, content):
    fp = os.path.join(OUT, path.lstrip("/"))
    if path.endswith("/"):
        fp = os.path.join(fp, "index.html")
    os.makedirs(os.path.dirname(fp) or OUT, exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(content)


def layout(l, p, title, desc, body, ld=None, sitemap=True):
    u = UI[l]
    o = other(l)
    full = SITE_NAME[l] + " - " + TAGLINE[l] if p == "/" else title + " | " + SITE_NAME[l]
    canon = SITE + url(l, p)
    if sitemap and l == "ar":
        URLS.append(p)
    ads = ""
    if ADSENSE_CLIENT:
        ads = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + ADSENSE_CLIENT + '" crossorigin="anonymous"></script>'
    ldj = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>" if ld else ""
    return f"""<!doctype html>
<html lang="{l}" dir="{'rtl' if l == 'ar' else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="{l}" href="{canon}">
<link rel="alternate" hreflang="{o}" href="{SITE + url(o, p)}">
<link rel="alternate" hreflang="x-default" href="{SITE + url('ar', p)}">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME[l]}">
<meta name="theme-color" content="#0f766e">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css">
{ads}
{ldj}
</head>
<body>
<header class="top"><div class="wrap">
<a class="logo" href="{url(l, '/')}">{SITE_NAME[l]}<span>.</span></a>
<nav><a href="{url(l, '/')}#tools">{u['tools']}</a><a href="{url(l, '/blog/')}">{u['blog']}</a><a href="{url(l, '/about/')}">{u['about']}</a><a class="lang" href="{url(o, p)}" hreflang="{o}">{u['switch']}</a></nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer><div class="wrap">
<p><a href="{url(l, '/about/')}">{u['about']}</a><a href="{url(l, '/contact/')}">{u['contact']}</a><a href="{url(l, '/privacy/')}">{u['privacy']}</a><a href="{url(l, '/terms/')}">{u['terms']}</a></p>
<p>&copy; {datetime.date.today().year} {SITE_NAME[l]} &mdash; {u['rights']}</p>
</div></footer>
<script src="/assets/tools.js" defer></script>
</body>
</html>
"""


def cards(l, tools):
    items = "".join(
        f"""<a class="card" href="{url(l, '/tools/' + t['slug'] + '/')}"><div class="ic">{t['icon']}</div><h3>{t[l]['name']}</h3><p>{t[l]['short']}</p></a>"""
        for t in tools
    )
    return '<div class="grid">' + items + "</div>"


def build():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"))

    for l in LANGS:
        u = UI[l]
        guides = "".join(f"""<li><a href="{url(l, '/blog/' + t['slug'] + '/')}">{t[l]['guide_title']}</a></li>""" for t in TOOLS)
        body = f"""<section class="hero"><h1>{u['h1']}</h1><p>{u['hero']}</p></section>
<h2 id="tools">{u['all_tools']}</h2>
{cards(l, TOOLS)}
<div class="ad"></div>
<section class="card"><h2>{u['latest']}</h2><ul class="list">{guides}</ul></section>
<section class="sub"><h2>{u['why_t']}</h2><p>{u['why']}</p></section>"""
        ld = {"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME[l], "url": SITE + url(l, "/"), "inLanguage": l}
        write(url(l, "/"), layout(l, "/", SITE_NAME[l], u["meta"], body, ld))

        for idx, t in enumerate(TOOLS):
            d = t[l]
            rel = [TOOLS[(idx + k) % len(TOOLS)] for k in range(1, min(4, len(TOOLS)))]
            how = "".join(f"<li>{s}</li>" for s in d["how"])
            p = "/tools/" + t["slug"] + "/"
            body = f"""<div class="tool"><div class="crumb"><a href="{url(l, '/')}">{u['home']}</a> &rsaquo; {d['name']}</div>
<h1>{d['name']}</h1><p>{d['desc']}</p>
<div class="card">{d['form']}</div>
<div class="ad"></div>
<section class="sub card"><h2>{u['how']}</h2><ol>{how}</ol><p><a class="cta" href="{url(l, '/blog/' + t['slug'] + '/')}">{u['read_guide']}</a></p></section>
<section class="sub"><h2>{u['related']}</h2>{cards(l, rel)}</section></div>"""
            ld = {"@context": "https://schema.org", "@type": "WebApplication", "name": d["name"], "url": SITE + url(l, p),
                  "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "inLanguage": l,
                  "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
            write(url(l, p), layout(l, p, d["name"], d["desc"], body, ld))

            p = "/blog/" + t["slug"] + "/"
            body = f"""<article class="tool"><div class="crumb"><a href="{url(l, '/')}">{u['home']}</a> &rsaquo; <a href="{url(l, '/blog/')}">{u['blog']}</a></div>
<h1>{d['guide_title']}</h1><p class="crumb">{u['updated']}: {t.get('updated', PUBLISHED)}</p>
<p><a class="cta" href="{url(l, '/tools/' + t['slug'] + '/')}">{u['try']} {d['name']}</a></p>
{d['guide']}
<div class="ad"></div>
<p><a class="cta" href="{url(l, '/tools/' + t['slug'] + '/')}">{u['try']} {d['name']}</a></p>
<section class="sub"><h2>{u['related']}</h2>{cards(l, rel)}</section></article>"""
            ld = {"@context": "https://schema.org", "@type": "Article", "headline": d["guide_title"], "description": d["guide_desc"],
                  "datePublished": t.get("published", PUBLISHED), "dateModified": t.get("updated", PUBLISHED), "inLanguage": l,
                  "url": SITE + url(l, p), "author": {"@type": "Organization", "name": SITE_NAME[l]}}
            write(url(l, p), layout(l, p, d["guide_title"], d["guide_desc"], body, ld))

        items = "".join(
            f"""<a class="card" href="{url(l, '/blog/' + t['slug'] + '/')}"><div class="ic">{t['icon']}</div><h3>{t[l]['guide_title']}</h3><p>{t[l]['guide_desc']}</p></a>"""
            for t in TOOLS)
        body = f"""<section class="hero"><h1>{u['blog_h1']}</h1><p>{u['blog_desc']}</p></section><div class="grid">{items}</div>"""
        write(url(l, "/blog/"), layout(l, "/blog/", u["blog_h1"], u["blog_desc"], body))

        if CONTACT_EMAIL:
            contact = f'<a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>'
        else:
            contact = '<a href="https://github.com/khtabmkrm533-afk/hasib-tools/issues" rel="nofollow">GitHub</a>'
        for slug, pg in PAGES.items():
            title, html = pg[l]
            html = html.replace("{contact}", contact).replace("{site}", SITE_NAME[l]).replace("{date}", PUBLISHED)
            p = "/" + slug + "/"
            body = f'<article class="tool"><h1>{title}</h1>{html}</article>'
            write(url(l, p), layout(l, p, title, title + " - " + SITE_NAME[l], body))

    u = UI["ar"]
    body = f"""<section class="hero"><h1>404</h1><p>{u['nf']}</p><p><a class="cta" href="/">{u['home']}</a> <a class="cta" href="/en/">Home</a></p></section>"""
    write("/404.html", layout("ar", "/", "404", u["nf"], body, sitemap=False).replace("<title>" + SITE_NAME["ar"] + " - " + TAGLINE["ar"], "<title>404"))

    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for p in URLS:
        for l in LANGS:
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{SITE + url(x, p)}"/>' for x in LANGS)
            sm.append(f"<url><loc>{SITE + url(l, p)}</loc><lastmod>{TODAY}</lastmod>{alts}</url>")
    sm.append("</urlset>")
    write("/sitemap.xml", "\n".join(sm))
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    if ADSENSE_CLIENT:
        pub = ADSENSE_CLIENT.replace("ca-", "")
        write("/ads.txt", f"google.com, {pub}, DIRECT, f08c47fec0942fa0\n")
    print("Built", len(URLS) * 2, "pages from", len(TOOLS), "tools ->", OUT)


if __name__ == "__main__":
    build()
