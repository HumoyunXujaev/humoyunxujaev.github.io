#!/usr/bin/env python3
"""Builds the static site from content.py into ./site. No dependencies."""
import os, re, json, html, shutil, textwrap, urllib.parse
from content import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "site")
PHOTO_DIR = os.path.join(HERE, "photos")

def esc(s): return html.escape(s, quote=True)
def t(x, L): return x[L] if isinstance(x, dict) else x

# White by default; dark only when the visitor switches it on (remembered per browser).
CSS = """:root{--fg:#1a1a1a;--bg:#fff;--mute:#555;--line:#d4d4d4;color-scheme:light}
:root[data-theme=dark]{--fg:#ececec;--bg:#121212;--mute:#a3a3a3;--line:#3a3a3a;color-scheme:dark}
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
.sub{margin:.9rem 0 0;padding-left:.8rem;border-left:2px solid var(--line)}.sub .row>:first-child{font-size:.97rem}
.skills p{margin:.3rem 0}
nav{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:.4rem 1rem;font-size:.9rem;border-bottom:1px solid var(--line);padding-bottom:.6rem}
#tt{font:inherit;color:inherit;background:none;border:1px solid var(--line);padding:.05rem .5rem;margin-left:.6rem;cursor:pointer}
.head{display:flex;gap:1.25rem;align-items:center}.head img{width:112px;height:112px;object-fit:cover;flex:none}
.btns{display:flex;flex-wrap:wrap;gap:.6rem;margin:1.4rem 0 1.2rem}
.plain{list-style:none;padding:0}.plain li{display:flex;align-items:center;gap:.6rem;margin:.35rem 0}.ico{width:1.05em;height:1.05em;flex:none;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.tech p{margin:.45rem 0}blockquote{margin:1.6rem 0;padding:.2rem 0 .2rem 1rem;border-left:3px solid var(--fg)}blockquote p{font-size:1.25rem;font-weight:600;margin:0}blockquote footer{font-size:.85rem;color:var(--mute);margin:.3rem 0 0;padding:0;border:0}h3[id]{scroll-margin-top:1rem}:target{background:var(--line)}.pr{padding-left:1.4rem}.pr li{margin:.55rem 0}
.btn{display:inline-flex;align-items:center;gap:.5rem;padding:.5rem 1rem;border:2px solid var(--fg);text-decoration:none;font-weight:600}
.btn.solid{background:var(--fg);color:var(--bg)}
.contacts{font-size:.95rem}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(9rem,1fr));border-top:1px solid var(--fg);border-bottom:1px solid var(--fg);margin:1.6rem 0}
.facts div{padding:.8rem .6rem .7rem 0}.facts b{display:block;font-size:1.6rem;line-height:1.2}.facts span{font-size:.85rem;color:var(--mute)}
.gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(11rem,1fr));gap:.6rem;margin:1.2rem 0}.gallery img{width:100%;aspect-ratio:4/5;object-fit:cover}
figure{margin:0}figcaption{font-size:.85rem;color:var(--mute);margin-top:.3rem}
footer{margin-top:3rem;padding-top:.8rem;border-top:1px solid var(--line);font-size:.85rem;color:var(--mute)}
@media (max-width:520px){html{font-size:17.5px}h1{font-size:1.8rem}.head img{width:84px;height:84px}}
@media print{:root,:root[data-theme=dark]{--fg:#000;--bg:#fff;--mute:#333;--line:#999}html{font-size:10pt;line-height:1.38}body{max-width:none;padding:0}.noprint{display:none!important}a{text-decoration:none}h1{margin-top:0;font-size:21pt}h2{margin:1rem 0 .45rem}.job{margin-top:.8rem}.sub{margin-top:.55rem}@page{size:A4;margin:11mm 13mm}}"""

HEAD_JS = "try{if(localStorage.getItem('theme')==='dark')document.documentElement.dataset.theme='dark'}catch(e){}"
TOGGLE_JS = ("var d=document.documentElement,k=d.dataset.theme==='dark'?'light':'dark';"
             "if(k==='dark')d.dataset.theme='dark';else delete d.dataset.theme;"
             "try{localStorage.setItem('theme',k)}catch(e){}")

# Simple stroke icons (Feather, MIT licence), coloured by the text colour.
ICONS = {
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

def seo_head(L, name, title, desc):
    PAGES.append(name) if L == "en" else None
    alts = "".join(f'<link rel="alternate" hreflang="{x}" href="{url(x, name)}">' for x in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{url("en", name)}">'
    og = {"og:type": "profile" if name in ("index.html", "about.html") else "website", "og:title": title,
          "og:description": desc, "og:url": url(L, name), "og:site_name": t(PERSON["name"], L),
          "og:locale": {"en": "en_US", "ru": "ru_RU", "uz": "uz_UZ"}[L]}
    if SITE_PORTRAIT:
        og["og:image"] = f"{SITE_URL}/img/{SITE_PORTRAIT}"
    metas = "".join(f'<meta property="{k}" content="{esc(v)}">' for k, v in og.items())
    metas += '<meta name="twitter:card" content="summary">'
    ld = ""
    if name in ("index.html", "about.html"):
        ld = ('<script type="application/ld+json">'
              + json.dumps(person_ld(L), ensure_ascii=False).replace("</", "<\\/") + "</script>")
    return (f'<link rel="canonical" href="{url(L, name)}">{alts}{metas}'
            f'<meta name="author" content="{esc(t(PERSON["name"], L))}">{ld}')

def page(L, name, title, desc, body):
    pre = "" if L == "en" else "../"
    langs = " · ".join(
        f"<b>{x.upper()}</b>" if x == L else f'<a href="{pre}{FOLDER[x]}{name}" hreflang="{x}" lang="{x}">{x.upper()}</a>'
        for x in LANGS)
    nav = (f'<nav class="noprint"><span><a href="index.html">{t(UI["home"],L)}</a> · '
           f'<a href="projects.html">{t(UI["projects"],L)}</a> · <a href="about.html">{t(UI["about"],L)}</a></span>'
           f'<span>{langs}<button id="tt" type="button" title="{esc(t(UI["theme"],L))}" '
           f'aria-label="{esc(t(UI["theme"],L))}" onclick="{TOGGLE_JS}">{esc(t(UI["theme_label"],L))}</button></span></nav>')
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
    page(L, "index.html", f"{t(P['name'],L)} | {t(HEADLINE,L)}", t(SUMMARY_HOME, L), body)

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
    page(L, f"resume-{v['slug']}.html", f"{t(P['name'],L)} | {t(v['title'],L)}", t(v["summary"], L), body)

# ── Projects ─────────────────────────────────────────────────
def build_projects(L):
    out = f"<h1>{t(UI['projects'],L)}</h1>"
    for p in PROJECTS:
        out += (f'<h3 id="{p["id"]}">{esc(t(p["name"],L))}</h3><div class="row"><span>{esc(t(p["role"],L))}</span>'
                f'<span>{esc(t(p["dates"],L))}</span></div>'
                f'<p>{esc(t(p["what"],L))}</p><p class="meta">{esc(p["stack"])}</p>{ul(p["bullets"], L)}')
        if p.get("link"):
            out += f'<p><a href="{esc(p["link"])}">{esc(p["link"].split("//")[1].rstrip("/"))}</a></p>'
    page(L, "projects.html", f"{t(UI['projects'],L)} | {t(PERSON['name'],L)}", t(UI["projects"], L), out)

# ── About ────────────────────────────────────────────────────
def build_about(L):
    out = heading(L, "") + f"<p>{esc(t(ABOUT_INTRO,L))}</p>"
    out += '<div class="facts">' + "".join(
        f"<div><b>{esc(t(big,L))}</b><span>{esc(t(small,L))}</span></div>" for big, small in FACTS) + "</div>"
    if SITE_PHOTOS:
        out += '<div class="gallery">' + "".join(
            f'<figure><img src="{img_src(L, f)}" loading="lazy" decoding="async" alt="{esc(t(c,L)) if c else ""}"'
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
    page(L, "about.html", f"{t(UI['about'],L)} | {t(PERSON['name'],L)}", t(ABOUT_INTRO, L), out)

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
    os.makedirs(OUT)
    prepare_photos()
    for L in LANGS:
        build_home(L); build_projects(L); build_about(L); build_txt(L)
        for v in VARIANTS:
            build_resume(L, v)
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for name in PAGES:
        for L in LANGS:
            sm.append(f"<url><loc>{url(L, name)}</loc>"
                      + "".join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{url(x, name)}"/>' for x in LANGS)
                      + "</url>")
    sm.append("</urlset>")
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    n = sum(len(fs) for _, _, fs in os.walk(OUT))
    print(f"Built {n} files into {OUT}")
