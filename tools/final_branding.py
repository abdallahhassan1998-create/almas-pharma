# --- LEGACY GUARD (added 2026): these scripts were superseded by tools/build_v2.py
import sys as _sys
if __name__ == '__main__' and '--force-legacy' not in _sys.argv:
    raise SystemExit('LEGACY generator: use "python tools/build_v2.py". '
                     'Re-run with --force-legacy only if you intend to overwrite site/.')
# --- end guard
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"

CSS_EXTRA = r"""
.brandforms,.portrait,.newsarticle{opacity:1!important;transform:none!important}
.brandforms{background:linear-gradient(135deg,#08142C,#153263);color:#fff;border-radius:6px;padding:56px 44px;margin:70px 0;position:relative;overflow:hidden}
.brandforms:before{content:'';position:absolute;inset:0;background:radial-gradient(circle at 85% 15%,rgba(198,164,92,.22),transparent 45%)}
.brandforms .bf-head{position:relative;margin-bottom:28px}
.brandforms h2{font-family:Georgia,serif;font-size:36px;margin:8px 0;color:#fff}
.brandforms .eyebrow{color:#C6A45C}
.bf-grid{position:relative;display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px}
.bf{position:relative;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16);border-radius:5px;padding:20px;backdrop-filter:blur(8px);transition:.35s}
.bf:hover{transform:translateY(-6px);background:rgba(255,255,255,.12);border-color:rgba(198,164,92,.6)}
.bf svg{width:76px;height:76px;display:block;margin-bottom:12px}
.bf h3{font-family:Georgia,serif;font-size:18px;margin:0 0 4px;color:#fff}
.bf small{color:#CBD8EC;font-size:11px;letter-spacing:1.4px}
.bf-mark{position:absolute;top:14px;left:14px;font-family:Georgia,serif;font-size:9px;letter-spacing:1px;color:rgba(255,255,255,.55)}
.bf-photo{position:relative;margin-top:20px;border-radius:5px;overflow:hidden;max-height:330px}
.bf-photo img{width:100%;height:330px;object-fit:cover;opacity:.85}
.bf-photo:after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,20,44,.85),rgba(8,20,44,.1))}
.bf-photo span{position:absolute;z-index:2;bottom:22px;left:26px;font-family:Georgia,serif;font-size:22px;color:#fff}
.portrait{display:flex;gap:26px;align-items:flex-start;flex-wrap:wrap;background:#fff;border:1px solid #E3EAF3;border-radius:5px;padding:22px;margin:26px 0}
.portrait img{width:230px;height:300px;object-fit:cover;object-position:top;border-radius:4px;box-shadow:0 16px 36px rgba(11,24,51,.18)}
.portrait div{flex:1 1 320px}
.portrait h3{font-family:Georgia,serif;color:#0F2147;font-size:26px;margin:0 0 8px}
.portrait small{color:#7A8AA3;font-size:11px;display:block;margin-top:10px}
.newsarticle{background:#fff;border:1px solid #E3EAF3;border-radius:5px;padding:34px;margin:26px 0}
.newsarticle h3{font-family:Georgia,serif;color:#0F2147;font-size:27px;margin:0 0 6px}
.newsarticle .date{color:#C6A45C;font-size:11px;letter-spacing:2px;display:block;margin-bottom:18px}
.newsarticle h4{color:#0F2147;font-family:Georgia,serif;font-size:19px;margin:22px 0 8px}
.newsarticle p{margin:10px 0}.newsarticle li{margin:7px 0}
"""

BRAND_AR = """
<section class="brandforms reveal"><div class="bf-head"><span class="eyebrow">ALMAS PHARMA · BRAND VALUE</span><h2>أشكال دوائية بهوية ALMAS PHARMA</h2><p>نقدم المنتجات الدوائية بصياغة بصرية تعكس قيمة العلامة التجارية: انضباط علمي، هوية واضحة، وثقة تبنى مع الشركاء والقطاع الطبي.</p></div>
<div class="bf-grid">
<div class="bf"><span class="bf-mark">ALMAS PHARMA</span><svg viewBox="0 0 80 80"><rect x="6" y="24" width="68" height="32" rx="16" fill="#C6A45C"/><rect x="6" y="24" width="34" height="32" rx="16" fill="#fff"/><line x1="40" y1="24" x2="40" y2="56" stroke="#0F2147" stroke-width="2"/></svg><h3>الكبسولة</h3><small>CAPSULE</small></div>
<div class="bf"><span class="bf-mark">ALMAS PHARMA</span><svg viewBox="0 0 80 80"><circle cx="40" cy="40" r="27" fill="#fff" stroke="#C6A45C" stroke-width="3"/><line x1="40" y1="13" x2="40" y2="67" stroke="#0F2147" stroke-width="2"/><circle cx="40" cy="40" r="5" fill="#0F2147"/></svg><h3>القرص الدوائي</h3><small>TABLET</small></div>
<div class="bf"><span class="bf-mark">ALMAS PHARMA</span><svg viewBox="0 0 80 80"><path d="M30 10 H50 V55 A10 10 0 0 1 30 55Z" fill="#fff" stroke="#C6A45C" stroke-width="3"/><path d="M30 20 H50" stroke="#0F2147" stroke-width="2"/></svg><h3>الأمبولة</h3><small>VIAL</small></div>
<div class="bf"><span class="bf-mark">ALMAS PHARMA</span><svg viewBox="0 0 80 80"><rect x="10" y="16" width="60" height="48" rx="4" fill="#fff" stroke="#C6A45C" stroke-width="3"/><g fill="#0F2147"><circle cx="25" cy="31" r="6"/><circle cx="42" cy="31" r="6"/><circle cx="58" cy="31" r="6"/><circle cx="25" cy="49" r="6"/><circle cx="42" cy="49" r="6"/><circle cx="58" cy="49" r="6"/></g></svg><h3>شريط الأقراص</h3><small>BLISTER PACK</small></div>
</div>
<div class="bf-photo"><img src="../assets/images/pharma-002.jpg" alt="منتجات دوائية" loading="lazy"><span>ALMAS PHARMA · Better Health</span></div>
</section>
"""

BRAND_EN = """
<section class="brandforms reveal"><div class="bf-head"><span class="eyebrow">ALMAS PHARMA · BRAND VALUE</span><h2>Pharmaceutical Forms with ALMAS PHARMA Identity</h2><p>We present pharmaceutical products through a visual language that reflects brand value: scientific discipline, a clear identity and trust built with partners and the medical sector.</p></div>
<div class="bf-grid">
<div class="bf"><span class="bf-mark">ALMAS PHARMA</span><svg viewBox="0 0 80 80"><rect x="6" y="24" width="68" height="32" rx="16" fill="#C6A45C"/><rect x="6" y="24" width="34" height="32" rx="16" fill="#fff"/><line x1="40" y1="24" x2="40" y2="56" stroke="#0F2147" stroke-width="2"/></svg><h3>Capsule</h3><small>CAPSULE</small></div>
<div class="bf"><span class="bf-mark">ALMAS PHARMA</span><svg viewBox="0 0 80 80"><circle cx="40" cy="40" r="27" fill="#fff" stroke="#C6A45C" stroke-width="3"/><line x1="40" y1="13" x2="40" y2="67" stroke="#0F2147" stroke-width="2"/></svg><h3>Tablet</h3><small>TABLET</small></div>
<div class="bf"><span class="bf-mark">ALMAS PHARMA</span><svg viewBox="0 0 80 80"><path d="M30 10 H50 V55 A10 10 0 0 1 30 55Z" fill="#fff" stroke="#C6A45C" stroke-width="3"/></svg><h3>Vial</h3><small>VIAL</small></div>
<div class="bf"><span class="bf-mark">ALMAS PHARMA</span><svg viewBox="0 0 80 80"><rect x="10" y="16" width="60" height="48" rx="4" fill="#fff" stroke="#C6A45C" stroke-width="3"/><g fill="#0F2147"><circle cx="25" cy="31" r="6"/><circle cx="42" cy="31" r="6"/><circle cx="58" cy="31" r="6"/><circle cx="25" cy="49" r="6"/><circle cx="42" cy="49" r="6"/><circle cx="58" cy="49" r="6"/></g></svg><h3>Blister Pack</h3><small>BLISTER PACK</small></div>
</div>
<div class="bf-photo"><img src="../assets/images/pharma-003.png" alt="Pharmaceutical products" loading="lazy"><span>ALMAS PHARMA · Better Health</span></div>
</section>
"""

PORTRAIT_AR = '<section class="portrait reveal"><img src="../assets/images/dr-ridha-portrait.jpg" alt="الدكتور رضا الساعدي"><div><h3>الدكتور رضا الساعدي</h3><p>المؤسس والرئيس التنفيذي — ALMAS PHARMA Scientific Bureau</p><p>يقود الشركة برؤية تركز على Entwicklung العلاقات المهنية، والتواصل المؤسسي، واستكشاف فرص التعاون الإقليمي في قطاع الصناعات الدوائية وفق المعايير العلمية والتنظيمية المعتمدة.</p><small>بورتريه مؤسسي — ALMAS PHARMA</small></div></section>'.replace("Entwicklung ", "تطوير ")
PORTRAIT_EN = '<section class="portrait reveal"><img src="../assets/images/dr-ridha-portrait.jpg" alt="Dr. Ridha Alsaedi"><div><h3>Dr. Ridha Alsaedi</h3><p>Founder &amp; Chief Executive Officer — ALMAS PHARMA Scientific Bureau</p><p>He leads the company with a vision focused on developing professional relationships, institutional engagement and exploring regional cooperation opportunities in the pharmaceutical industry under approved scientific and regulatory standards.</p><small>Corporate portrait — ALMAS PHARMA</small></div></section>'

ARTICLE_AR = """
<article class="newsarticle reveal"><span class="date">ALMAS PHARMA · زيارة عمل · الأردن</span><h3>ALMAS PHARMA في المملكة الأردنية الهاشمية — زيارة عمل ورؤية إقليمية لتعزيز التعاون في قطاع الصناعات الدوائية</h3>
<p>تؤمن ALMAS PHARMA بأن بناء العلاقات المهنية العابرة للحدود خطوة أساسية نحو تطوير قطاع الصناعات الدوائية، وفتح آفاق جديدة للتعاون بين الشركات والمؤسسات العاملة في المجال الطبي والدوائي.</p>
<p>وفي إطار هذه الرؤية، شهدت المملكة الأردنية الهاشمية زيارة عمل للدكتور رضا الساعدي، المؤسس والرئيس التنفيذي للشركة، في خطوة تعكس اهتمامها بتعزيز التواصل المهني في المنطقة، واستكشاف فرص التعاون في الأسواق الإقليمية، وتطوير علاقاتها مع الجهات ذات الصلة بقطاع الدواء والرعاية الصحية.</p>
<h4>الأردن ضمن التوجه الإقليمي للشركة</h4><p>تنظر الشركة إلى التعاون الإقليمي بوصفه أحد المسارات المهمة لتطوير أعمالها وتوسيع نطاق علاقاتها المهنية، ويأتي الاهتمام بالسوق الأردني ضمن توجهها نحو بناء قنوات تواصل مع الجهات العاملة في الصناعات الدوائية، والتعرف على إمكانات التعاون التجاري والمهني، وتبادل المعرفة وفهم احتياجات الأسواق.</p>
<h4>مجالات الاهتمام والتعاون في السوق الأردني</h4><ul><li>التواصل مع شركات ومصانع الأدوية والجهات العاملة في القطاع الدوائي.</li><li>استكشاف فرص التعاون التجاري والتمثيل الدوائي وفق الأطر النظامية.</li><li>التعرف على المنتجات الدوائية وفرص تطوير حضورها في الأسواق.</li><li>بحث إمكانات التعاون في مجالات التسويق والترويج العلمي.</li><li>تبادل الخبرات والمعلومات المتعلقة باحتياجات الأسواق الدوائية.</li><li>تطوير قنوات التواصل بين المؤسسات والشركات في المنطقة.</li><li>دراسة فرص التعاون في التوريد والتوزيع وفق المتطلبات التنظيمية.</li></ul>
<h4>جسور تعاون بين العراق والأردن</h4><p>تولي الشركة اهتماماً بالعلاقات المهنية بين العراق والأردن، وتسعى إلى استكشاف المساحات المشتركة التي تدعم التعاون بين المؤسسات والشركات في القطاع الدوائي، انطلاقاً من أهمية التواصل الإقليمي في بناء علاقات عمل مستدامة وتبادل الخبرات.</p>
<h4>الخطوة التالية نحو تعاون مستدام</h4><p>تؤكد ALMAS PHARMA استمرار اهتمامها بتطوير علاقاتها المهنية في الأردن والمنطقة، وترحب بالتواصل مع شركات الأدوية والمصانع والمؤسسات والجهات ذات الصلة لبحث فرص التعاون وتبادل الخبرات وبناء علاقات مهنية قائمة على الوضوح والثقة والمصالح المشتركة.</p>
<p>العلم | الشراكة | صحة أفضل — الأفراد | المنتجات | الإمكانات</p></article>
"""

ARTICLE_EN = """
<article class="newsarticle reveal"><span class="date">ALMAS PHARMA · Field visit · Jordan</span><h3>ALMAS PHARMA in the Hashemite Kingdom of Jordan — A working visit and a regional vision for pharmaceutical cooperation</h3>
<p>ALMAS PHARMA believes that building cross-border professional relationships is a fundamental step toward developing the pharmaceutical industry and opening new avenues for cooperation between companies and institutions working in the medical and pharmaceutical fields.</p>
<p>Within this vision, the Hashemite Kingdom of Jordan hosted a working visit by Dr. Ridha Alsaedi, Founder and Chief Executive Officer of the company, reflecting its commitment to strengthening professional communication in the region, exploring cooperation opportunities in regional markets and developing relations with stakeholders in the pharmaceutical and healthcare sectors.</p>
<h4>Jordan within the company's regional orientation</h4><p>The company views regional cooperation as one of the key paths for developing its business and expanding its professional network. Interest in the Jordanian market forms part of its effort to build communication channels with pharmaceutical industry stakeholders, understand cooperation potential and exchange knowledge about market needs.</p>
<h4>Areas of interest and cooperation in the Jordanian market</h4><ul><li>Engaging pharmaceutical companies, manufacturers and sector institutions.</li><li>Exploring commercial cooperation and pharmaceutical representation within regulatory frameworks.</li><li>Understanding pharmaceutical products and opportunities to strengthen their market presence.</li><li>Examining cooperation in scientific marketing and medical promotion.</li><li>Exchanging expertise and information on pharmaceutical market needs.</li><li>Developing communication channels between institutions and companies in the region.</li><li>Studying cooperation in supply and distribution under applicable regulatory requirements.</li></ul>
<h4>Bridges of cooperation between Iraq and Jordan</h4><p>The company attaches importance to professional relations between Iraq and Jordan and seeks to identify shared space that supports cooperation between institutions and companies in the pharmaceutical sector, building on the value of regional communication for sustainable relationships and knowledge exchange.</p>
<h4>The next step toward sustainable cooperation</h4><p>ALMAS PHARMA reaffirms its continued interest in developing professional relations in Jordan and the wider region, and welcomes communication with pharmaceutical companies, manufacturers, institutions and relevant stakeholders to discuss cooperation opportunities and build relationships based on clarity, trust and shared interests.</p>
<p>Science | Partnership | Better Health — People | Products | Possibilities</p></article>
"""


def inject(path, marker, block):
    if not path.exists():
        return False
    t = path.read_text(encoding="utf-8")
    if "bf-grid" in t and "brandforms" in block:
        return False
    t = t.replace(marker, block + "\n" + marker, 1)
    path.write_text(t, encoding="utf-8")
    return True


css = SITE / "assets" / "style.css"
if ".brandforms{" not in css.read_text(encoding="utf-8"):
    css.write_text(css.read_text(encoding="utf-8") + CSS_EXTRA, encoding="utf-8")

for lang, brand, portrait, article in (("ar", BRAND_AR, PORTRAIT_AR, ARTICLE_AR), ("en", BRAND_EN, PORTRAIT_EN, ARTICLE_EN)):
    base = SITE / lang
    inject(base / "home.html", '<div class="cta">', brand)
    inject(base / "leadership.html", '<div class="cta">', portrait)
    inject(base / "news.html", '<div class="cta">', article)
print("branding, portrait and Jordan article applied")
