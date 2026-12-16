# --- LEGACY GUARD (added 2026): these scripts were superseded by tools/build_v2.py
import sys as _sys
if __name__ == '__main__' and '--force-legacy' not in _sys.argv:
    raise SystemExit('LEGACY generator: use "python tools/build_v2.py". '
                     'Re-run with --force-legacy only if you intend to overwrite site/.')
# --- end guard
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"

CSS = """\n:root{--navy:#0F2147;--blue:#1E3F73;--silver:#D4DCE8;--bg:#F6F8FB;--ink:#334155;--gold:#B9C7DE}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:Arial,'Segoe UI',sans-serif;line-height:1.85;font-size:15px}
a{color:var(--blue);text-decoration:none}a:hover{text-decoration:none}
header{background:rgba(15,33,71,.97);padding:18px 5%;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;border-bottom:1px solid rgba(255,255,255,.09)}
header img{height:56px;width:auto;filter:drop-shadow(0 2px 6px rgba(0,0,0,.25))}
.lang{color:#fff;border:1px solid rgba(255,255,255,.45);padding:7px 14px;border-radius:4px;font-size:13px;letter-spacing:.5px;transition:.25s}
.lang:hover{background:rgba(255,255,255,.12)}
nav{background:var(--blue);padding:12px 5%;display:flex;gap:22px;flex-wrap:wrap;box-shadow:0 2px 10px rgba(0,0,0,.08)}
nav a{color:#E8EEF8;font-size:13.5px;letter-spacing:.3px;border-bottom:1px solid transparent;transition:.25s}
nav a:hover{color:#fff;border-color:#fff}
.hero{position:relative;overflow:hidden;background:linear-gradient(120deg,#0B1833 0%,#122A57 55%,#1E3F73 100%);color:#fff;padding:74px 5% 70px}
.hero:before{content:'';position:absolute;inset:0;background:radial-gradient(circle at 82% 22%,rgba(255,255,255,.12),transparent 42%),repeating-linear-gradient(45deg,rgba(255,255,255,.025) 0 2px,transparent 2px 16px)}
.hero-inner{position:relative;max-width:1100px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:40px;flex-wrap:wrap}
.hero-copy{flex:1 1 520px}
.kicker{display:inline-block;font-size:11px;letter-spacing:2px;color:var(--silver);text-transform:uppercase;margin-bottom:18px;border-left:2px solid var(--silver);padding-left:10px}
.hero h1{font-family:Georgia,'Times New Roman',serif;font-size:50px;line-height:1.15;margin:0 0 18px;font-weight:700;letter-spacing:.5px}
.hero .lead{color:#D6E2F4;font-size:17px;max-width:660px;margin:0 0 30px;line-height:1.9}
.actions{display:flex;gap:12px;flex-wrap:wrap}
.btn{display:inline-block;padding:13px 24px;border-radius:3px;font-size:14px;letter-spacing:.4px;transition:.25s}
.btn.primary{background:#fff;color:var(--navy);font-weight:700}
.btn.primary:hover{background:var(--silver);transform:translateY(-2px)}
.btn.ghost{border:1px solid rgba(255,255,255,.55);color:#fff}
.btn.ghost:hover{background:rgba(255,255,255,.12);transform:translateY(-2px)}
.hero-art{flex:0 0 230px;opacity:.85}
.strip{display:flex;flex-wrap:wrap;gap:0;background:#fff;border-bottom:1px solid var(--silver)}
.strip div{flex:1 1 150px;padding:18px 5%;border-right:1px solid #EEF1F6;text-align:center}
.strip b{display:block;color:var(--navy);font-size:12px;letter-spacing:1.5px}
.strip span{display:block;color:#7A8AA3;font-size:12px;margin-top:4px}
main{max-width:1060px;margin:0 auto;padding:44px 5%}
.card{background:#fff;border:1px solid #E3E9F2;border-radius:4px;padding:26px 30px;margin:20px 0;box-shadow:0 6px 24px rgba(15,33,71,.05);position:relative}
.card:before{content:'';position:absolute;top:0;left:0;width:56px;height:3px;background:var(--blue)}
.card h2{font-family:Georgia,serif;color:var(--navy);font-size:24px;margin:0 0 14px;line-height:1.4}
.card p{margin:10px 0;color:#44536B}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px;margin:26px 0}
.grid a{display:block;background:#fff;border:1px solid #E3E9F2;border-radius:4px;padding:16px 18px;transition:.25s;color:var(--blue);font-size:14px}
.grid a:hover{transform:translateY(-3px);box-shadow:0 10px 24px rgba(15,33,71,.12);border-color:var(--blue)}
.cta{background:linear-gradient(120deg,var(--navy),var(--blue));color:#fff;border-radius:4px;padding:28px 30px;margin-top:28px}
.cta h3{font-family:Georgia,serif;margin:0 0 8px;font-size:22px}
.cta a{color:#fff;border-bottom:1px solid rgba(255,255,255,.6)}
footer{background:#0A1730;color:#B9C7DE;padding:34px 5%;font-size:13px;margin-top:40px}
.reveal{opacity:1}
@keyframes fadein{from{opacity:0}to{opacity:1}}main{animation:fadein .55s ease}
[dir=rtl] .hero-inner{flex-direction:row-reverse}
[dir=rtl] .kicker{border-left:0;border-right:2px solid var(--silver);padding-left:0;padding-right:10px}
[dir=rtl] .card:before{left:auto;right:0}
[dir=rtl] .strip div{border-right:0;border-left:1px solid #EEF1F6}
@media(max-width:760px){.hero h1{font-size:36px}.hero-art{display:none}.strip div{flex:1 1 45%}nav{gap:14px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""

ART = """<svg viewBox="0 0 220 220" width="220" height="220" xmlns="http://www.w3.org/2000/svg" fill="none" stroke="#D4DCE8" stroke-width="2">
<g stroke-linejoin="round"><path d="M110 18 L166 18 L192 56 L110 128 L28 56 L54 18 Z"/><path d="M28 56 H192"/><path d="M82 18 L96 56 L110 128 L124 56 L138 18"/><path d="M96 56 L110 18 L124 56"/></g>
<g transform="translate(30,116)"><path d="M22 0 H70 V44 H22 A22 22 0 0 1 22 0Z" fill="#D4DCE8" stroke="none"/><path d="M70 0 H118 A22 22 0 0 1 118 44 H70 Z"/><path d="M84 34 C84 18 100 10 122 10 C122 26 106 34 84 34Z"/></g>
<text x="110" y="205" text-anchor="middle" font-family="Georgia,serif" font-size="13" letter-spacing="4" fill="#D4DCE8">ALMAS PHARMA</text>
</svg>"""

HERO_AR = """<div class="hero"><div class="hero-inner"><div class="hero-copy">
<span class="kicker">ALMAS PHARMA · SCIENTIFIC BUREAU · بغداد، العراق</span>
<h1>@@TITLE@@</h1><p class="lead">@@DESC@@</p>
<div class="actions"><a class="btn primary" href="contact.html">تواصل معنا</a><a class="btn ghost" href="partnership-request.html">طلب شراكة</a></div>
</div><div class="hero-art">@@ART@@</div></div></div>"""
HERO_EN = """<div class="hero"><div class="hero-inner"><div class="hero-copy">
<span class="kicker">ALMAS PHARMA · SCIENTIFIC BUREAU · BAGHDAD, IRAQ</span>
<h1>@@TITLE@@</h1><p class="lead">@@DESC@@</p>
<div class="actions"><a class="btn primary" href="contact.html">Contact Us</a><a class="btn ghost" href="partnership-request.html">Partnership Request</a></div>
</div><div class="hero-art">@@ART@@</div></div></div>"""

STRIP_AR = """<div class="strip"><div><b>العلم</b><span>منهج دوائي رصين</span></div><div><b>الشراكة</b><span>علاقات موثوقة</span></div><div><b>صحة أفضل</b><span>غاية كل عمل</span></div><div><b>الأفراد</b><span>خبراء وممارسون</span></div><div><b>المنتجات</b><span>معلومات موثقة</span></div><div><b>الإمكانات</b><span>أفق أوسع</span></div></div>"""
STRIP_EN = """<div class="strip"><div><b>SCIENCE</b><span>Rigorous pharmaceutical approach</span></div><div><b>PARTNERSHIP</b><span>Trusted relationships</span></div><div><b>BETTER HEALTH</b><span>The goal of every action</span></div><div><b>PEOPLE</b><span>Experts and practitioners</span></div><div><b>PRODUCTS</b><span>Documented information</span></div><div><b>POSSIBILITIES</b><span>A wider horizon</span></div></div>"""

(SITE / "assets" / "style.css").write_text(CSS, encoding="utf-8")

count = 0
for lang in ("ar", "en"):
    for f in (SITE / lang).glob("*.html"):
        html = f.read_text(encoding="utf-8")
        m = re.search(r'<div class="hero"><h1>(.*?)</h1><p>(.*?)</p></div>', html, re.S)
        if not m:
            continue
        title, desc = m.group(1), m.group(2)
        tmpl = HERO_AR if lang == "ar" else HERO_EN
        hero = tmpl.replace("@@TITLE@@", title).replace("@@DESC@@", desc).replace("@@ART@@", ART)
        html = html[:m.start()] + hero + html[m.end():]
        html = html.replace("<main>", "<main>\n" + (STRIP_AR if lang == "ar" else STRIP_EN) + "\n", 1)
        heads_ar = ["لماذا نهتم بهذا الملف", "منهج العمل", "القيمة للشركاء", "انضباط المهنة", "السوق والتغطية", "الخطوة التالية"]
        heads_en = ["Why this matters", "Our approach", "Value for partners", "Professional discipline", "Market & coverage", "Next step"]
        heads = heads_ar if lang == "ar" else heads_en
        counter = {"i": 0}
        def sub_head(mm, heads=heads, counter=counter):
            i = counter["i"] % len(heads)
            counter["i"] += 1
            return mm.group(1) + heads[i] + mm.group(3)
        html = re.sub(r'(<section class="card reveal"><h2>)(.*?)(</h2>)', sub_head, html, flags=re.S)
        html = html.replace('<div class="cta">', '<div class="cta"><h3>%s</h3>' % ("لنبدأ حواراً مثمراً" if lang == "ar" else "Let us start a meaningful dialogue"), 1)
        f.write_text(html, encoding="utf-8")
        count += 1
print("premium applied to", count, "pages")
