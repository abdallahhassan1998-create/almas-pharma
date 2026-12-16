# --- LEGACY GUARD (added 2026): these scripts were superseded by tools/build_v2.py
import sys as _sys
if __name__ == '__main__' and '--force-legacy' not in _sys.argv:
    raise SystemExit('LEGACY generator: use "python tools/build_v2.py". '
                     'Re-run with --force-legacy only if you intend to overwrite site/.')
# --- end guard
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SITE = ROOT / "site"
TOPICS = json.loads((DATA / "topics.json").read_text(encoding="utf-8"))
REF = json.loads((ROOT / "reference.json").read_text(encoding="utf-8"))
BASE = "https://almaspharma.com"

SECTION_KEYS = ["company", "services", "processes", "products", "partners", "markets", "medical", "news", "contact"]
SECTION_TITLES_AR = {
    "company": "الشركة", "services": "الخدمات", "processes": "آليات العمل", "products": "المنتجات",
    "partners": "الشركاء", "markets": "الأسواق", "medical": "القطاع الطبي", "news": "الأخبار", "contact": "التواصل",
}
SECTION_TITLES_EN = {
    "company": "Company", "services": "Services", "processes": "Processes", "products": "Products",
    "partners": "Partners", "markets": "Markets", "medical": "Medical Sector", "news": "News", "contact": "Contact",
}
SECTION_INDEX = {
    "company": "about", "services": "representation", "processes": "representation-process",
    "products": "products-overview", "partners": "partners-overview", "markets": "markets-overview",
    "medical": "medical-sector", "news": "news", "contact": "contact",
}

CSS = """\n:root{--navy:#0F2147;--blue:#1E3F73;--accent:#D4DCE8;--bg:#F6F8FB;--ink:#334155}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:Arial,'Segoe UI',sans-serif;line-height:1.8}
a{color:var(--blue);text-decoration:none}a:hover{text-decoration:underline}
header{background:var(--navy);padding:16px 5%;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap}
header img{height:54px;width:auto}
.lang{color:#fff;border:1px solid rgba(255,255,255,.5);padding:6px 12px;border-radius:6px;font-size:13px}
nav{background:var(--blue);padding:10px 5%;display:flex;gap:18px;flex-wrap:wrap}
nav a{color:#fff;font-size:14px}
.hero{background:linear-gradient(135deg,var(--navy),var(--blue));color:#fff;padding:54px 5%}
.hero h1{margin:0 0 10px;font-family:Georgia,'Times New Roman',serif;font-size:40px;line-height:1.2}
.hero p{margin:0;max-width:760px;color:#DCE6F5;font-size:17px}
main{max-width:1040px;margin:0 auto;padding:34px 5%}
.card{background:#fff;border:1px solid var(--accent);border-radius:10px;padding:22px 24px;margin:18px 0;box-shadow:0 4px 18px rgba(15,33,71,.05)}
.card h2{font-family:Georgia,serif;color:var(--navy);font-size:24px;margin:0 0 10px;border-bottom:2px solid var(--accent);padding-bottom:8px}
.card p{margin:8px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin:20px 0}
.grid a{display:block;background:#fff;border:1px solid var(--accent);border-radius:8px;padding:14px 16px;transition:transform .25s,box-shadow .25s}
.grid a:hover{transform:translateY(-4px);box-shadow:0 8px 20px rgba(15,33,71,.12);text-decoration:none}
.cta{background:var(--navy);color:#fff;border-radius:10px;padding:24px;margin-top:24px}
.cta a{color:#fff;text-decoration:underline}
footer{background:var(--navy);color:#DCE6F5;padding:26px 5%;font-size:14px}
.reveal{opacity:1;transform:none;transition:opacity .4s ease,transform .4s ease}
.reveal.in{opacity:1;transform:none}
@keyframes fadein{from{opacity:0}to{opacity:1}}main{animation:fadein .5s ease}
[dir=rtl] header,[dir=rtl] nav,[dir=rtl] .hero{direction:rtl;text-align:right}
[dir=rtl] .hero h1,[dir=rtl] .card h2{font-family:Georgia,'Times New Roman',serif}
@media(max-width:640px){.hero h1{font-size:30px}nav{gap:12px}header img{height:44px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.reveal{opacity:1;transform:none}}
"""

JS = """\ndocument.addEventListener('DOMContentLoaded',function(){
  var els=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){
    var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');o.unobserve(e.target)}})});
    els.forEach(function(e){o.observe(e)});
  }else{els.forEach(function(e){e.classList.add('in')})}
  var q=document.getElementById('site-search');
  if(q){q.addEventListener('input',function(){
    var v=q.value.toLowerCase();document.querySelectorAll('#result-list a').forEach(function(a){
      a.style.display=a.textContent.toLowerCase().indexOf(v)>-1?'':'none';
    });
  })}
});
"""

LOGO = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 100" width="230" height="64">
<g stroke="#FFFFFF" stroke-width="3" fill="none" stroke-linejoin="round">
<polygon points="56,6 82,6 96,22 69,48 42,22"/><line x1="42" y1="22" x2="96" y2="22"/>
<polyline points="56,6 59,22 69,48 79,22 82,6"/><polyline points="59,22 69,6 79,22"/>
</g>
<g transform="translate(29,48)">
<path d="M16,0 L40,0 L40,28 L16,28 A14,14 0 0,1 16,0 Z" fill="#FFFFFF"/>
<path d="M40,0 L64,0 A14,14 0 0,1 64,28 L40,28 Z" fill="none" stroke="#FFFFFF" stroke-width="3"/>
<path d="M48,21 C48,12 56,7 66,7 C66,17 58,22 48,21 Z" fill="none" stroke="#FFFFFF" stroke-width="2.4"/>
</g>
<text x="122" y="42" font-family="Georgia,serif" font-weight="700" font-size="27" fill="#FFFFFF">ALMAS</text>
<text x="122" y="68" font-family="Georgia,serif" font-weight="700" font-size="25" fill="#FFFFFF">PHARMA</text>
<text x="123" y="86" font-family="Arial,sans-serif" font-size="10" letter-spacing="2" fill="#D4DCE8">SCIENTIFIC BUREAU</text>
</svg>
"""

PAGE_TMPL = """<!DOCTYPE html>
<html lang="@@LANG@@" dir="@@DIR@@">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>@@TITLE_SEO@@</title>
<meta name="description" content="@@DESC@@">
<link rel="canonical" href="@@CANONICAL@@">
<link rel="alternate" hreflang="ar" href="@@ALT_AR@@">
<link rel="alternate" hreflang="en" href="@@ALT_EN@@">
<link rel="alternate" hreflang="x-default" href="@@ALT_EN@@">
<link rel="icon" href="../assets/favicon.svg">
<link rel="stylesheet" href="../assets/style.css">
<script defer src="../assets/app.js"></script>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":"@@TITLE@@","description":"@@DESC@@","inLanguage":"@@LANG@@","publisher":{"@type":"Organization","name":"ALMAS PHARMA Scientific Bureau","url":"@@BASE@@/"}}</script>
</head>
<body>
<header><img src="../assets/almas-logo.svg" alt="ALMAS PHARMA"><a class="lang" href="@@SWITCH@@">@@SWITCH_TEXT@@</a></header>
<nav>@@NAV@@</nav>
<div class="hero"><h1>@@TITLE@@</h1><p>@@DESC@@</p></div>
<main>
@@PARAS@@
<div class="grid" id="result-list">@@LINKS@@</div>
@@SEARCH@@
<div class="cta">@@CTA@@</div>
</main>
<footer>ALMAS PHARMA Scientific Bureau • BETTER HEALTH • A BRIGHTER TOMORROW • Baghdad, Iraq • @@PHONE@@ • @@EMAIL@@</footer>
</body>
</html>
"""


def build():
    for folder in ["site/ar", "site/en", "site/assets"]:
        (ROOT / folder).mkdir(parents=True, exist_ok=True)
    (SITE / "assets" / "style.css").write_text(CSS, encoding="utf-8")
    (SITE / "assets" / "app.js").write_text(JS, encoding="utf-8")
    (SITE / "assets" / "almas-logo.svg").write_text(LOGO, encoding="utf-8")
    (SITE / "assets" / "favicon.svg").write_text(LOGO, encoding="utf-8")

    by_id = {t["id"]: t for t in TOPICS}
    entries = []
    for t in TOPICS:
        for lang in ("ar", "en"):
            p = t[lang]
            other = "en" if lang == "ar" else "ar"
            same = [x for x in TOPICS if x["section"] == t["section"] and x["id"] != t["id"]][:4]
            link_label_ar = "صفحات ذات صلة"
            link_label_en = "Related pages"
            links = "".join(
                '<a href="../%s">%s</a>' % (x[lang]["url"], x[lang]["title"]) for x in same
            )
            if lang == "ar":
                nav = "".join('<a href="%s.html">%s</a>' % (SECTION_INDEX[s], SECTION_TITLES_AR[s]) for s in SECTION_KEYS)
                switch = "../" + t["en"]["url"]
                switch_text = "English"
                cta = 'للتواصل أو طلب شراكة: <a href="contact.html">نموذج التواصل</a> أو واتساب ' + REF["company"]["whatsapp"]
                search = ""
            else:
                nav = "".join('<a href="%s.html">%s</a>' % (SECTION_INDEX[s], SECTION_TITLES_EN[s]) for s in SECTION_KEYS)
                switch = "../" + t["ar"]["url"]
                switch_text = "العربية"
                cta = 'For contact or partnership: <a href="contact.html">contact form</a> or WhatsApp ' + REF["company"]["whatsapp"]
                search = '<input id="site-search" type="search" placeholder="Filter pages / تصفية" aria-label="Filter pages" style="width:100%;padding:10px;margin-top:16px">'

            paras = "".join(
                '<section class="card reveal"><h2>%s</h2><p>%s</p></section>' % (p["title"], para)
                for para in p["paragraphs"]
            )
            html = PAGE_TMPL
            repl = {
                "@@LANG@@": lang,
                "@@DIR@@": p["dir"],
                "@@TITLE_SEO@@": p["title_seo"],
                "@@TITLE@@": p["title"],
                "@@DESC@@": p["description"].replace('"', "&quot;"),
                "@@CANONICAL@@": BASE + "/" + p["url"],
                "@@ALT_AR@@": BASE + "/ar/" + t["slug"] + ".html",
                "@@ALT_EN@@": BASE + "/en/" + t["slug"] + ".html",
                "@@BASE@@": BASE,
                "@@SWITCH@@": switch,
                "@@SWITCH_TEXT@@": switch_text,
                "@@NAV@@": nav,
                "@@PARAS@@": paras,
                "@@LINKS@@": links,
                "@@SEARCH@@": search,
                "@@CTA@@": cta,
                "@@PHONE@@": REF["company"]["phone"],
                "@@EMAIL@@": REF["company"]["emails"][0],
            }
            for k, v in repl.items():
                html = html.replace(k, v)
            path = ROOT / "site" / p["url"]
            path.write_text(html, encoding="utf-8")
            entries.append({"lang": lang, "url": p["url"], "title": p["title"], "description": p["description"]})
            if "@@" in html:
                print("WARNING unresolved placeholder in", p["url"])

    urls = "\n".join(
        '  <url><loc>%s/%s</loc><xhtml:link rel="alternate" hreflang="ar" href="%s/ar/%s.html"/><xhtml:link rel="alternate" hreflang="en" href="%s/en/%s.html"/></url>'
        % (BASE, e["url"], BASE, e["url"].split("/")[1].replace(".html", ""), BASE, e["url"].split("/")[1].replace(".html", ""))
        for e in entries
    )
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n%s\n</urlset>\n' % urls
    (SITE / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    (SITE / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: " + BASE + "/sitemap.xml\n", encoding="utf-8")
    (DATA / "catalog.json").write_text(json.dumps({"products": [], "partners": [], "news": [], "inquiries": []}, ensure_ascii=False, indent=2), encoding="utf-8")
    (SITE / "search-index.json").write_text(json.dumps(entries, ensure_ascii=False, indent=2), encoding="utf-8")
    print("pages written:", len(entries), "| ar:", sum(1 for e in entries if e["lang"] == "ar"), "| en:", sum(1 for e in entries if e["lang"] == "en"))


if __name__ == "__main__":
    build()
