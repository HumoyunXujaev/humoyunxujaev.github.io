#!/usr/bin/env python3
"""Builds the static site from content.py into ./site. No dependencies."""
import os, re, json, html, shutil, textwrap, urllib.parse, datetime
from content import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "site")
PHOTO_DIR = os.path.join(HERE, "photos")

def esc(s): return html.escape(s, quote=True)
def t(x, L): return x[L] if isinstance(x, dict) else x

# White by default; dark only when the visitor switches it on (remembered per browser).
CSS = """:root{--fg:#1a1a1a;--bg:#fff;--mute:#555;--line:#d4d4d4;--hov:#f0f0f0;color-scheme:light}
:root[data-theme=dark]{--fg:#ececec;--bg:#121212;--mute:#a3a3a3;--line:#3a3a3a;--hov:#242424;color-scheme:dark}
html{font:19px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--fg);background:var(--bg);-webkit-text-size-adjust:100%}
body{max-width:38rem;margin:0 auto;padding:1.25rem 16px 4rem;background:var(--bg)}
a{color:inherit;text-underline-offset:2px}
h1{font-size:2.1rem;line-height:1.15;margin:1.6rem 0 .35rem}
h2{font-size:.85rem;text-transform:uppercase;letter-spacing:.08em;border-bottom:1px solid var(--fg);padding-bottom:.2rem;margin:2.2rem 0 .8rem}
h3{font-size:1.05rem;margin:1.9rem 0 .15rem}
p,ul{margin:.5rem 0}ul{padding-left:1.25rem}li{margin:.3rem 0;break-inside:avoid}
img{max-width:100%;height:auto;display:block}
.title{font-size:1.15rem;margin:0}
.mute,.meta{color:var(--mute)}.meta{font-size:.85rem;margin:.1rem 0 .3rem}
.row{display:flex;justify-content:space-between;align-items:baseline;gap:0 1rem;flex-wrap:wrap}
.row>:last-child{color:var(--mute);font-size:.9rem;white-space:nowrap}
.job{margin-top:1.3rem}.job ul{margin-top:.3rem}
.sub{margin:.9rem 0 0;padding-left:.8rem;position:relative}.sub::before,blockquote::before{content:"";position:absolute;left:0;top:.15rem;bottom:.15rem;width:3px;border-radius:3px;background:var(--line)}.sub .row>:first-child{font-size:.97rem}
.skills p{margin:.3rem 0}
nav{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:.4rem 1rem;font-size:.9rem;border-bottom:1px solid var(--line);padding-bottom:.6rem}
.ctl{display:flex;align-items:center;gap:.5rem}
.lang{display:flex;border:1px solid var(--line);border-radius:12px;padding:3px}
.lang>*{display:grid;place-items:center;min-width:38px;height:34px;border-radius:8px;font-size:.8rem;font-weight:600;text-decoration:none;color:var(--mute)}
.lang b{background:var(--fg);color:var(--bg)}
#tt{display:grid;place-items:center;width:42px;height:42px;padding:0;color:inherit;background:none;border:1px solid var(--line);border-radius:12px;cursor:pointer}
#tt .ico{width:19px;height:19px}#tt .sun,[data-theme=dark] #tt .moon{display:none}[data-theme=dark] #tt .sun{display:block}
@media (hover:hover){.lang a:hover,#tt:hover{color:var(--fg);background:var(--hov)}}#tt:active{transform:scale(.94)}
:focus-visible{outline:2px solid var(--fg);outline-offset:2px}
.total{display:flex;align-items:baseline;gap:.6rem;margin:.2rem 0 .8rem;font-size:1.15rem}.total b{font-size:3.4rem;line-height:1;letter-spacing:-.03em;font-variant-numeric:tabular-nums}
.ph{display:flex;align-items:baseline;justify-content:space-between;gap:1rem;margin:2.6rem 0 .15rem}.ph h2{all:unset;display:block;font-size:1.15rem;font-weight:700;line-height:1.3}.num{flex:none;font-size:.85rem;color:var(--mute);font-variant-numeric:tabular-nums}
.proj{scroll-margin-top:1rem}.proj:target{background:none}.proj:target h2{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px}a{border-radius:6px}
.rail{border:0;padding:0;gap:0;flex-wrap:nowrap;position:fixed;z-index:2;top:50%;right:3px;transform:translateY(-50%);display:flex;flex-direction:column;align-items:flex-end;opacity:0;visibility:hidden;transition:opacity .25s,visibility .25s;pointer-events:none}
.rail.on{opacity:1;visibility:visible}
.rail a{display:flex;align-items:center;height:14px;text-decoration:none;font-size:.8rem;white-space:nowrap}
.rail i{display:block;width:11px;height:2px;border-radius:2px;background:var(--mute);opacity:.5;transform:scaleX(.4);transform-origin:100% 50%;transition:transform .25s,opacity .25s,background .25s}
.rail .d1 i{transform:scaleX(.6)}.rail .d0 i{transform:none;height:4px;opacity:1;background:var(--fg)}.rail a span{display:none}
.now{position:fixed;z-index:2;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));padding:.3rem .7rem;border-radius:12px;background:var(--fg);color:var(--bg);font-size:.85rem;font-weight:600;font-variant-numeric:tabular-nums;opacity:0;transform:translateY(8px);transition:opacity .25s,transform .25s;pointer-events:none}.now.on{opacity:1;transform:none}
@media (min-width:960px){.rail{right:auto;left:calc(50% + 20.5rem);align-items:flex-start;pointer-events:auto}.rail a{height:20px;gap:.6rem}.rail i{width:36px;transform-origin:0 50%;transform:scaleX(.3)}.rail .d2 i{transform:scaleX(.42)}.rail .d1 i{transform:scaleX(.62)}.rail .d0 span{display:block;font-weight:600;font-variant-numeric:tabular-nums}.rail a:hover i{opacity:1;background:var(--fg)}.now,.rail em{display:none}}
@media (min-width:1200px){.rail em{display:inline;font-style:normal;font-weight:400;color:var(--mute);margin-left:.5rem}.rail a:hover span{display:block}}
@media (prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}}@media (prefers-reduced-motion:reduce){.rail *,.rail,.now{transition:none}}
.head{display:flex;gap:1.25rem;align-items:center}.head img{width:112px;height:112px;object-fit:cover;flex:none;border-radius:20px}
.btns{display:flex;flex-wrap:wrap;gap:.55rem;margin:1.4rem 0 1.2rem}
.plain{list-style:none;padding:0}.plain li{display:flex;align-items:center;gap:.6rem;margin:.35rem 0}.ico{width:1.05em;height:1.05em;flex:none;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.tech p{margin:.45rem 0}blockquote{margin:1.6rem 0;padding:.2rem 0 .2rem 1.1rem;position:relative}blockquote::before{width:4px;background:var(--fg)}blockquote p{font-size:1.25rem;font-weight:600;margin:0}blockquote footer{font-size:.85rem;color:var(--mute);margin:.3rem 0 0;padding:0;border:0}h3[id]{scroll-margin-top:1rem}.pr{padding-left:1.4rem}.pr li{margin:.55rem 0}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:.5rem;box-sizing:border-box;min-height:46px;padding:.5rem .8rem;font-size:.95rem;border:1px solid var(--line);border-radius:12px;text-decoration:none;font-weight:600;line-height:1.25;transition:background .15s,transform .1s}.btn:active{transform:scale(.97)}@media (hover:hover){.btn:hover{background:var(--hov)}.btn.solid:hover{background:var(--fg);opacity:.86}}
.btn.solid{background:var(--fg);color:var(--bg);border-color:var(--fg)}
.contacts{font-size:.95rem}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(7.2rem,1fr));gap:0 .8rem;border:1px solid var(--line);border-radius:14px;padding:.3rem 1rem;margin:1.6rem 0}
.facts div{padding:.7rem 0}.facts b{display:block;font-size:1.6rem;line-height:1.2}.facts span{display:block;line-height:1.4;font-size:.85rem;color:var(--mute)}
.gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(11rem,1fr));gap:.6rem;margin:1.2rem 0}.gallery img{border-radius:14px;width:100%;aspect-ratio:4/5;object-fit:cover}
figure{margin:0}figcaption{font-size:.85rem;color:var(--mute);margin-top:.3rem}
footer{margin-top:3rem;padding-top:.8rem;border-top:1px solid var(--line);font-size:.85rem;color:var(--mute)}
@media (max-width:520px){.row>:last-child{white-space:normal}.btns .btn{flex:1 1 auto}html{font-size:17.5px}h1{font-size:1.8rem}.head img{width:84px;height:84px}}
@media print{:root,:root[data-theme=dark]{--fg:#000;--bg:#fff;--mute:#333;--line:#999}html{font-size:10pt;line-height:1.38}body{max-width:none;padding:0}.noprint{display:none!important}a{text-decoration:none}h1{margin-top:0;font-size:21pt}h2{margin:1rem 0 .45rem}.job{margin-top:.8rem}.sub{margin-top:.55rem}.sub{position:static;border-left:2px solid var(--line)}.sub::before{display:none}@page{size:A4;margin:11mm 13mm}}"""

HEAD_JS = "try{if(localStorage.getItem('theme')==='dark')document.documentElement.dataset.theme='dark'}catch(e){}"
TOGGLE_JS = ("var d=document.documentElement,k=d.dataset.theme==='dark'?'light':'dark';"
             "if(k==='dark')d.dataset.theme='dark';else delete d.dataset.theme;"
             "try{localStorage.setItem('theme',k)}catch(e){}")

# Projects page: shows which project is on screen (3 / 17) next to the text.
RAIL_JS = """(function(){var P=[].slice.call(document.querySelectorAll('.proj')),r=document.querySelector('.rail'),A=[].slice.call(r.children),w=document.querySelector('.now'),c=-1,q=0;
function f(){q=0;var i=-1,h=innerHeight;P.forEach(function(p,k){if(p.getBoundingClientRect().top<h*.4)i=k});
if(i>=0&&scrollY+h>=document.documentElement.scrollHeight-4)i=P.length-1;
if(i===c)return;c=i;r.classList.toggle('on',i>=0);w.classList.toggle('on',i>=0);if(i<0)return;w.textContent=(i+1)+' / '+P.length;
A.forEach(function(a,k){var d=Math.abs(k-i);a.className=d<3?'d'+d:'';d?a.removeAttribute('aria-current'):a.setAttribute('aria-current','true')})}
function s(){q||(q=requestAnimationFrame(f))}addEventListener('scroll',s,{passive:true});addEventListener('resize',s);f()})()"""

# Simple stroke icons (Feather, MIT licence), coloured by the text colour.
ICONS = {
 "sun": '<circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 "moon": '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
 "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
 "email": '<path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/>',
 "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/>',
 "telegram": '<line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/>',
 "instagram": '<rect x="2" y="2" width="20" height="20" rx="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/>',
 "github": '<path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"/>',
 "briefcase": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
 "website": '<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
}

def icon(name):
    return f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

def contact_items(L):
    """(key, label, shown text, href) in display order; empty links are skipped."""
    P = PERSON
    items = [("phone", t(UI["phone"], L), P["phone"], P["phone_href"]),
             ("email", "Email", P["email"], "mailto:" + P["email"])]
    for key, label in [("linkedin", "LinkedIn"), ("telegram", "Telegram"), ("instagram", "Instagram"),
                       ("github", "GitHub"), ("website", "Website")]:
        if P[key]:
            shown = P[key].replace("https://", "").replace("http://", "").replace("www.", "").rstrip("/")
            items.append((key, label, shown, P[key]))
    return items

def img_src(L, name):
    return ("" if L == "en" else "../") + "img/" + name

def url(L, name):
    path = FOLDER[L] + ("" if name == "index.html" else name)
    return f"{SITE_URL}/{path}"

PAGES = []   # every built page, for sitemap.xml

def person_ld(L):
    P = PERSON
    same = [P[k] for k in ("linkedin", "github", "instagram", "telegram") if P[k]]
    return {
        "@context": "https://schema.org", "@type": "Person",
        "name": t(P["name"], "en"), "alternateName": [n for n in NAME_VARIANTS if n != t(P["name"], "en")],
        "url": SITE_URL + "/", "email": "mailto:" + P["email"], "telephone": P["phone"].replace(" ", ""),
        "jobTitle": t(HEADLINE, L),
        "description": t(SUMMARY_HOME, L),
        "address": {"@type": "PostalAddress", "addressLocality": "Tashkent", "addressCountry": "UZ"},
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "Inha University in Tashkent"},
        "worksFor": {"@type": "Organization", "name": "Capibara Solutions", "url": P["studio"]},
        "knowsLanguage": ["en", "ru", "uz"],
        "knowsAbout": ["Go", "Python", "Kotlin", "FastAPI", "Django", "gRPC", "PostgreSQL", "Microservices",
                       "Machine learning", "Android", "Next.js", "Backend development"],
        "sameAs": same,
        **({"image": f"{SITE_URL}/img/{SITE_PORTRAIT}"} if SITE_PORTRAIT else {}),
    }

def crumbs_ld(L, name, title):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t(PERSON["name"], L), "item": url(L, "index.html")},
        {"@type": "ListItem", "position": 2, "name": title, "item": url(L, name)}]}

def page_ld(L, name, title, desc):
    """Structured data: who the site is about, and the project list."""
    who = person_ld(L)
    who["@id"] = SITE_URL + "/#person"
    who.pop("@context")
    ctx = "https://schema.org"
    if name in ("index.html", "about.html"):
        out = [{"@context": ctx, "@type": "ProfilePage", "url": url(L, name), "name": title, "description": desc, "inLanguage": L, "mainEntity": who}]
        if name == "index.html":
            out.append({"@context": ctx, "@type": "WebSite", "url": SITE_URL + "/", "name": t(PERSON["name"], L),
                        "alternateName": NAME_VARIANTS, "inLanguage": LANGS, "publisher": {"@id": who["@id"]}})
            return out
    elif name == "projects.html":
        items = [{"@type": "ListItem", "position": i, "item": {
                    "@type": "CreativeWork", "name": t(p["name"], L), "description": t(p["what"], L),
                    "url": p.get("link") or url(L, name) + "#" + p["id"], "keywords": p["stack"].replace(" · ", ", "),
                    "contributor": {"@type": "Person", "@id": who["@id"], "name": who["name"]}}}
                 for i, p in enumerate(PROJECTS, 1)]
        out = [{"@context": ctx, "@type": "CollectionPage", "url": url(L, name), "name": title, "description": desc, "inLanguage": L,
                "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items}}]
    else:
        out = []
    return out + [crumbs_ld(L, name, title)]

def seo_head(L, name, title, desc):
    PAGES.append(name) if L == "en" else None
    alts = "".join(f'<link rel="alternate" hreflang="{x}" href="{url(x, name)}">' for x in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{url("en", name)}">'
    loc = {"en": "en_US", "ru": "ru_RU", "uz": "uz_UZ"}
    og = [("og:type", "profile" if name in ("index.html", "about.html") else "website"), ("og:title", title),
          ("og:description", desc), ("og:url", url(L, name)), ("og:site_name", t(PERSON["name"], L)), ("og:locale", loc[L])]
    og += [("og:locale:alternate", loc[x]) for x in LANGS if x != L]
    og += [("og:image", f"{SITE_URL}/assets/share.png"), ("og:image:width", "1200"), ("og:image:height", "630"), ("og:image:alt", t(PERSON["name"], L))]
    metas = "".join(f'<meta property="{k}" content="{esc(v)}">' for k, v in og)
    metas += '<meta name="twitter:card" content="summary_large_image"><meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">'
    ld = "".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False).replace("</", "<\\/") + "</script>"
                 for x in page_ld(L, name, title, desc))
    ico = ("" if L == "en" else "../") + "assets/icon.svg"
    return (f'<link rel="canonical" href="{url(L, name)}">{alts}{metas}<link rel="icon" href="{ico}" type="image/svg+xml">'
            f'<meta name="author" content="{esc(t(PERSON["name"], L))}">{ld}')

def page(L, name, title, desc, body):
    pre = "" if L == "en" else "../"
    langs = "".join(
        f'<b aria-current="true">{x.upper()}</b>' if x == L else f'<a href="{pre}{FOLDER[x]}{name}" hreflang="{x}" lang="{x}">{x.upper()}</a>'
        for x in LANGS)
    nav = (f'<nav class="noprint"><span><a href="index.html">{t(UI["home"],L)}</a> · '
           f'<a href="projects.html">{t(UI["projects"],L)}</a> · <a href="about.html">{t(UI["about"],L)}</a></span>'
           f'<span class="ctl"><span class="lang" role="group" aria-label="{esc(t(UI["lang"],L))}">{langs}</span><button id="tt" type="button" title="{esc(t(UI["theme"],L))}" '
           f'aria-label="{esc(t(UI["theme"],L))}" onclick="{TOGGLE_JS}">{icon("sun")}{icon("moon")}</button></span></nav>')
    loaded = esc(t(UI["loaded"], L))
    foot = (f'<footer class="noprint">© 2026 {esc(t(PERSON["name"],L))}. {t(UI["footer"],L)}<br>'
            f'{esc(t(UI["weight"],L))}<span id="lt" data-t="{loaded}">.</span></footer>'
            "<script>addEventListener('load',function(){var e=document.getElementById('lt'),"
            "n=performance.getEntriesByType('navigation')[0];"
            "e.textContent=e.dataset.t.replace('{ms}',Math.max(1,Math.round(n&&n.loadEventStart?n.loadEventStart:performance.now())))})</script>")
    doc = (f'<!doctype html><html lang="{L}"><head><meta charset="utf-8">'
           f'<meta name="viewport" content="width=device-width,initial-scale=1">'
           f"<title>{esc(title)}</title><meta name=\"description\" content=\"{esc(desc)}\">" + seo_head(L, name, title, desc) +
           f"<script>{HEAD_JS}</script><style>{CSS}</style></head>"
           f"<body>{nav}<main>{body}</main>{foot}</body></html>\n")
    doc = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', doc)
    doc = doc.replace('class="ico" viewBox="0 0 24 24" aria-hidden="true">' + ICONS["sun"], 'class="ico sun" viewBox="0 0 24 24" aria-hidden="true">' + ICONS["sun"])
    doc = doc.replace('class="ico" viewBox="0 0 24 24" aria-hidden="true">' + ICONS["moon"], 'class="ico moon" viewBox="0 0 24 24" aria-hidden="true">' + ICONS["moon"])
    kb = max(1, round(len(doc.encode("utf-8")) / 1024))
    doc = doc.replace("{kb}", str(kb))
    path = os.path.join(OUT, FOLDER[L], name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(doc)

def rich(x, L, base=""):
    """Escape text and turn [[label|target]] into links. '#id' targets point at the projects page."""
    def link(m):
        href = m.group(2)
        if href.startswith("#"):
            href = base + href
        return f'<a href="{href}">{m.group(1)}</a>'
    return re.sub(r"\[\[(.+?)\|(.+?)\]\]", link, esc(t(x, L)))

def ul(ids, L):
    return "<ul>" + "".join(f"<li>{esc(t(B[i], L))}</li>" for i in ids) + "</ul>"

IMG_EXT = (".jpg", ".jpeg", ".png", ".webp")
PORTRAIT_NAMES = ("me", "portrait", "avatar", "photo")
SITE_PORTRAIT, SITE_PHOTOS = "", []   # filled by prepare_photos(): (file, caption, w, h)

def prepare_photos():
    """Copies photos from site-src/photos into site/img, rotated and resized for the web."""
    global SITE_PORTRAIT, SITE_PHOTOS
    if not os.path.isdir(PHOTO_DIR):
        return
    files = sorted(f for f in os.listdir(PHOTO_DIR) if f.lower().endswith(IMG_EXT))
    portrait = PORTRAIT or next((f for f in files if os.path.splitext(f)[0].lower() in PORTRAIT_NAMES), "")
    gallery = [p[0] if isinstance(p, tuple) else p for p in PHOTOS] or [f for f in files if f != portrait]
    os.makedirs(os.path.join(OUT, "img"), exist_ok=True)
    try:
        from PIL import Image, ImageOps
    except ImportError:
        Image = None
    def save(f, size, square):
        src = os.path.join(PHOTO_DIR, f)
        if Image is None:
            shutil.copy(src, os.path.join(OUT, "img", f)); return f, 0, 0
        im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        im = ImageOps.fit(im, (size, size)) if square else im
        im.thumbnail((size, size))
        out = os.path.splitext(f)[0] + ".jpg"
        im.save(os.path.join(OUT, "img", out), "JPEG", quality=82, optimize=True, progressive=True)
        return out, im.width, im.height
    if portrait:
        SITE_PORTRAIT = save(portrait, 336, True)[0]
    for f in gallery:
        out, w, h = save(f, 1400, False)
        cap = dict(CAPTIONS).get(f) or next((p[1] for p in PHOTOS if isinstance(p, tuple) and p[0] == f), "")
        SITE_PHOTOS.append((out, cap, w, h))
    print(f"Photos: portrait={'yes' if portrait else 'no'}, gallery={len(SITE_PHOTOS)}")
    if not files:
        print("No photos found. Put .jpg/.png/.webp files into site-src/photos/ (not site/img, it is rebuilt).")

def heading(L, title_html):
    name = f"<h1>{esc(t(PERSON['name'],L))}</h1>{title_html}"
    if SITE_PORTRAIT:
        return (f'<div class="head"><img src="{img_src(L, SITE_PORTRAIT)}" width="112" height="112" '
                f'alt="{esc(t(PERSON["name"],L))}"><div>{name}</div></div>')
    return name

def seo_text(L, name):
    title, desc = SEO[name]
    return t(title, L), t(desc, L).replace("{n}", str(len(PROJECTS)))

def short(x, n=158):
    """Cuts a summary at a word boundary so search engines show it whole."""
    return x if len(x) <= n else x[:n - 1].rsplit(" ", 1)[0].rstrip(" ,;:.(") + "…"

# ── Home ─────────────────────────────────────────────────────
def build_home(L):
    P = PERSON
    subj = urllib.parse.quote(t(UI["mail_subject"], L))
    contacts = "".join(f'<li>{icon(k)}<span>{esc(lbl)}: <a href="{esc(href)}">{esc(shown)}</a></span></li>'
                       for k, lbl, shown, href in contact_items(L))
    tg = (f'<a class="btn" href="{P["telegram"]}">{icon("telegram")}{esc(t(UI["chat"],L))}</a>' if P["telegram"] else "")
    tech = "".join(f"<p><b>{esc(t(k,L))}:</b> {esc(t(v,L))}</p>" for k, v in TECH)
    resumes = "".join(
        f'<li><a href="resume-{v["slug"]}.html">{esc(t(v["label"],L))}</a>. {esc(t(v["desc"],L))}</li>'
        for v in VARIANTS)
    hl = "".join(f"<li>{esc(t(h,L))}</li>" for h in HIGHLIGHTS)
    pr = "".join(f"<li><b>{esc(t(a,L))}</b> {rich(c, L, 'projects.html')}</li>" for a, c in PRINCIPLES)
    body = (heading(L, f"<p class=\"title\">{esc(t(HEADLINE,L))}</p>")
            + f"<p class=\"mute\">{esc(t(P['location'],L))} · {esc(t(UI['open'],L))}</p>"
            f'<div class="btns"><a class="btn solid" href="mailto:{P["email"]}?subject={subj}">{icon("email")}{esc(t(UI["hire"],L))}</a>{tg}'
            f'<a class="btn" href="{P["studio"]}" title="{esc(t(UI["order_title"],L))}">{icon("briefcase")}{esc(t(UI["order"],L))}</a></div>'
            f"<p>{esc(t(SUMMARY_HOME,L))}</p>"
            f"<h2>{t(UI['contacts'],L)}</h2><ul class=\"plain\">{contacts}</ul>"
            f"<h2>{t(UI['resumes'],L)}</h2><ul>{resumes}</ul><p class=\"mute\">{esc(t(UI['resumes_note'],L))} <a href=\"resume.txt\">{esc(t(UI['txt'],L))}</a>.</p>"
            f"<h2>{t(UI['highlights'],L)}</h2><ul>{hl}</ul>"
            f"<h2>{t(UI['principles'],L)}</h2><ol class=\"pr\">{pr}</ol>"
            f"<h2>{t(UI['tech'],L)}</h2><div class=\"tech\">{tech}</div>"
            f'<p><a href="projects.html">{t(UI["projects"],L)}</a> · <a href="about.html">{t(UI["about"],L)}</a></p>'
            f'<p class="mute" style="font-size:.85rem">{esc(t(ALSO_KNOWN,L))}: {esc(", ".join(NAME_VARIANTS))}.</p>')
    page(L, "index.html", *seo_text(L, "index.html"), body)

# ── Resume ───────────────────────────────────────────────────
def build_resume(L, v):
    P = PERSON
    contacts = " · ".join([esc(t(P["location"], L))] +
                          [f'<a href="{esc(h)}">{esc(s)}</a>' for _, _, s, h in contact_items(L)])
    jobs = ""
    for eid, over, items in v["entries"]:
        e = {**E[eid], **over}
        jobs += (f'<div class="job"><div class="row"><span><b>{esc(t(e["company"],L))}</b> · {esc(t(e["about"],L))}</span>'
                 f'<span>{esc(t(e["dates"],L))}</span></div>'
                 f'<div class="row"><i>{esc(t(e["role"],L))}</i><span>{esc(t(e["place"],L))}</span></div>')
        if e["stack"]:
            jobs += f'<p class="meta">{esc(e["stack"])}</p>'
        if items and isinstance(items[0], tuple):          # umbrella entry with sub-projects
            for sub in items:
                sid, ids = sub[0], sub[1]
                se = {**E[sid], **(sub[2] if len(sub) > 2 else {})}
                jobs += (f'<div class="sub"><div class="row"><span><b>{esc(t(se["company"],L))}</b> · {esc(t(se["about"],L))}</span>'
                         f'<span>{esc(t(se["dates"],L))}</span></div><p class="meta">{esc(se["stack"])}</p>{ul(ids, L)}</div>')
        else:
            jobs += ul(items, L)
        jobs += "</div>"
    skills = "".join(f"<p><b>{esc(t(k,L))}:</b> {esc(t(val,L))}</p>" for k, val in v["skills"])
    others = " · ".join(f'<a href="resume-{o["slug"]}.html">{esc(t(o["label"],L))}</a>'
                        for o in VARIANTS if o is not v)
    ed = EDUCATION
    body = (f"<h1>{esc(t(P['name'],L))}</h1><p class=\"title\">{esc(t(v['title'],L))}</p>"
            f"<p class=\"contacts\">{contacts}</p>"
            f"<p class=\"noprint mute\">{esc(t(UI['print'],L))} {t(UI['other_versions'],L)}: {others}</p>"
            f"<h2>{t(UI['summary'],L)}</h2><p>{esc(t(v['summary'],L))}</p>"
            f"<h2>{t(UI['experience'],L)}</h2>{jobs}"
            f"<h2>{t(UI['skills'],L)}</h2><div class=\"skills\">{skills}</div>"
            f"<h2>{t(UI['education'],L)}</h2><div class=\"row\"><span><b>{esc(t(ed['school'],L))}</b></span>"
            f"<span>{esc(t(ed['dates'],L))}</span></div><p>{esc(t(ed['degree'],L))}</p>"
            f"<h2>{t(UI['languages'],L)}</h2><p>{esc(t(RESUME_LANGS,L))}</p>")
    page(L, f"resume-{v['slug']}.html", f"{t(P['name'],L)} | {t(v['title'],L)}", short(t(v["summary"], L)), body)

# ── Projects ─────────────────────────────────────────────────
def build_projects(L):
    n = len(PROJECTS)
    subj = urllib.parse.quote(t(UI["invite_subject"], L))
    label = ru_projects(n) if L == "ru" else t(PROJECT_COUNT, L)
    out = (f"<h1>{t(UI['projects'],L)}</h1><p class=\"total\"><b>{n}</b><span>{esc(label)}</span></p>"
           f"<p>{esc(t(UI['invite'],L))}</p>"
           f'<div class="btns noprint"><a class="btn solid" href="{PERSON["telegram"]}">{icon("telegram")}{esc(t(UI["chat"],L))}</a>'
           f'<a class="btn" href="mailto:{PERSON["email"]}?subject={subj}">{icon("email")}{esc(t(UI["hire"],L))}</a></div>')
    rail = ""
    for i, p in enumerate(PROJECTS, 1):
        name = esc(t(p["name"], L))
        rail += f'<a href="#{p["id"]}" aria-label="{i} / {n}: {name}"><i></i><span>{i} / {n}<em>{name}</em></span></a>'
        out += (f'<section class="proj" id="{p["id"]}"><div class="ph"><h2>{name}</h2><span class="num" aria-hidden="true">{i} / {n}</span></div>'
                f'<div class="row"><span>{esc(t(p["role"],L))}</span><span>{esc(t(p["dates"],L))}</span></div>'
                f'<p>{esc(t(p["what"],L))}</p><p class="meta">{esc(p["stack"])}</p>{ul(p["bullets"], L)}')
        if p.get("link"):
            out += f'<p><a href="{esc(p["link"])}">{esc(p["link"].split("//")[1].rstrip("/"))}</a></p>'
        out += "</section>"
    out += (f'<nav class="rail noprint" aria-label="{esc(t(UI["projects"],L))}">{rail}</nav><div class="now noprint" aria-hidden="true"></div>'
            f"<script>{RAIL_JS}</script>")
    page(L, "projects.html", *seo_text(L, "projects.html"), out)

# ── About ────────────────────────────────────────────────────
def build_about(L):
    out = heading(L, "") + f"<p>{esc(t(ABOUT_INTRO,L))}</p>"
    out += '<div class="facts">' + "".join(
        f"<div><b>{esc(t(big,L))}</b><span>{esc(t(small,L))}</span></div>" for big, small in FACTS) + "</div>"
    if SITE_PHOTOS:
        out += '<div class="gallery">' + "".join(
            f'<figure><img src="{img_src(L, f)}" loading="lazy" decoding="async" alt="{esc(t(c,L) if c else t(PERSON["name"],L))}"'
            + (f' width="{w}" height="{h}"' if w else "") + ">"
            + (f"<figcaption>{esc(t(c,L))}</figcaption>" if c else "") + "</figure>"
            for f, c, w, h in SITE_PHOTOS) + "</div>"
    for head, kind, items in ABOUT:
        if head:
            out += f"<h2>{esc(t(head,L))}</h2>"
        if kind == "quote":
            out += f'<blockquote><p>{rich(items[0], L)}</p><footer>{rich(items[1], L)}</footer></blockquote>'
        elif kind == "p":
            out += "".join(f"<p>{rich(i, L, 'projects.html')}</p>" for i in items)
        else:
            out += "<ul>" + "".join(f"<li>{rich(i, L, 'projects.html')}</li>" for i in items) + "</ul>"
    page(L, "about.html", *seo_text(L, "about.html"), out)

def build_txt(L):
    v = VARIANTS[0]
    W = 78
    def wrap(x, ind="", sub="  "):
        return textwrap.fill(x, W, initial_indent=ind, subsequent_indent=sub)
    o = [t(PERSON["name"], L).upper(), t(v["title"], L),
         " | ".join([t(PERSON["location"], L)] + [s for _, _, s, _ in contact_items(L)]), ""]
    o += [t(UI["summary"], L).upper(), wrap(t(v["summary"], L), "", ""), "", t(UI["experience"], L).upper()]
    for eid, over, items in v["entries"]:
        e = {**E[eid], **over}
        o += ["", f'{t(e["company"],L)}, {t(e["about"],L)} ({t(e["dates"],L)})', t(e["role"], L)]
        groups = items if items and isinstance(items[0], tuple) else [(None, items)]
        for g in groups:
            if g[0]:
                se = E[g[0]]
                o += ["", f'  {t(se["company"],L)}, {t(se["about"],L)}' + (f' ({t(se["dates"],L)})' if t(se["dates"],L) else "")]
            o += [wrap(t(B[i], L), "  - ", "    ") for i in g[1]]
    o += ["", t(UI["skills"], L).upper()] + [wrap(f"{t(k,L)}: {t(x,L)}", "", "  ") for k, x in TECH]
    ed = EDUCATION
    o += ["", t(UI["education"], L).upper(), f'{t(ed["school"],L)} ({t(ed["dates"],L)})', t(ed["degree"], L),
          "", t(UI["languages"], L).upper(), t(RESUME_LANGS, L), ""]
    with open(os.path.join(OUT, FOLDER[L], "resume.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(o))

if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT, exist_ok=True)
    shutil.copytree(os.path.join(HERE, "assets"), os.path.join(OUT, "assets"), dirs_exist_ok=True)
    prepare_photos()
    for L in LANGS:
        build_home(L); build_projects(L); build_about(L); build_txt(L)
        for v in VARIANTS:
            build_resume(L, v)
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for name in PAGES:
        for L in LANGS:
            sm.append(f"<url><loc>{url(L, name)}</loc><lastmod>{datetime.date.today()}</lastmod>"
                      + "".join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{url(x, name)}"/>' for x in LANGS)
                      + "</url>")
    sm.append("</urlset>")
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    n = sum(len(fs) for _, _, fs in os.walk(OUT))
    print(f"Built {n} files into {OUT}")
