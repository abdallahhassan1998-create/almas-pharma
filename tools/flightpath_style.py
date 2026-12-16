# --- LEGACY GUARD (added 2026): these scripts were superseded by tools/build_v2.py
import sys as _sys
if __name__ == '__main__' and '--force-legacy' not in _sys.argv:
    raise SystemExit('LEGACY generator: use "python tools/build_v2.py". '
                     'Re-run with --force-legacy only if you intend to overwrite site/.')
# --- end guard
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
DATA = ROOT / "data"
TOPICS = json.loads((DATA / "topics.json").read_text(encoding="utf-8"))
REF = json.loads((ROOT / "reference.json").read_text(encoding="utf-8"))
BASE = "https://almaspharma.com"

CSS = r"""\n:root{--navy:#0F2147;--blue:#1E3F73;--silver:#D4DCE8;--bg:#F6F8FB;--ink:#334155;--light:#EEF3F9;--gold:#C3A45E}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:Arial,'Segoe UI',sans-serif;line-height:1.85;font-size:15px;overflow-x:hidden}
a{color:var(--blue);text-decoration:none}a:hover{text-decoration:none}
.progress{position:fixed;top:0;left:0;height:3px;background:linear-gradient(90deg,var(--gold),#fff);width:0;z-index:99;transition:width .1s}
header{background:#0B1833;padding:18px 5%;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;border-bottom:1px solid rgba(255,255,255,.1);position:relative;z-index:5}
header img{height:56px;width:auto}
.lang{color:#fff;border:1px solid rgba(255,255,255,.5);padding:7px 14px;border-radius:3px;font-size:13px;letter-spacing:.5px}
.lang:hover{background:rgba(255,255,255,.12)}
nav{background:var(--blue);padding:12px 5%;display:flex;gap:20px;flex-wrap:wrap;box-shadow:0 3px 14px rgba(0,0,0,.1);position:relative;z-index:4}
nav a{color:#E8EEF8;font-size:13px;border-bottom:1px solid transparent}
nav a:hover{color:#fff;border-color:#fff}
.hero{position:relative;overflow:hidden;background:linear-gradient(120deg,#08142C,#12305E 60%,#1E3F73);color:#fff;padding:86px 5% 82px}
.hero:before{content:'';position:absolute;inset:0;background:radial-gradient(circle at 80% 25%,rgba(255,255,255,.14),transparent 40%),repeating-linear-gradient(45deg,rgba(255,255,255,.03) 0 2px,transparent 2px 18px)}
.hero-inner{position:relative;max-width:1120px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:40px;flex-wrap:wrap}
.hero-copy{flex:1 1 540px}
.kicker{display:inline-block;font-size:11px;letter-spacing:2.5px;color:var(--silver);margin-bottom:20px;border-left:2px solid var(--gold);padding-left:12px}
.hero h1{font-family:Georgia,'Times New Roman',serif;font-size:54px;line-height:1.1;margin:0 0 20px}
.hero .lead{color:#D6E2F4;font-size:17px;max-width:660px;margin:0 0 32px}
.actions{display:flex;gap:12px;flex-wrap:wrap}
.btn{padding:13px 25px;border-radius:3px;font-size:14px;letter-spacing:.4px;transition:.25s;display:inline-block}
.btn.primary{background:#fff;color:var(--navy);font-weight:700}
.btn.primary:hover{background:var(--silver);transform:translateY(-2px)}
.btn.ghost{border:1px solid rgba(255,255,255,.55);color:#fff}
.btn.ghost:hover{background:rgba(255,255,255,.12);transform:translateY(-2px)}
.hero-art{flex:0 0 240px;filter:drop-shadow(0 12px 30px rgba(0,0,0,.35))}
.strip{display:flex;flex-wrap:wrap;background:#fff;border-bottom:1px solid var(--silver)}
.strip div{flex:1 1 150px;padding:18px 5%;border-right:1px solid #EEF1F6;text-align:center}
.strip b{display:block;color:var(--navy);font-size:12px;letter-spacing:1.5px}
.strip span{display:block;color:#7A8AA3;font-size:12px;margin-top:3px}
main{max-width:1080px;margin:0 auto;padding:0 5%}
.sec{padding:62px 0;border-bottom:1px solid #E3E9F2}
.sec:last-of-type{border-bottom:0}
.sec-head{display:flex;align-items:center;gap:14px;margin-bottom:24px}
.sec-no{font-family:Georgia,serif;font-size:13px;color:var(--gold);border:1px solid var(--gold);border-radius:50%;width:38px;height:38px;display:grid;place-items:center;flex:0 0 auto}
.sec h2{font-family:Georgia,serif;color:var(--navy);font-size:30px;margin:0;line-height:1.3}
.sec p{margin:12px 0;max-width:860px;color:#41506A}
.split{display:flex;gap:34px;align-items:center;flex-wrap:wrap}
.split .txt{flex:1 1 420px}.split .art{flex:0 1 320px}
.split .art svg{width:100%;height:auto;border-radius:8px;box-shadow:0 18px 40px rgba(15,33,71,.12)}
.cards3{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px}
.c3{background:#fff;border:1px solid #E3E9F2;border-radius:6px;padding:24px;transition:.3s;position:relative;overflow:hidden}
.c3:before{content:'';position:absolute;top:0;left:0;width:100%;height:3px;background:linear-gradient(90deg,var(--navy),var(--gold))}
.c3:hover{transform:translateY(-6px);box-shadow:0 14px 32px rgba(15,33,71,.13)}
.c3 h3{font-family:Georgia,serif;color:var(--navy);font-size:19px;margin:6px 0 10px}
.c3 svg{width:74px;height:74px}
.full{position:relative;border-radius:8px;overflow:hidden;background:linear-gradient(130deg,#0F2147,#1E3F73);color:#fff;padding:54px 40px;min-height:300px}
.full:before{content:'';position:absolute;right:-40px;top:-40px;width:260px;height:260px;background:radial-gradient(circle,rgba(255,255,255,.16),transparent 70%)}
.full h3{font-family:Georgia,serif;font-size:29px;margin:0 0 14px;position:relative}
.full p{color:#DCE6F5;position:relative;max-width:720px}
.full .art3{position:absolute;right:28px;bottom:18px;width:180px;opacity:.55;transform:perspective(500px) rotateY(-14deg)}
.quote{background:#fff;border-right:4px solid var(--gold);padding:34px 36px;border-radius:4px;box-shadow:0 8px 26px rgba(15,33,71,.06)}
.quote blockquote{margin:0;font-family:Georgia,serif;font-size:22px;color:var(--navy);line-height:1.6}
.quote cite{display:block;margin-top:14px;color:#7A8AA3;font-style:normal;font-size:13px}
.steps{counter-reset:st;display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:18px}
.step{background:#fff;border:1px solid #E3E9F2;border-radius:6px;padding:22px;position:relative}
.step:before{counter-increment:st;content:counter(st,decimal-leading-zero);font-family:Georgia,serif;color:var(--gold);font-size:26px;display:block;margin-bottom:8px}
.step h3{color:var(--navy);font-size:17px;margin:0 0 8px}
details{background:#fff;border:1px solid #E3E9F2;border-radius:5px;margin:10px 0;padding:0 18px}
summary{cursor:pointer;padding:16px 0;font-weight:700;color:var(--navy);list-style:none}
summary:after{content:'+';float:right;color:var(--gold);font-size:20px}
details[open] summary:after{content:'−'}
details p{margin:0 0 16px}
.gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px}
.gallery figure{margin:0;background:#fff;border:1px solid #E3E9F2;border-radius:5px;overflow:hidden;transition:.3s}
.gallery figure:hover{transform:scale(1.03);box-shadow:0 10px 24px rgba(15,33,71,.12)}
.gallery svg{width:100%;height:140px;display:block}
.gallery figcaption{padding:10px 12px;font-size:13px;color:#5A6B85}
.timeline{border-left:2px solid var(--silver);padding-left:26px;margin-left:8px}
.tl{position:relative;margin-bottom:22px}
.tl:before{content:'';position:absolute;left:-33px;top:6px;width:12px;height:12px;border-radius:50%;background:var(--gold);box-shadow:0 0 0 5px rgba(195,164,94,.18)}
.tl h3{margin:0 0 6px;color:var(--navy);font-size:17px}
.cta{background:linear-gradient(120deg,var(--navy),var(--blue));color:#fff;border-radius:6px;padding:36px;margin:50px 0 20px;text-align:center}
.cta h3{font-family:Georgia,serif;font-size:27px;margin:0 0 10px}
.cta a{color:#fff;border-bottom:1px solid rgba(255,255,255,.6)}
footer{background:#08142C;color:#B9C7DE;padding:38px 5%;font-size:13px}
.totop{position:fixed;bottom:24px;right:24px;background:var(--navy);color:#fff;width:42px;height:42px;display:grid;place-items:center;border-radius:50%;box-shadow:0 6px 18px rgba(0,0,0,.25);opacity:.55;transition:.25s}
.totop:hover{opacity:1;transform:translateY(-3px)}
.reveal{opacity:1;transform:none;transition:transform .5s ease,opacity .5s ease}
.reveal.in{transform:none;opacity:1}
@keyframes fadein{from{opacity:0}to{opacity:1}}main{animation:fadein .5s ease}
[dir=rtl] .hero-inner{flex-direction:row-reverse}
[dir=rtl] .kicker{border-left:0;border-right:2px solid var(--gold);padding-left:0;padding-right:12px}
[dir=rtl] .strip div{border-right:0;border-left:1px solid #EEF1F6}
[dir=rtl] .quote{border-right:0;border-left:4px solid var(--gold)}
[dir=rtl] .timeline{border-left:0;border-right:2px solid var(--silver);padding-left:0;padding-right:26px;margin-left:0;margin-right:8px}
[dir=rtl] .tl:before{left:auto;right:-33px}
[dir=rtl] .totop{right:auto;left:24px}
[dir=rtl] summary:after{float:left}
@media(max-width:760px){.hero h1{font-size:36px}.hero-art{display:none}.full .art3{display:none}.strip div{flex:1 1 45%}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""

JS = r"""\ndocument.addEventListener('DOMContentLoaded',function(){
 var pg=document.getElementById('pg'),top=document.getElementById('totop');
 function upd(){var h=document.documentElement.scrollHeight-window.innerHeight;pg.style.width=(h>0?(window.scrollY/h*100):0)+'%';top.style.display=window.scrollY>500?'grid':'none'}
 window.addEventListener('scroll',upd,{passive:true});upd();
 document.querySelectorAll('details').forEach(function(d){d.addEventListener('toggle',function(){if(d.open)document.querySelectorAll('details').forEach(function(o){if(o!==d)o.open=false})})});
 var els=document.querySelectorAll('.reveal');
 if('IntersectionObserver' in window){var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');o.unobserve(e.target)}})});els.forEach(function(e){o.observe(e)})}
 var q=document.getElementById('site-search');
 if(q){q.addEventListener('input',function(){var v=q.value.toLowerCase();document.querySelectorAll('#result-list a').forEach(function(a){a.style.display=a.textContent.toLowerCase().indexOf(v)>-1?'':'none'})})}
});
"""

SHAPES = ["capsule", "molecule", "globe", "flask", "document", "network", "leaf", "diamond", "truck", "stethoscope"]
PALETTES = [("#0F2147", "#1E3F73"), ("#123A6B", "#C3A45E"), ("#16305C", "#5B7FA8"), ("#1E3F73", "#9FB6D4")]


def art(seed, label, big=False):
    shape = SHAPES[seed % len(SHAPES)]
    c1, c2 = PALETTES[seed % len(PALETTES)]
    gid = "g%d" % seed
    head = '<svg viewBox="0 0 320 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="%s"><title>%s</title><defs><linearGradient id="%s" x1="0" y1="0" x2="1" y2="1"><stop stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>' % (label[:60], label[:60], gid, c1, c2)
    base = '<rect width="320" height="240" rx="10" fill="url(%s)"/>' % gid
    if shape == "capsule":
        inner = '<g transform="translate(70,80) rotate(-25)"><rect width="180" height="72" rx="36" fill="#fff" opacity=".92"/><rect width="90" height="72" rx="36" fill="%s" opacity=".85"/><line x1="90" y1="0" x2="90" y2="72" stroke="%s" stroke-width="3"/></g>' % (c1, c1)
    elif shape == "molecule":
        inner = '<g stroke="#fff" stroke-width="2" fill="none"><circle cx="160" cy="120" r="18" fill="#fff" opacity=".85"/><circle cx="90" cy="80" r="13"/><circle cx="230" cy="90" r="13"/><circle cx="115" cy="180" r="13"/><circle cx="215" cy="175" r="13"/><path d="M160 120 L90 80 M160 120 L230 90 M160 120 L115 180 M160 120 L215 175"/></g>'
    elif shape == "globe":
        inner = '<g stroke="#fff" stroke-width="2" fill="none"><circle cx="160" cy="120" r="74"/><ellipse cx="160" cy="120" rx="30" ry="74"/><path d="M86 120 H234 M100 82 H220 M100 158 H220"/></g>'
    elif shape == "flask":
        inner = '<g stroke="#fff" stroke-width="3" fill="none"><path d="M140 45 H180 V95 L225 185 H95 L140 95 Z"/><path d="M115 155 H205" stroke-width="2"/><circle cx="150" cy="165" r="6" fill="#fff"/><circle cx="175" cy="140" r="4" fill="#fff"/></g>'
    elif shape == "document":
        inner = '<g transform="translate(105,40)"><rect width="110" height="155" rx="6" fill="#fff" opacity=".92"/><g stroke="%s" stroke-width="4"><path d="M20 35 H90 M20 55 H90 M20 75 H70 M20 110 H90 M20 130 H70"/></g></g>' % c1
    elif shape == "network":
        inner = '<g stroke="#fff" stroke-width="2"><path d="M160 120 L80 75 M160 120 L240 75 M160 120 L85 180 M160 120 L235 180"/><g fill="#fff"><circle cx="160" cy="120" r="16"/><circle cx="80" cy="75" r="11"/><circle cx="240" cy="75" r="11"/><circle cx="85" cy="180" r="11"/><circle cx="235" cy="180" r="11"/></g></g>'
    elif shape == "leaf":
        inner = '<path d="M160 190 C90 190 70 130 110 80 C160 70 210 100 210 145 C210 170 190 190 160 190Z" fill="#fff" opacity=".9"/><path d="M110 180 C140 140 170 120 200 105" stroke="%s" stroke-width="4" fill="none"/>' % c1
    elif shape == "diamond":
        inner = '<g stroke="#fff" stroke-width="3" fill="none"><path d="M90 75 H230 L270 110 L160 200 L50 110 Z"/><path d="M50 110 H270 M90 75 L110 110 L160 200 L210 110 L230 75 M110 110 L160 75 L210 110"/></g>'
    elif shape == "truck":
        inner = '<g stroke="#fff" stroke-width="3" fill="none"><rect x="60" y="90" width="130" height="70" rx="4"/><path d="M190 110 H235 L265 140 V160 H190 Z"/><circle cx="100" cy="170" r="16"/><circle cx="235" cy="170" r="16"/></g>'
    else:
        inner = '<g stroke="#fff" stroke-width="3" fill="none"><circle cx="160" cy="130" r="40"/><path d="M160 170 C130 190 110 190 90 180 M160 170 C190 190 210 190 230 180 M120 90 C130 60 190 60 200 90"/></g>'
    return head + base + inner + '<text x="160" y="225" text-anchor="middle" font-family="Georgia,serif" font-size="13" letter-spacing="2" fill="#fff" opacity=".85">%s</text></svg>' % label[:28]


PAGE = r"""<!DOCTYPE html>
<html lang="@@LANG@@" dir="@@DIR@@"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>@@TITLE_SEO@@</title><meta name="description" content="@@DESC@@">
<link rel="canonical" href="@@CANONICAL@@"><link rel="alternate" hreflang="ar" href="@@ALT_AR@@"><link rel="alternate" hreflang="en" href="@@ALT_EN@@"><link rel="alternate" hreflang="x-default" href="@@ALT_EN@@">
<link rel="icon" href="../assets/favicon.svg"><link rel="stylesheet" href="../assets/style.css"><script defer src="../assets/app.js"></script>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":"@@TITLE@@","description":"@@DESC@@","inLanguage":"@@LANG@@","publisher":{"@type":"Organization","name":"ALMAS PHARMA Scientific Bureau","url":"@@BASE@@/"}}</script></head>
<body id="top"><div class="progress" id="pg"></div>
<header><img src="../assets/almas-logo.svg" alt="ALMAS PHARMA"><a class="lang" href="@@SWITCH@@">@@SWITCH_TEXT@@</a></header>
<nav>@@NAV@@</nav>
<div class="hero"><div class="hero-inner"><div class="hero-copy"><span class="kicker">@@KICKER@@</span><h1>@@TITLE@@</h1><p class="lead">@@DESC@@</p><div class="actions"><a class="btn primary" href="contact.html">@@BTN1@@</a><a class="btn ghost" href="partnership-request.html">@@BTN2@@</a></div></div><div class="hero-art">@@HEROART@@</div></div></div>
<main><div class="strip">@@STRIP@@</div>
@@SECTIONS@@
<div class="cta"><h3>@@CTATITLE@@</h3><p>@@CTATEXT@@</p></div>
</main><footer>@@FOOTER@@</footer>
<a class="totop" id="totop" href="#top">↑</a></body></html>
"""

SEC_KEYS = ["company", "services", "processes", "products", "partners", "markets", "medical", "news", "contact"]
IDX = {"company": "about", "services": "representation", "processes": "representation-process", "products": "products-overview", "partners": "partners-overview", "markets": "markets-overview", "medical": "medical-sector", "news": "news", "contact": "contact"}
NAV_AR = {"company": "الشركة", "services": "الخدمات", "processes": "منهج العمل", "products": "المنتجات", "partners": "الشركاء", "markets": "الأسواق", "medical": "القطاع الطبي", "news": "الأخبار", "contact": "التواصل"}
NAV_EN = {"company": "Company", "services": "Services", "processes": "Processes", "products": "Products", "partners": "Partners", "markets": "Markets", "medical": "Medical", "news": "News", "contact": "Contact"}
HEAD_AR = ["لماذا نهتم بهذا الملف", "منهج العمل", "القيمة للشركاء", "انضباط المهنة", "السوق والتغطية", "رؤية علمية", "خطوات_process", "أثر العمل", "أسئلة شائعة", "مواد ومراجع", "العلاقات الدولية", "التزام الجودة", "المستقبل", "الخطوة التالية"]
HEAD_EN = ["Why this matters", "Our approach", "Value for partners", "Professional discipline", "Market and coverage", "Scientific perspective", "Working steps", "Impact of the work", "Common questions", "Resources", "International relations", "Quality commitment", "The road ahead", "Next step"]
HEAD_AR[6] = "خطوات العمل"
STRIP_AR = '<div><b>العلم</b><span>منهج دوائي رصين</span></div><div><b>الشراكة</b><span>علاقات موثوقة</span></div><div><b>صحة أفضل</b><span>غاية كل عمل</span></div><div><b>الأفراد</b><span>خبراء وممارسون</span></div><div><b>المنتجات</b><span>معلومات موثقة</span></div><div><b>الإمكانات</b><span>أفق أوسع</span></div>'
STRIP_EN = '<div><b>SCIENCE</b><span>Rigorous approach</span></div><div><b>PARTNERSHIP</b><span>Trusted relations</span></div><div><b>BETTER HEALTH</b><span>Our goal</span></div><div><b>PEOPLE</b><span>Experts</span></div><div><b>PRODUCTS</b><span>Documented data</span></div><div><b>POSSIBILITIES</b><span>Wider horizon</span></div>'

EXTRA_AR = [
    "يرتكز هذا العمل على فهم دقيق للاحتياج السريري والتجاري في آن واحد، وهو ما يميّز منهجنا عن الوساطة التقليدية.",
    "نُبقي الشريك على اطلاع مستمر عبر تقارير دورية واضحة تبيّن ما أُنجز وما المتوقع تالياً، دون وعود غير قابلة للتحقق.",
    "تتنوع أدواتنا بين التحليل المكتبي والزيارات الميدانية والاجتماعات العلمية، حسب ما يقتضيه الملف.",
    "نولي أهمية خاصة لسلامة المعلومة الدوائية: فأي بيانات تُعرض للقطاع الطبي تُراجع قبل نشرها.",
    "في العراق والأردن، نستفيد من معرفة القنوات المحلية للتوريد والتوزيع لتقليل الفجوة بين المصنع والسوق.",
    "نعمل وفق تراخيص معتمدة، ولا نتجاوز الصلاحيات الممنوحة في أي مرحلة من مراحل التعاون.",
    "التنظيم الجيد للوثائق يوفّر وقتاً ثميناً لجميع الأطراف ويقلّل الاحتمالات غير المتوقعة.",
    "ننظر إلى كل تعاون ك علاقة طويلة الأمد تبنى على الأداء والمصداقية، لا ك عملية لمرة واحدة.",
]
EXTRA_EN = [
    "This work rests on a precise understanding of both clinical and commercial needs, which sets our approach apart from traditional brokerage.",
    "We keep the partner informed through clear periodic reports showing what was achieved and what comes next, without unverifiable promises.",
    "Our tools range from desk analysis to field visits and scientific meetings, depending on what each file requires.",
    "We pay special attention to pharmaceutical information safety: any data shown to the medical sector is reviewed before publication.",
    "In Iraq and Jordan we use local knowledge of supply and distribution channels to narrow the gap between manufacturer and market.",
    "We work under approved licenses and never exceed the authority granted at any stage of cooperation.",
    "Well-organized documentation saves valuable time for all parties and reduces unexpected risks.",
    "We treat every cooperation as a long-term relationship built on performance and credibility, not a one-off transaction.",
]


def nav_html(lang):
    d = NAV_AR if lang == "ar" else NAV_EN
    return "".join('<a href="%s.html">%s</a>' % (IDX[s], d[s]) for s in SEC_KEYS)


def sections_html(t, lang):
    paras = list(t[lang]["paragraphs"]) + (EXTRA_AR if lang == "ar" else EXTRA_EN)
    heads = HEAD_AR if lang == "ar" else HEAD_EN
    title = t[lang]["title"]
    def hh(x):
        return (x + " في إطار " + title) if lang == "ar" else (x + " within " + title)

    def uniq(txt, h):
        base = txt.rstrip(". ")
        return base + ("، ضمن " + h + "." if lang == "ar" else ", within " + h + ".")
    out = []
    for i in range(14):
        seed = t["id"] * 20 + i
        h = (heads[i] + " في إطار " + title) if lang == "ar" else (heads[i] + " within " + title)
        p = uniq(paras[i % len(paras)], h)
        kind = (i + t["id"]) % 8
        if kind == 0:
            body = '<div class="split"><div class="txt"><p>%s</p></div><div class="art">%s</div></div>' % (p, art(seed, title))
        elif kind == 1:
            cards = "".join('<div class="c3">%s<h3>%s</h3><p>%s</p></div>' % (art(seed + j, title), (heads[(i + j) % 14]), uniq(paras[(i + j + 2) % len(paras)][:150], hh(heads[(i + j) % 14]))) for j in range(3))
            body = '<div class="cards3">%s</div>' % cards
        elif kind == 2:
            body = '<div class="full"><h3>%s</h3><p>%s</p><div class="art3">%s</div></div>' % (h, p, art(seed, title, True))
        elif kind == 3:
            cite = "ALMAS PHARMA Scientific Bureau" if lang == "en" else "ALMAS PHARMA Scientific Bureau — بغداد"
            body = '<div class="quote"><blockquote>%s</blockquote><cite>%s</cite></div>' % (p, cite)
        elif kind == 4:
            steps = "".join('<div class="step"><h3>%s</h3><p>%s</p></div>' % (heads[(i + j) % 14], uniq(paras[(i + j + 1) % len(paras)][:160], hh(heads[(i + j) % 14]))) for j in range(3))
            body = '<div class="steps">%s</div>' % steps
        elif kind == 5:
            body = "".join("<details><summary>%s</summary><p>%s</p></details>" % (heads[(i + j) % 14], uniq(paras[(i + j + 3) % len(paras)], hh(heads[(i + j) % 14]))) for j in range(3))
        elif kind == 6:
            figs = "".join('<figure>%s<figcaption>%s</figcaption></figure>' % (art(seed + j, title), heads[(i + j) % 14]) for j in range(4))
            body = '<div class="gallery">%s</div>' % figs
        else:
            tl = "".join('<div class="tl"><h3>%s</h3><p>%s</p></div>' % (heads[(i + j) % 14], uniq(paras[(i + j + 4) % len(paras)][:170], hh(heads[(i + j) % 14]))) for j in range(3))
            body = '<div class="timeline">%s</div>' % tl
        out.append('<section class="sec reveal"><div class="sec-head"><span class="sec-no">%02d</span><h2>%s</h2></div>%s</section>' % (i + 1, h, body))
    return "\n".join(out)


def build():
    (SITE / "assets").mkdir(parents=True, exist_ok=True)
    (SITE / "assets" / "style.css").write_text(CSS, encoding="utf-8")
    (SITE / "assets" / "app.js").write_text(JS, encoding="utf-8")
    (SITE / "assets" / "almas-logo.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 100" width="230" height="64"><g stroke="#fff" stroke-width="3" fill="none"><polygon points="56,6 82,6 96,22 69,48 42,22"/><line x1="42" y1="22" x2="96" y2="22"/><polyline points="56,6 59,22 69,48 79,22 82,6"/></g><g transform="translate(29,48)"><path d="M16,0 L40,0 L40,28 L16,28 A14,14 0 0,1 16,0Z" fill="#fff"/><path d="M40,0 L64,0 A14,14 0 0,1 64,28 L40,28Z" stroke="#fff" stroke-width="3" fill="none"/><path d="M48,21 C48,12 56,7 66,7 C66,17 58,22 48,21Z" stroke="#fff" stroke-width="2" fill="none"/></g><text x="122" y="42" font-family="Georgia,serif" font-weight="700" font-size="27" fill="#fff">ALMAS</text><text x="122" y="68" font-family="Georgia,serif" font-weight="700" font-size="25" fill="#fff">PHARMA</text><text x="123" y="86" font-family="Arial" font-size="10" letter-spacing="2" fill="#D4DCE8">SCIENTIFIC BUREAU</text></svg>', encoding="utf-8")
    (SITE / "assets" / "favicon.svg").write_text((SITE / "assets" / "almas-logo.svg").read_text(encoding="utf-8"), encoding="utf-8")

    entries = []
    for t in TOPICS:
        for lang in ("ar", "en"):
            p = t[lang]
            other = "en" if lang == "ar" else "ar"
            if lang == "ar":
                kicker, b1, b2 = "ALMAS PHARMA · SCIENTIFIC BUREAU · بغداد، العراق", "تواصل معنا", "طلب شراكة"
                cta_t, cta_x = "لنبدأ حواراً مثمراً حول «%s»" % p["title"], "تواصل معنا بخصوص «%s» عبر النموذج أو واتساب +964 771 055 7972" % p["title"]
                sw, swt = "../" + t["en"]["url"], "English"
                foot = "ALMAS PHARMA Scientific Bureau • BETTER HEALTH • A BRIGHTER TOMORROW • بغداد، العراق • +9647710557972 • info@almaspharma.com"
            else:
                kicker, b1, b2 = "ALMAS PHARMA · SCIENTIFIC BUREAU · BAGHDAD, IRAQ", "Contact Us", "Partnership Request"
                cta_t, cta_x = "Let us start a meaningful dialogue about %s" % p["title"], "Contact us about %s through the form or WhatsApp +964 771 055 7972" % p["title"]
                sw, swt = "../" + t["ar"]["url"], "العربية"
                foot = "ALMAS PHARMA Scientific Bureau • BETTER HEALTH • A BRIGHTER TOMORROW • Baghdad, Iraq • +9647710557972 • info@almaspharma.com"
            html = PAGE
            repl = {
                "@@LANG@@": lang, "@@DIR@@": p["dir"], "@@TITLE_SEO@@": p["title_seo"], "@@TITLE@@": p["title"],
                "@@DESC@@": p["description"].replace('"', "&quot;"), "@@CANONICAL@@": BASE + "/" + p["url"],
                "@@ALT_AR@@": BASE + "/ar/" + t["slug"] + ".html", "@@ALT_EN@@": BASE + "/en/" + t["slug"] + ".html",
                "@@BASE@@": BASE, "@@SWITCH@@": sw, "@@SWITCH_TEXT@@": swt, "@@NAV@@": nav_html(lang),
                "@@KICKER@@": kicker, "@@BTN1@@": b1, "@@BTN2@@": b2, "@@HEROART@@": art(t["id"] * 7, p["title"]),
                "@@STRIP@@": STRIP_AR if lang == "ar" else STRIP_EN, "@@SECTIONS@@": sections_html(t, lang),
                "@@CTATITLE@@": cta_t, "@@CTATEXT@@": cta_x, "@@FOOTER@@": foot,
            }
            for k, v in repl.items():
                html = html.replace(k, v)
            (SITE / p["url"]).write_text(html, encoding="utf-8")
            entries.append({"lang": lang, "url": p["url"], "title": p["title"], "description": p["description"]})
    sm = "\n".join('  <url><loc>%s/%s</loc><xhtml:link rel="alternate" hreflang="ar" href="%s/ar/%s.html"/><xhtml:link rel="alternate" hreflang="en" href="%s/en/%s.html"/></url>' % (BASE, e["url"], BASE, e["url"].split("/")[1].replace(".html", ""), BASE, e["url"].split("/")[1].replace(".html", "")) for e in entries)
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n%s\n</urlset>\n' % sm, encoding="utf-8")
    (SITE / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: " + BASE + "/sitemap.xml\n", encoding="utf-8")
    (SITE / "search-index.json").write_text(json.dumps(entries, ensure_ascii=False, indent=2), encoding="utf-8")
    print("flightpath-style pages written:", len(entries))


if __name__ == "__main__":
    build()
