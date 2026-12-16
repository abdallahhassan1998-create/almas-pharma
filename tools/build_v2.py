# -*- coding: utf-8 -*-
"""ALMAS PHARMA — static site generator v2.
Regenerates the same 150 URLs as v1 (75 ar + 75 en) with a new design system,
correct SEO, full navigation and functional pages.
Run: python tools/build_v2.py
"""
import html
import json
import os
import sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
DATA = os.path.join(ROOT, 'data')
sys.path.insert(0, os.path.join(ROOT, 'tools'))

import content_data as C          # noqa: E402
import content_pages as P         # noqa: E402

TOPICS = json.load(open(os.path.join(DATA, 'topics.json'), encoding='utf-8'))
IMAGES = json.load(open(os.path.join(DATA, 'images.json'), encoding='utf-8'))
META = json.load(open(os.path.join(DATA, 'image_meta.json'), encoding='utf-8'))
BY_FILE = {os.path.basename(x['file']): x for x in IMAGES}

BASE = C.BASE_URL
TODAY = date.today().isoformat()
ORDER = ["company", "services", "processes", "products", "partners", "markets", "medical", "news", "contact"]
NAV_LABELS = {
    "company": ("الشركة", "Company"),
    "services": ("الخدمات", "Services"),
    "processes": ("آليات العمل", "Process"),
    "products": ("المنتجات", "Products"),
    "partners": ("الشركاء", "Partners"),
    "markets": ("الأسواق", "Markets"),
    "medical": ("القطاع الطبي", "Medical"),
    "news": ("المعارف", "Knowledge"),
    "contact": ("التواصل", "Contact"),
}
ALT_TOPIC = {
    "company": ("بيئة عمل مؤسسية", "corporate environment"),
    "services": ("بيئة عمل صيدلانية", "pharmaceutical workplace"),
    "processes": ("مختبر تحليلات دوائية", "pharmaceutical laboratory"),
    "products": ("منتجات دوائية", "pharmaceutical products"),
    "partners": ("اجتماع عمل علمي", "scientific business meeting"),
    "markets": ("مستودع أدوية ولوجستيات", "pharmaceutical warehouse and logistics"),
    "medical": ("فريق طبي", "medical team"),
    "news": ("مؤتمر علمي", "scientific conference"),
    "contact": ("صيدلية مستشفى", "hospital pharmacy"),
}
IN_PRACTICE = {
    "company": ("كيف يظهر ذلك في العمل المؤسسي", "How this shows up in institutional practice"),
    "services": ("كيف تُنفَّذ هذه الخدمة", "How this service is delivered"),
    "processes": ("كيف تسير هذه المرحلة", "How this stage runs"),
    "products": ("كيف تُعرض بيانات المنتج", "How product data is presented"),
    "partners": ("كيف تُدار هذه الشراكة", "How this partnership is managed"),
    "markets": ("كيف تُقرأ هذه السوق", "How this market is read"),
    "medical": ("كيف يُبنى المحتوى الطبي", "How the medical content is built"),
    "news": ("كيف يُدار هذا المحتوى", "How this content is managed"),
    "contact": ("كيف يُوجَّه الطلب", "How the request is routed"),
}
OUTPUTS = {
    "company": (("المحاور الثلاثة في الملف المؤسسي", "The three axes of the institutional file"),
                ("ما نتولاه فعليًا في هذا الجانب، وليس ما نعلنه فقط.", "What we actually handle here, not only what we announce.")),
    "services": (("ما تحصل عليه من هذه الخدمة", "What you get from this service"),
                 ("ثلاثة مخرجات ملموسة تُسلَّم للشريك في نهاية العمل.", "Three concrete outputs delivered to the partner at the end of the work.")),
    "processes": (("مخرجات هذه المرحلة", "Outputs of this stage"),
                  ("لا ننتقل إلى المرحلة التالية قبل إغلاق هذه المخرجات.", "We do not move to the next stage before closing these outputs.")),
    "products": (("ما تجده في هذا القسم", "What you find in this section"),
                 ("بيانات منظمة تُقرأ بسرعة من الطبيب والصيدلي والمشتري.", "Structured data read quickly by physicians, pharmacists and buyers.")),
    "partners": (("ما يشمله التعاون", "What the cooperation covers"),
                 ("التزامات متبادلة مكتوبة، لكل طرف دور واضح.", "Written mutual obligations, with a clear role for each side.")),
    "markets": (("ما يتضمنه التحليل", "What the analysis includes"),
                ("قرار الدخول أو التأجيل يُبنى على هذه العناصر مجتمعة.", "The decision to enter or defer is built on these elements together.")),
    "medical": (("ما يحتويه المحتوى الطبي", "What the medical content contains"),
                ("كل مادة تُراجع قبل النشر، ولكل جمهور نسخة مناسبة.", "Every item is reviewed before publication, with a version suited to each audience.")),
    "news": (("ما تجده في هذا القسم", "What you find here"),
             ("محتوى محدود المصدر، يُحدَّث من لوحة الإدارة.", "Sourced content, updated from the admin panel.")),
    "contact": (("كيف نتعامل مع طلبك", "How we handle your request"),
                ("خطوات واضحة من استلام الطلب إلى الرد الرسمي.", "Clear steps from request intake to official response.")),
}

STEPS_HEAD = {
    "company": (("كيف يسير الملف مؤسسيًا", "How the file moves institutionally"),
                ("أربع مراحل بمسؤول محدد في كل واحدة.", "Four stages, each with a named owner.")),
    "services": (("كيف تُسلَّم هذه الخدمة", "How this service is delivered"),
                 ("مسار واحد من التحليل إلى قياس الأثر.", "One route from analysis to impact measurement.")),
    "processes": (("ترتيب المراحل", "The order of stages"),
                  ("لا تُختصر مرحلة على حساب أخرى.", "No stage is skipped at the expense of another.")),
    "products": (("من البيانات إلى النشر", "From data to publication"),
                 ("أربع خطوات تحمي دقة المعلومة.", "Four steps that protect data accuracy.")),
    "partners": (("من الطلب إلى الشراكة", "From request to partnership"),
                 ("أربع مراحل واضحة قبل التوقيع وبعده.", "Four clear stages before and after signing.")),
    "markets": (("من الدراسة إلى التغطية", "From study to coverage"),
                ("كل خطوة تُقاس قبل الانتقال إلى التالية.", "Each step is measured before moving on.")),
    "medical": (("من السؤال إلى الرد", "From question to answer"),
                ("مسار موثق يحمي دقة المعلومة العلمية.", "A documented path protecting scientific accuracy.")),
    "news": (("دورة نشر المحتوى", "The content publishing cycle"),
             ("من التحرير إلى التحديث، بمراجعة في المنتصف.", "From drafting to updating, with review in between.")),
    "contact": (("من الاستلام إلى الرد", "From intake to response"),
                ("أربع خطوات، كل واحدة بمرجع.", "Four steps, each with a reference.")),
}

PROMOS = {
    "company": ("leadership.html", "قيادة الملفات", "Leadership", "من يقود القرار العلمي والتنظيمي في الشركة.", "Who leads scientific and regulatory decisions."),
    "services": ("representation.html", "التمثيل الدوائي", "Representation", "نطاق مكتوب وصلاحيات محددة من أول يوم.", "A written scope and defined mandate from day one."),
    "processes": ("representation-process.html", "آلية التمثيل", "Process", "خمس مراحل من أول اتصال إلى أول تقرير.", "Five stages from first contact to first report."),
    "products": ("product-search.html", "البحث في المنتجات", "Product search", "ابحث بالاسم أو المادة الفعالة أو التصنيف.", "Search by name, active ingredient or category."),
    "partners": ("representation-request.html", "طلب التمثيل", "Representation request", "أرسل بيانات الشركة والمنتج والسوق المستهدف.", "Send company, product and target market details."),
    "markets": ("iraq.html", "السوق العراقي", "Iraq market", "السوق الأساسي: تغطية متعددة القنوات.", "The primary market: multi-channel coverage."),
    "medical": ("for-physicians.html", "للأطباء", "For physicians", "معلومة تخدم القرار السريري بمصدر واضح.", "Information that serves the clinical decision."),
    "news": ("faq.html", "الأسئلة الشائعة", "FAQ", "إجابات مباشرة عن الأسئلة المتكررة.", "Direct answers to recurring questions."),
    "contact": ("partnership-request.html", "طلب شراكة", "Partnership", "نموذج رسمي لطلب شراكة أو وكالة.", "An official partnership or agency request."),
}

UI = {
    "ar": {"skip": "تخطي إلى المحتوى", "home": "الرئيسية", "menu": "القائمة", "close": "إغلاق",
           "search": "بحث", "search_ph": "ابحث في الموقع…", "lang": "English",
           "lang_label": "تغيير اللغة إلى الإنجليزية", "cta": "طلب شراكة", "contact": "تواصل معنا",
           "open": "فتح القائمة", "address": "بغداد، العراق", "phone": "هاتف", "email": "بريد إلكتروني",
           "hours": "الأحد – الخميس · 9:00 – 17:00", "rights": "جميع الحقوق محفوظة", "wa": "واتساب",
           "top": "العودة إلى الأعلى", "privacy": "سياسة الخصوصية", "terms": "الشروط والأحكام"},
    "en": {"skip": "Skip to content", "home": "Home", "menu": "Menu", "close": "Close",
           "search": "Search", "search_ph": "Search the site…", "lang": "العربية",
           "lang_label": "Switch language to Arabic", "cta": "Partnership", "contact": "Contact us",
           "open": "Open menu", "address": "Baghdad, Iraq", "phone": "Phone", "email": "Email",
           "hours": "Sunday – Thursday · 9:00 – 17:00", "rights": "All rights reserved", "wa": "WhatsApp",
           "top": "Back to top", "privacy": "Privacy policy", "terms": "Terms & conditions"},
}

SECTION_TAIL = {
    "ar": {"company": "ALMAS PHARMA — بغداد، العراق.",
           "services": "تمثيل وتسجيل وتسويق علمي وتوزيع في العراق والأردن.",
           "processes": "خطوات موثقة من تقييم الملف إلى تقرير الأداء.",
           "products": "بيانات منتجات موثقة وبحث فوري في الدليل.",
           "partners": "نطاق مكتوب وتقارير دورية وعلاقة طويلة الأمد.",
           "markets": "العراق والأردن: متطلبات ومقارنة قبل الدخول.",
           "medical": "محتوى موجّه للطبيب والصيدلي والمستشفى.",
           "news": "أخبار ومواد تعليمية ومصطلحات دوائية.",
           "contact": "هاتف +964 771 055 7972 وبريد رسمي."},
    "en": {"company": "ALMAS PHARMA — Baghdad, Iraq.",
           "services": "Representation, registration, scientific marketing and distribution.",
           "processes": "Documented steps from file assessment to reporting.",
           "products": "Documented product data with instant directory search.",
           "partners": "Written scope, periodic reporting and long-term relations.",
           "markets": "Iraq and Jordan: requirements and comparison before entry.",
           "medical": "Reviewed content for physicians, pharmacists and hospitals.",
           "news": "News, educational material and pharmaceutical terminology.",
           "contact": "Phone +964 771 055 7972 and official email."},
}

ICONS = {
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a12 12 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "pin": '<path d="M12 21s7-6.1 7-11a7 7 0 1 0-14 0c0 4.9 7 11 7 11z"/><circle cx="12" cy="10" r="2.6"/>',
    "whatsapp": '<path d="M20 12a8 8 0 0 1-11.8 7L4 20l1.1-4A8 8 0 1 1 20 12z"/><path d="M9.2 9.4c.3 2.3 2.1 4.1 4.4 4.4l1-1.2 1.6.6v1.4c0 .5-.4.9-.9.9-3.6-.2-6.5-3.1-6.7-6.7 0-.5.4-.9.9-.9H11l.6 1.6z"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "close": '<path d="M6 6l12 12M18 6 6 18"/>',
    "chevron": '<path d="m6 9 6 6 6-6"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "check": '<path d="m4 12 5 5L20 6"/>',
    "shield": '<path d="M12 3 5 6v6c0 4.4 3 8 7 9 4-1 7-4.6 7-9V6z"/><path d="m9 12 2 2 4-4"/>',
    "pill": '<rect x="3" y="8" width="18" height="8" rx="4"/><path d="M12 8v8"/>',
    "truck": '<path d="M3 7h10v9H3z"/><path d="M13 10h4l3 3v3h-7z"/><circle cx="7" cy="18.5" r="1.6"/><circle cx="17" cy="18.5" r="1.6"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 3 2.6 15 0 18M12 3c-2.6 3-2.6 15 0 18"/>',
    "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.4 2.7-5.6 6-5.6s6 2.2 6 5.6"/><path d="M16 5.5a3 3 0 0 1 0 5.6M18 20c0-2.4-.9-4.2-2.4-5.3"/>',
    "file": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M8 3v4M16 3v4M3 11h18"/>',
    "book": '<path d="M4 5a2 2 0 0 1 2-2h6v18H6a2 2 0 0 1-2-2z"/><path d="M20 5a2 2 0 0 0-2-2h-6v18h6a2 2 0 0 0 2-2z"/>',
    "chart": '<path d="M4 20V4M4 20h16"/><path d="M8 16v-5M12 16V7M16 16v-3"/>',
    "award": '<circle cx="12" cy="9" r="5"/><path d="m8.5 13.5-1 7.5 4.5-2.6 4.5 2.6-1-7.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5.5l3.5 2"/>',
    "target": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r="1"/>',
    "microscope": '<path d="M6 21h12M9 21V9a3 3 0 0 1 6 0v3"/><path d="M7 12h7M13 8l3 3"/><circle cx="17" cy="18" r="2"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
    "list": '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
    "stethoscope": '<path d="M6 3v6a4 4 0 0 0 8 0V3"/><path d="M10 13v3a4 4 0 0 0 8 0v-2"/><circle cx="18" cy="11" r="2"/>',
    "building": '<rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2M10 21v-3h4v3"/>',
    "handshake": '<path d="m3 12 4-4 4 3 2-2 4 3 4-3v6l-5 5-4-4-3 3-4-4z"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
    "arrow-up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
}


def e(s):
    return html.escape(str(s), quote=True)


def L(lang, pair):
    if isinstance(pair, dict):
        return pair[lang]
    return pair[0] if lang == "ar" else pair[1]


def icon(name):
    cls = "icon icon--arrow" if name == "arrow" else "icon"
    return '<svg class="%s" viewBox="0 0 24 24" aria-hidden="true" focusable="false">%s</svg>' % (cls, ICONS.get(name, ICONS["info"]))


def credit_for(file_path, lang):
    rec = BY_FILE.get(os.path.basename(file_path))
    if not rec:
        return ""
    label = "المصدر: ويكيميديا كومنز" if lang == "ar" else "Source: Wikimedia Commons"
    artist = rec.get("artist") or ("مساهم في ويكيميديا كومنز" if lang == "ar" else "Wikimedia Commons contributor")
    return ('<figcaption class="credit">%s · <a href="%s" target="_blank" rel="noopener nofollow">%s</a> · %s</figcaption>'
            % (e(label), e(rec.get("source", "https://commons.wikimedia.org/")), e(artist), e(rec.get("license", ""))))


def img_block(file_path, alt, sizes, eager=False, cls=""):
    name = os.path.basename(file_path)
    info = META.get(name)
    if not info:
        return '<img src="../%s" alt="%s" loading="lazy" decoding="async">' % (e(file_path), e(alt))
    base, w, h = info["base"], info["w"], info["h"]
    w480 = min(480, w)
    srcset = "../assets/img/%s-%d.webp %dw, ../assets/img/%s-%d.webp %dw" % (base, w480, w480, base, w, w)
    attrs = ('width="%d" height="%d" srcset="%s" sizes="%s" alt="%s" decoding="async"'
             % (w, h, srcset, sizes, e(alt)))
    attrs += ' fetchpriority="high" loading="eager"' if eager else ' loading="lazy"'
    if cls:
        attrs += ' class="%s"' % cls
    return '<img src="../assets/img/%s-%d.webp" %s>' % (base, w, attrs)


# ---------------------------------------------------------------- navigation
def topics_by_section():
    out = {k: [] for k in ORDER}
    for t in TOPICS:
        out[t["section"]].append(t)
    for k in out:
        out[k].sort(key=lambda x: x["id"])
    return out


SEC = topics_by_section()


def t_title(t, lang):
    return t[lang]["title"]


def file_of(t, lang):
    return t[lang]["url"].split("/", 1)[1]


def build_mega(key, lang):
    items = SEC[key]
    half = (len(items) + 1) // 2
    cols = [items[:half], items[half:]] if len(items) > 6 else [items]
    cols = [c for c in cols if c]
    promo_slug, p_ar, p_en, d_ar, d_en = PROMOS[key]
    promo = ('<div class="mega__promo"><div><strong>%s</strong><p>%s</p></div>'
             '<a class="link-arrow" href="%s">%s %s</a></div>'
             % (e(L(lang, (p_ar, p_en))), e(L(lang, (d_ar, d_en))), promo_slug,
                e(L(lang, ("اكتشف", "Explore"))), icon("arrow")))
    out = []
    for i, col in enumerate(cols):
        head = L(lang, NAV_LABELS[key]) if i == 0 else L(lang, ("المزيد", "More"))
        links = "".join('<li><a href="%s">%s</a></li>' % (file_of(t, lang), e(t_title(t, lang))) for t in col)
        out.append('<div class="mega__col"><h3>%s</h3><ul class="mega__list">%s</ul></div>' % (e(head), links))
    return ('<div class="mega mega--%d" role="group" aria-label="%s">%s%s</div>'
            % (len(cols) + 1, e(L(lang, NAV_LABELS[key])), "".join(out), promo))


def build_header(lang, slug, section, other_file):
    u = UI[lang]
    other_path = "%s/%s" % ("en" if lang == "ar" else "ar", other_file)
    nav_items = []
    for key in ORDER:
        label = L(lang, NAV_LABELS[key])
        hub = C.SECTION_TITLES[key]["hub"]
        nav_items.append(
            '<li class="nav__item has-mega"><a class="nav__link" href="%s.html"%s aria-expanded="false" aria-haspopup="true">%s%s</a>%s</li>'
            % (hub, ' aria-current="page"' if slug == hub else "", e(label), icon("chevron"),
               build_mega(key, lang)))
    groups = []
    for key in ORDER:
        links = "".join('<li><a href="%s">%s</a></li>' % (file_of(t, lang), e(t_title(t, lang))) for t in SEC[key])
        groups.append('<details class="drawer__group"><summary>%s %s</summary><ul class="drawer__links">%s</ul></details>'
                      % (e(L(lang, NAV_LABELS[key])), icon("chevron"), links))
    topbar = (
        '<div class="topbar"><div class="container topbar__in">'
        '<ul class="topbar__list">'
        '<li>%s<a href="tel:%s" dir="ltr">%s</a></li>'
        '<li>%s<a href="mailto:%s">%s</a></li>'
        '<li>%s<span>%s</span></li></ul>'
        '<div class="topbar__right">'
        '<span class="topbar__badge">%s</span><span class="topbar__sep"></span>'
        '<a class="lang-top" href="../%s" hreflang="%s" lang="%s" aria-label="%s">%s%s</a>'
        '</div></div></div>'
        % (icon("phone"), C.COMPANY["phone"], C.COMPANY["phone_fmt"],
           icon("mail"), C.COMPANY["email"], C.COMPANY["email"],
           icon("pin"), e(u["address"]),
           e(C.COMPANY["tagline_ar"] if lang == "ar" else C.COMPANY["tagline_en"]),
           other_path, "en" if lang == "ar" else "ar", "en" if lang == "ar" else "ar",
           e(u["lang_label"]), e(u["lang"]), icon("globe")))
    header = (
        '<header class="site-header"><div class="container site-header__in">'
        '<a class="brand" href="home.html" aria-label="ALMAS PHARMA — Scientific Bureau">'
        '<img src="../assets/almas-logo.svg" alt="ALMAS PHARMA — Scientific Bureau" width="236" height="56"></a>'
        '<nav class="nav" aria-label="%s"><ul class="nav__list">%s</ul></nav>'
        '<div class="header-actions">'
        '<button class="icon-btn" type="button" data-search-open aria-label="%s">%s</button>'
        '<a class="lang-switch" href="../%s" hreflang="%s" lang="%s">%s%s</a>'
        '<a class="btn btn--primary btn--sm" href="partnership-request.html">%s</a>'
        '<button class="icon-btn nav-toggle" type="button" aria-expanded="false" aria-controls="drawer" aria-label="%s">%s</button>'
        '</div></div></header>'
        % (e(L(lang, ("القائمة الرئيسية", "Main navigation"))), "".join(nav_items),
           e(u["search"]), icon("search"), other_path, "en" if lang == "ar" else "ar",
           "en" if lang == "ar" else "ar", e(u["lang"]), icon("globe"), e(u["cta"]), e(u["open"]), icon("menu")))
    drawer = (
        '<div class="drawer" id="drawer" aria-hidden="true">'
        '<button class="drawer__scrim" type="button" data-drawer-close aria-label="%s"></button>'
        '<div class="drawer__panel" role="dialog" aria-modal="true" aria-label="%s">'
        '<div class="drawer__head"><a class="brand" href="home.html"><img src="../assets/almas-logo.svg" alt="ALMAS PHARMA" width="236" height="56"></a>'
        '<button class="icon-btn" type="button" data-drawer-close aria-label="%s">%s</button></div>'
        '<div class="drawer__body">%s'
        '<div class="drawer__cta"><a class="btn btn--primary btn--block" href="partnership-request.html">%s</a>'
        '<a class="btn btn--ghost btn--block" href="contact.html">%s</a></div>'
        '<div class="drawer__contact">'
        '<a href="tel:%s">%s<span dir="ltr">%s</span></a>'
        '<a href="mailto:%s">%s<span>%s</span></a>'
        '<a href="%s" target="_blank" rel="noopener">%s<span>%s</span></a>'
        '</div></div></div></div>'
        % (e(u["close"]), e(u["menu"]), e(u["close"]), icon("close"), "".join(groups), e(u["cta"]), e(u["contact"]),
           C.COMPANY["phone"], icon("phone"), C.COMPANY["phone_fmt"],
           C.COMPANY["email"], icon("mail"), C.COMPANY["email"],
           C.COMPANY["whatsapp"], icon("whatsapp"), e(u["wa"])))
    search = (
        '<div class="search" id="search" aria-hidden="true" role="dialog" aria-modal="true" aria-label="%s">'
        '<div class="search__panel"><div class="search__bar">%s'
        '<label class="sr-only" for="search-input">%s</label>'
        '<input class="search__input" id="search-input" type="search" placeholder="%s" autocomplete="off">'
        '<button class="icon-btn" type="button" data-search-close aria-label="%s">%s</button></div>'
        '<ul class="search__results" aria-live="polite"></ul></div></div>'
        % (e(u["search"]), icon("search"), e(u["search"]), e(u["search_ph"]), e(u["close"]), icon("close")))
    return topbar, header, drawer, search


def title_of_slug(sl, lang):
    for t in TOPICS:
        if t["slug"] == sl:
            return t_title(t, lang)
    return sl


def build_footer(lang):
    u = UI[lang]
    quick = ["about", "vision-mission", "values", "leadership", "methodology"]
    svc = ["representation", "registration", "scientific-marketing", "distribution", "market-development"]
    q_links = "".join('<li><a href="%s.html">%s</a></li>' % (sl, e(title_of_slug(sl, lang))) for sl in quick)
    s_links = "".join('<li><a href="%s.html">%s</a></li>' % (sl, e(title_of_slug(sl, lang))) for sl in svc)
    return (
        '<footer class="site-footer"><div class="container">'
        '<div class="footer__grid">'
        '<div class="footer__brand"><a href="home.html" aria-label="ALMAS PHARMA">'
        '<img src="../assets/almas-logo-light.svg" alt="ALMAS PHARMA — Scientific Bureau" width="236" height="56" loading="lazy"></a>'
        '<p>%s</p><p class="footer-note">%s</p></div>'
        '<div><h3>%s</h3><ul class="footer__list">%s</ul></div>'
        '<div><h3>%s</h3><ul class="footer__list">%s</ul></div>'
        '<div><h3>%s</h3><ul class="footer__contact">'
        '<li>%s<span dir="ltr">%s</span></li>'
        '<li>%s<a href="mailto:%s">%s</a></li>'
        '<li>%s<span>%s</span></li><li>%s<span>%s</span></li></ul>'
        '<a class="btn btn--outline-light btn--sm mt-4" href="%s" target="_blank" rel="noopener">%s %s</a></div>'
        '</div>'
        '<div class="footer__legal"><p class="m-0">© <span data-year>2026</span> ALMAS PHARMA. %s</p>'
        '<ul><li><a href="privacy.html">%s</a></li><li><a href="terms.html">%s</a></li>'
        '<li><a href="faq.html">FAQ</a></li><li><a href="glossary.html">%s</a></li>'
        '<li><a href="../sitemap.xml">%s</a></li></ul></div>'
        '</div></footer>'
        % (e(L(lang, ("مكتب علمي دوائي في بغداد يعمل على تمثيل شركات ومصانع الأدوية وتطوير حضورها في العراق والأردن.",
                      "A pharmaceutical scientific bureau in Baghdad representing pharmaceutical companies and manufacturers and developing their presence in Iraq and Jordan."))),
           e(C.COMPANY["tagline_ar"] if lang == "ar" else C.COMPANY["tagline_en"]),
           e(L(lang, ("الشركة", "Company"))), q_links,
           e(L(lang, ("الخدمات", "Services"))), s_links,
           e(L(lang, ("التواصل", "Contact"))),
           icon("phone"), e(C.COMPANY["phone_fmt"]),
           icon("mail"), C.COMPANY["email"], e(C.COMPANY["email"]),
           icon("pin"), e(u["address"]), icon("clock"), e(u["hours"]),
           C.COMPANY["whatsapp"], e(u["wa"]), icon("arrow"),
           e(u["rights"]), e(u["privacy"]), e(u["terms"]),
           e(L(lang, ("المصطلحات", "Glossary"))), e(L(lang, ("خريطة الموقع", "Sitemap")))))


# ---------------------------------------------------------------- blocks
def norm_card(it):
    if isinstance(it, dict):
        return it
    return {"icon": it[0], "title": it[1], "text": it[2]}


def section_head(b, lang, cls=""):
    if not b.get("title"):
        return ""
    return ('<div class="section__head%s"><span class="eyebrow">%s</span><h2>%s</h2>%s</div>'
            % (cls, e(L(lang, b.get("eyebrow", ("", "")))), e(L(lang, b["title"])),
               ('<p>%s</p>' % e(L(lang, b["lead"]))) if b.get("lead") else ""))


def block_cards(b, lang, dark=False):
    items = [norm_card(x) for x in b["items"]]
    n = len(items)
    cols = 4 if n == 4 else (3 if n >= 5 else max(2, n))
    cards = []
    for it in items:
        title = e(L(lang, it["title"]))
        text = e(L(lang, it["text"]))
        tile = "icon-tile" + (" icon-tile--gold" if (b.get("light") or it.get("light") or dark) else "")
        inner = '<span class="%s">%s</span><h3>%s</h3><p>%s</p>' % (tile, icon(it.get("icon", "check")), title, text)
        if it.get("href"):
            inner += '<span class="card__more link-arrow">%s %s</span>' % (e(L(lang, ("اقرأ المزيد", "Read more"))), icon("arrow"))
            cards.append('<article class="card card--link%s"><a href="%s">%s</a></article>'
                         % (" card--dark" if dark else "", it["href"], inner))
        else:
            cards.append('<article class="card%s">%s</article>' % (" card--dark" if dark else "", inner))
    cls = "section" + (" section--dark" if dark else "")
    if b.get("alt"):
        cls += " section--alt"
    if b.get("compact"):
        cls += " section--tight"
    return '<section class="%s"><div class="container">%s<div class="grid grid-%d">%s</div></div></section>' % (
        cls, section_head(b, lang), cols, "".join(cards))


def block_steps(b, lang, dark=False):
    steps = []
    for s in b["items"]:
        if isinstance(s, tuple) and isinstance(s[0], tuple):
            t, d = s
            steps.append('<li class="step"><span class="step__num" aria-hidden="true"></span><div><h3>%s</h3><p>%s</p></div></li>'
                         % (e(L(lang, t)), e(L(lang, d))))
        else:
            steps.append('<li class="step step--bare"><span class="step__num" aria-hidden="true"></span><div><h3>%s</h3></div></li>'
                         % e(L(lang, s)))
    return '<section class="section%s"><div class="container">%s<ol class="steps">%s</ol></div></section>' % (
        " section--alt" if b.get("alt") else "", section_head(b, lang), "".join(steps))


def block_stats(b, lang, dark=False):
    cells = "".join('<div class="stat"><b>%s</b><span>%s</span></div>' % (e(L(lang, v)), e(L(lang, l))) for v, l in b["items"])
    return '<section class="section section--tight%s"><div class="container">%s<div class="stats">%s</div></div></section>' % (
        " section--dark" if dark else "", section_head(b, lang), cells)


def block_split(b, lang, section, dark=False):
    img_file = b.get("image") or C.SECTION_IMG.get(section, "assets/images/pharma-0799.jpg")
    paras = b.get("paras") or []
    body = "".join('<p>%s</p>' % e(L(lang, p)) for p in paras)
    if b.get("list"):
        body += '<ul class="checklist">%s</ul>' % "".join(
            '<li>%s<span>%s</span></li>' % (icon("check"), e(L(lang, p))) for p in b["list"])
    more = ('<p class="mt-3"><a class="link-arrow" href="%s">%s %s</a></p>'
            % (b["href"], e(L(lang, b.get("href_label", ("اقرأ المزيد", "Read more")))), icon("arrow"))) if b.get("href") else ""
    fig_cls = "figure figure--cover" + (" portrait-figure" if b.get("image_class") == "portrait" else "")
    return ('<section class="section%s"><div class="container"><div class="split">'
            '<div><span class="eyebrow">%s</span><h2>%s</h2>%s%s</div>'
            '<figure class="%s">%s%s</figure></div></div></section>'
            % (" section--dark" if dark else "",
               e(L(lang, b.get("eyebrow", ("", "")))), e(L(lang, b["title"])), body, more,
               fig_cls,
               img_block(img_file, "%s — %s" % (L(lang, b["title"]), L(lang, ALT_TOPIC[section])),
                         "(max-width:960px) 100vw, 44vw"),
               credit_for(img_file, lang)))


def block_dark(b, lang, section):
    out = []
    for child in b["children"]:
        child = dict(child)
        child.setdefault("compact", True)
        t = child["t"]
        if t == "cards":
            out.append(block_cards(child, lang, dark=True))
        elif t == "stats":
            out.append(block_stats(child, lang, dark=True))
        elif t == "steps":
            out.append(block_steps(child, lang, dark=True))
        elif t == "split":
            out.append(block_split(child, lang, section, dark=True))
    return "".join(out)


def block_quote(b, lang):
    return ('<section class="section section--tight"><div class="container container--narrow">'
            '<blockquote class="quote">%s<cite>%s</cite></blockquote></div></section>'
            % (e(L(lang, b["text"])), e(L(lang, b["cite"]))))


def block_note(b, lang):
    return ('<section class="section section--tight"><div class="container container--narrow">'
            '<div class="note">%s</div></div></section>' % e(L(lang, b["text"])))


def block_cta(b, lang):
    p, s = b["primary"], b["secondary"]
    return ('<section class="section"><div class="container"><div class="cta-band">'
            '<div><h2>%s</h2><p>%s</p></div>'
            '<div class="cta-band__actions"><a class="btn btn--light" href="%s">%s %s</a>'
            '<a class="btn btn--outline-light" href="%s">%s</a></div></div></div></section>'
            % (e(L(lang, b["title"])), e(L(lang, b["text"])), p[1], e(L(lang, p[0])), icon("arrow"),
               s[1], e(L(lang, s[0]))))


def block_faq(b, lang, items):
    acc = []
    for i, row in enumerate(items):
        q, a = (row[0], row[1]) if lang == "ar" else (row[2], row[3])
        acc.append('<details%s><summary>%s<span>%s</span></summary>'
                   '<div class="accordion__body"><p>%s</p></div></details>'
                   % (" open" if i == 0 else "", e(q), icon("plus"), e(a)))
    return '<section class="section"><div class="container container--narrow">%s<div class="accordion">%s</div></div></section>' % (
        section_head(b, lang), "".join(acc))


def block_glossary(lang):
    rows = []
    for ar, en, desc in C.GLOSSARY:
        term = ar if lang == "ar" else en
        other = en if lang == "ar" else ar
        rows.append('<tr><td><strong>%s</strong><br><span class="small-muted" dir="%s">%s</span></td><td>%s</td></tr>'
                    % (e(term), "ltr" if lang == "ar" else "rtl", e(other), e(desc)))
    return ('<section class="section"><div class="container">'
            '<div class="section__head"><span class="eyebrow">%s</span><h2>%s</h2><p>%s</p></div>'
            '<div class="table-wrap"><table><caption>%s</caption>'
            '<thead><tr><th scope="col">%s</th><th scope="col">%s</th></tr></thead><tbody>%s</tbody></table></div>'
            '</div></section>'
            % (e(L(lang, ("مسرد", "Glossary"))), e(L(lang, ("مصطلحات دوائية شائعة", "Common pharmaceutical terms"))),
               e(L(lang, ("تعريفات مختصرة بصياغة موحدة تفيد الفرق التجارية والعلمية.",
                          "Concise definitions in standardised wording useful to commercial and scientific teams."))),
               e(L(lang, ("المصطلح والتعريف", "Term and definition"))),
               e(L(lang, ("المصطلح", "Term"))), e(L(lang, ("التعريف", "Definition"))), "".join(rows)))


def block_directory(b, lang):
    head = section_head(b, lang)
    cat_opts = '<option value="">%s</option>' % e(L(lang, ("كل التصنيفات", "All categories")))
    filters = ('<div class="filters">'
               '<div class="field"><label for="dir-q">%s</label>'
               '<input id="dir-q" type="search" data-directory-q placeholder="%s" autocomplete="off"></div>'
               '<div class="field"><label for="dir-cat">%s</label>'
               '<select id="dir-cat" data-directory-cat>%s</select></div></div>'
               % (e(L(lang, ("بحث", "Search"))), e(L(lang, ("الاسم أو المادة الفعالة", "Name or active ingredient"))),
                  e(L(lang, ("التصنيف", "Category"))), cat_opts))
    return ('<section class="section"><div class="container" data-directory>%s%s'
            '<p class="result-count">%s <strong data-directory-count>0</strong></p>'
            '<div class="grid grid-3" data-directory-list aria-live="polite"></div></div></section>'
            % (head, filters, e(L(lang, ("عدد النتائج:", "Results:")))))


def block_news(b, lang):
    return ('<section class="section"><div class="container">%s'
            '<div class="grid grid-3" data-news-feed></div></div></section>' % section_head(b, lang))


def block_form(b, lang):
    ar = lang == "ar"
    lb = {
        "name": "الاسم الكامل" if ar else "Full name",
        "email": "البريد الإلكتروني" if ar else "Email address",
        "phone": "الهاتف / واتساب" if ar else "Phone / WhatsApp",
        "msg": "نص الرسالة" if ar else "Your message",
        "send": "إرسال الطلب" if ar else "Send request",
        "consent": ("أوافق على معالجة بياناتي للرد على هذا الطلب وفق سياسة الخصوصية." if ar
                    else "I agree to the processing of my data to answer this request, per the privacy policy."),
        "note": ("لن تُستخدم بياناتك لأي غرض غير الرد على طلبك." if ar
                 else "Your data is not used for any purpose other than answering your request."),
        "hint": ("كلما كانت الرسالة أوضح كان الرد أدق." if ar else "The clearer the message, the more precise the answer."),
        "direct": "قنوات مباشرة" if ar else "Direct channels",
        "office": "المقر" if ar else "Office",
        "addr": "بغداد، العراق" if ar else "Baghdad, Iraq",
        "wh": "ساعات العمل" if ar else "Working hours",
        "hours": "الأحد – الخميس · 9:00 – 17:00" if ar else "Sunday – Thursday · 9:00 – 17:00",
    }
    return ('<section class="section"><div class="container"><div class="split split--wide split--top">'
            '<div class="form-card"><span class="eyebrow">%s</span><h2>%s</h2><p class="lead">%s</p>'
            '<div data-form-alert hidden></div>'
            '<form class="form" method="post" action="/api/inquiry" data-ajax>'
            '<input type="hidden" name="form_type" value="%s">'
            '<input type="hidden" name="lang" value="%s">'
            '<div class="form__row">'
            '<div class="field"><label for="f-name">%s <span class="req" aria-hidden="true">*</span></label>'
            '<input id="f-name" name="name" required maxlength="80" autocomplete="name"><span class="field__error"></span></div>'
            '<div class="field"><label for="f-email">%s <span class="req" aria-hidden="true">*</span></label>'
            '<input id="f-email" name="email" type="email" required maxlength="120" autocomplete="email"><span class="field__error"></span></div>'
            '</div>'
            '<div class="field"><label for="f-phone">%s</label>'
            '<input id="f-phone" name="phone" maxlength="30" autocomplete="tel" dir="ltr"><span class="field__error"></span></div>'
            '<div class="field"><label for="f-msg">%s <span class="req" aria-hidden="true">*</span></label>'
            '<textarea id="f-msg" name="message" required maxlength="2000" rows="6"></textarea>'
            '<span class="field__hint">%s</span><span class="field__error"></span></div>'
            '<div class="check"><input id="f-consent" name="consent" type="checkbox" required>'
            '<label for="f-consent">%s</label></div>'
            '<input name="website" type="text" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">'
            '<div class="form__actions"><button class="btn btn--brand" type="submit">%s %s</button>'
            '<p class="form__note">%s</p></div></form></div>'
            '<aside class="form-aside"><h3>%s</h3><ul class="contact-list">'
            '<li>%s<div><b>%s</b><a href="tel:%s" dir="ltr">%s</a></div></li>'
            '<li>%s<div><b>%s</b><a href="mailto:%s">%s</a></div></li>'
            '<li>%s<div><b>%s</b><a href="%s" target="_blank" rel="noopener">%s</a></div></li>'
            '<li>%s<div><b>%s</b><span>%s</span></div></li>'
            '<li>%s<div><b>%s</b><span>%s</span></div></li>'
            '</ul></aside></div></div></section>'
            % (e(L(lang, b.get("eyebrow", ("", "")))), e(L(lang, b["title"])), e(L(lang, b["lead"])), e(b["form_type"]), e(lang),
               lb["name"], lb["email"], lb["phone"], lb["msg"], e(lb["hint"]), e(lb["consent"]),
               e(lb["send"]), icon("arrow"), e(lb["note"]), e(lb["direct"]),
               icon("phone"), e(lb["phone"]), C.COMPANY["phone"], C.COMPANY["phone_fmt"],
               icon("mail"), e(lb["email"]), C.COMPANY["email"], e(C.COMPANY["email"]),
               icon("whatsapp"), "WhatsApp", C.COMPANY["whatsapp"], e(C.COMPANY["phone_fmt"]),
               icon("pin"), e(lb["office"]), e(lb["addr"]),
               icon("clock"), e(lb["wh"]), e(lb["hours"])))


def block_strip(b, lang):
    cells = "".join('<div class="strip__cell">%s<div><b>%s</b><span>%s</span></div></div>'
                    % (icon(it["icon"]), e(L(lang, it["title"])), e(L(lang, it["text"]))) for it in b["items"])
    return '<section class="strip"><div class="container strip__in">%s</div></section>' % cells


def render_block(b, lang, section, dark=False):
    t = b["t"]
    if t == "cards":
        return block_cards(b, lang, dark)
    if t == "steps":
        return block_steps(b, lang, dark)
    if t == "stats":
        return block_stats(b, lang, dark)
    if t == "split":
        return block_split(b, lang, section, dark)
    if t == "dark":
        return block_dark(b, lang, section)
    if t == "quote":
        return block_quote(b, lang)
    if t == "note":
        return block_note(b, lang)
    if t == "cta":
        return block_cta(b, lang)
    if t == "directory":
        return block_directory(b, lang)
    if t == "news":
        return block_news(b, lang)
    if t == "form":
        return block_form(b, lang)
    if t == "strip":
        return block_strip(b, lang)
    if t == "glossary":
        return block_glossary(lang)
    return ""


# ---------------------------------------------------------------- heroes
def hero_home(lang, img, title, lead, points):
    pts = "".join('<li>%s%s</li>' % (icon("check"), e(L(lang, p))) for p in points)
    return ('<section class="hero hero--home"><div class="hero__in"><div class="hero__grid">'
            '<div><span class="hero__kicker">ALMAS PHARMA · SCIENTIFIC BUREAU · %s</span>'
            '<h1>%s</h1><p class="hero__lead">%s</p>'
            '<div class="hero__actions">'
            '<a class="btn btn--light" href="partnership-request.html">%s %s</a>'
            '<a class="btn btn--outline-light" href="representation.html">%s</a></div>'
            '<ul class="hero__points">%s</ul></div>'
            '<div class="hero__media">%s<div class="hero__card">%s<div><b>%s</b><span>%s</span></div></div></div>'
            '</div></div></section>'
            % (e(L(lang, ("بغداد، العراق", "Baghdad, Iraq"))), e(title), e(lead),
               e(L(lang, ("طلب شراكة", "Partnership request"))), icon("arrow"),
               e(L(lang, ("ما نقدمه", "What we do"))), pts,
               img_block(img, "%s — %s" % (title, L(lang, ALT_TOPIC["company"])), "(max-width:960px) 100vw, 44vw", eager=True),
               icon("shield"), e(L(lang, ("محتوى مُراجع", "Reviewed content"))),
               e(L(lang, ("قبل النشر", "before publication")))))


def hero_inner(lang, title, lead, points, img, section):
    chips = "".join('<span class="chip">%s%s</span>' % (icon("check"), e(L(lang, p))) for p in points)
    return ('<section class="page-hero"><div class="page-hero__in">'
            '<div><h1>%s</h1><p class="page-hero__lead">%s</p><div class="page-hero__meta">%s</div></div>'
            '<div class="page-hero__media">%s</div></div></section>'
            % (e(title), e(lead), chips,
               img_block(img, "%s — %s" % (title, L(lang, ALT_TOPIC[section])), "(max-width:960px) 100vw, 30vw", eager=True)))


def crumbs(lang, section, slug, title):
    hub = C.SECTION_TITLES[section]["hub"]
    hub_title = title_of_slug(hub, lang)
    hub_item = "" if slug == hub else '<li><a href="%s.html">%s</a></li>' % (hub, e(hub_title))
    return ('<nav class="crumbs" aria-label="%s"><div class="container"><ol>'
            '<li><a href="home.html">%s</a></li>%s'
            '<li><span aria-current="page">%s</span></li></ol></div></nav>'
            % (e(L(lang, ("مسار التنقل", "Breadcrumb"))), e(L(lang, ("الرئيسية", "Home"))), hub_item, e(title)))


# ---------------------------------------------------------------- head
def meta_description(lead, section, lang):
    d = lead.strip()
    if len(d) >= 120:
        if len(d) <= 158:
            return d
        cut = d[:158]
        cut = cut[:cut.rfind(" ")] if " " in cut else cut
        return cut.rstrip(",،;: ") + "…"
    d = d.rstrip(".،") + ". " + SECTION_TAIL[lang][section]
    if len(d) > 158:
        cut = d[:158]
        d = cut[:cut.rfind(" ")].rstrip(",،;: ") + "…"
    if len(d) < 120:
        d = d.rstrip(". ") + (" — مكتب علمي دوائي في بغداد." if lang == "ar"
                              else " — a pharmaceutical scientific bureau in Baghdad.")
    return d


def asset_ver(rel):
    p = os.path.join(SITE, rel)
    try:
        return str(int(os.path.getmtime(p)))
    except OSError:
        return "1"


CSS_V = None
JS_V = None


def head_block(lang, slug, section, title, lead, url, img, has_faq=False, faq_items=None):
    global CSS_V, JS_V
    if CSS_V is None:
        CSS_V = asset_ver("assets/style.css")
        JS_V = asset_ver("assets/app.js")
    desc = meta_description(lead, section, lang)
    tail = url.split("/", 1)[1]
    if slug == "home":
        seo_title = ("ALMAS PHARMA | تمثيل دوائي وتسجيل وتوزيع في العراق والأردن" if lang == "ar"
                     else "ALMAS PHARMA | Pharmaceutical Representation, Registration & Distribution in Iraq")
    else:
        seo_title = "%s | ALMAS PHARMA" % title
    info = META.get(os.path.basename(img))
    if info:
        og_img = "%s/assets/img/%s-%d.webp" % (BASE, info["base"], info["w"])
        og_w, og_h = info["w"], info["h"]
    else:
        og_img, og_w, og_h = "%s/assets/og-default.jpg" % BASE, 1200, 630
    font_preload = ('<link rel="preload" href="../assets/fonts/ibm-plex-sans-arabic-400-arabic.woff2" as="font" type="font/woff2" crossorigin>'
                    if lang == "ar" else
                    '<link rel="preload" href="../assets/fonts/var-inter-latin.woff2" as="font" type="font/woff2" crossorigin>')
    preload_img = ""
    if info:
        w, b, w480 = info["w"], info["base"], min(480, info["w"])
        preload_img = ('<link rel="preload" as="image" href="../assets/img/%s-%d.webp" imagesrcset="../assets/img/%s-%d.webp %dw, ../assets/img/%s-%d.webp %dw" imagesizes="%s" fetchpriority="high">'
                       % (b, w, b, w480, w480, b, w, w,
                          "(max-width:960px) 100vw, 44vw" if slug == "home" else "(max-width:960px) 100vw, 30vw"))
    org = {"@type": "Organization", "name": "ALMAS PHARMA Scientific Bureau", "url": BASE + "/",
           "logo": BASE + "/assets/almas-logo.svg", "email": C.COMPANY["email"], "telephone": C.COMPANY["phone"],
           "address": {"@type": "PostalAddress", "addressLocality": "Baghdad", "addressCountry": "IQ"}}
    webpage = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "description": desc,
               "inLanguage": lang, "url": BASE + "/" + url,
               "isPartOf": {"@type": "WebSite", "name": "ALMAS PHARMA", "url": BASE + "/"},
               "publisher": org}
    if has_faq and faq_items:
        webpage["@type"] = "FAQPage"
        webpage["mainEntity"] = [{"@type": "Question", "name": (x[0] if lang == "ar" else x[2]),
                                  "acceptedAnswer": {"@type": "Answer", "text": (x[1] if lang == "ar" else x[3])}}
                                 for x in faq_items]
    ld = [webpage]
    if slug != "home":
        hub = C.SECTION_TITLES[section]["hub"]
        hub_title = title_of_slug(hub, lang)
        items = [{"@type": "ListItem", "position": 1, "name": L(lang, ("الرئيسية", "Home")), "item": BASE + "/" + lang + "/home.html"}]
        if slug != hub:
            items.append({"@type": "ListItem", "position": 2, "name": hub_title, "item": BASE + "/" + lang + "/" + hub + ".html"})
        items.append({"@type": "ListItem", "position": len(items) + 1, "name": title, "item": BASE + "/" + url})
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    ld_html = "".join('<script type="application/ld+json">%s</script>'
                      % json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in ld)
    return ('<!DOCTYPE html>\n<html lang="%s" dir="%s" class="no-js" data-lang="%s">\n<head>\n'
            '<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n'
            '<link rel="canonical" href="%s/%s">\n'
            '<link rel="alternate" hreflang="ar" href="%s/ar/%s">\n'
            '<link rel="alternate" hreflang="en" href="%s/en/%s">\n'
            '<link rel="alternate" hreflang="x-default" href="%s/en/%s">\n'
            '<meta name="robots" content="index,follow,max-image-preview:large">\n'
            '<meta name="theme-color" content="#0A2239">\n'
            '<meta property="og:type" content="website">\n'
            '<meta property="og:site_name" content="ALMAS PHARMA">\n'
            '<meta property="og:locale" content="%s">\n'
            '<meta property="og:title" content="%s">\n'
            '<meta property="og:description" content="%s">\n'
            '<meta property="og:url" content="%s/%s">\n'
            '<meta property="og:image" content="%s">\n'
            '<meta property="og:image:width" content="%d">\n<meta property="og:image:height" content="%d">\n'
            '<meta name="twitter:card" content="summary_large_image">\n'
            '<meta name="twitter:title" content="%s">\n<meta name="twitter:description" content="%s">\n'
            '<meta name="twitter:image" content="%s">\n'
            '<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">\n'
            '<link rel="apple-touch-icon" href="../assets/favicon.svg">\n'
            '%s%s<link rel="stylesheet" href="../assets/style.css?v=%s">\n%s\n</head>\n'
            % (lang, "rtl" if lang == "ar" else "ltr", lang, e(seo_title), e(desc),
               BASE, url,
               BASE, tail, BASE, tail, BASE, tail,
               "ar_AR" if lang == "ar" else "en_US",
               e(seo_title), e(desc), BASE, url, e(og_img), og_w, og_h,
               e(seo_title), e(desc), e(og_img),
               font_preload, preload_img, CSS_V, ld_html))


CTA_VARIANTS = [
    (("هل تحتاج تفاصيل أكثر عن هذا الموضوع؟", "Need more detail on this topic?"),
     ("أرسل سؤالك وسيصلك رد من المسؤول المختص، أو اطلب شراكة مباشرة.",
      "Send your question and you will hear from the responsible person, or request a partnership directly.")),
    (("لنناقش ملفك القادم", "Let us discuss your next file"),
     ("أخبرنا عن المنتج والسوق المستهدف، وسنعود إليك بنطاق عمل أولي قبل أي التزام.",
      "Tell us about the product and target market, and we will come back with an initial scope before any commitment.")),
    (("هل هذا ما تبحث عنه؟", "Is this what you are looking for?"),
     ("استخدم القناة الرسمية للتواصل مع الفريق المختص، وسيُخصص مرجع واحد لطلبك.",
      "Use the official channel to reach the right team; one reference will be assigned to your request.")),
    (("الخطوة التالية واضحة", "The next step is clear"),
     ("أرسل سؤالك مكتوبًا أو اطلب مقابلة تعريفية قصيرة، دون الحاجة إلى وثائق في البداية.",
      "Send your question in writing or request a short introductory call — no documents needed at first.")),
]


def page(slug, lang):
    topic = next(t for t in TOPICS if t["slug"] == slug)
    section = topic["section"]
    other_file = file_of(topic, "en" if lang == "ar" else "ar")
    url = topic[lang]["url"]
    lead_ar, lead_en, points = C.LEADS[slug]
    lead = lead_ar if lang == "ar" else lead_en
    title = t_title(topic, lang)
    img = C.PAGE_IMG.get(slug) or C.SECTION_IMG.get(section) or "assets/images/pharma-0799.jpg"
    custom = P.CUSTOM.get(slug)

    faq_items = None
    if slug == "faq":
        faq_items = C.FAQ_PAGE
    elif slug == "partnership-faq":
        faq_items = C.FAQ_PARTNER

    parts = [head_block(lang, slug, section, title, lead, url, img,
                        has_faq=bool(faq_items), faq_items=faq_items)]
    topbar, header, drawer, search = build_header(lang, slug, section, other_file)
    parts.append('<body id="top">')
    parts.append('<a class="skip-link" href="#main">%s</a>' % e(UI[lang]["skip"]))
    parts.append(topbar)
    parts.append(header)
    if slug != "home":
        parts.append(crumbs(lang, section, slug, title))
    parts.append('<main id="main">')

    if slug == "home":
        h1 = ("نربط المنتج الدوائي الموثّق بالسوق الذي يحتاجه" if lang == "ar"
              else "Connecting documented pharmaceutical products with the markets that need them")
        parts.append(hero_home(lang, img, h1, lead, points))
        for b in P.HOME:
            parts.append(render_block(b, lang, section))
        parts.append(block_faq({"t": "faq", "eyebrow": ("أسئلة متكررة", "FAQ"),
                                "title": ("أسئلة تصلنا كثيرًا", "Questions we often receive"),
                                "lead": ("إجابات مباشرة، وبلا وعود لا يمكن قياسها.",
                                         "Direct answers, without unmeasurable promises.")}, lang, C.FAQ_HOME))
    else:
        parts.append(hero_inner(lang, title, lead, points, img, section))
        if custom:
            for b in custom:
                if b["t"] == "faq":
                    src = C.FAQ_PAGE if slug == "faq" else C.FAQ_PARTNER
                    parts.append(block_faq(b, lang, src))
                else:
                    parts.append(render_block(b, lang, section))
        else:
            sec = C.SECTIONS[section]
            parts.append(
                '<section class="section"><div class="container"><div class="split">'
                '<div><span class="eyebrow">%s</span><h2>%s</h2><p class="lead">%s</p>'
                '<ul class="checklist">%s</ul></div>'
                '<figure class="figure figure--cover">%s%s</figure></div></div></section>'
                % (e(L(lang, ("نظرة عملية", "In practice"))),
                   e(L(lang, IN_PRACTICE[section])),
                   e(L(lang, sec["intro"])),
                   "".join('<li>%s<span>%s</span></li>' % (icon("check"), e(L(lang, p))) for p in points),
                   img_block(img, "%s — %s" % (title, L(lang, ALT_TOPIC[section])), "(max-width:960px) 100vw, 44vw"),
                   credit_for(img, lang)))
            parts.append(
                '<section class="section section--alt"><div class="container">'
                '<div class="section__head"><span class="eyebrow">%s</span><h2>%s</h2>'
                '<p>%s</p></div><div class="outline-list">%s</div></div></section>'
                % (e(L(lang, ("المخرجات", "Outputs"))),
                   e(L(lang, OUTPUTS[section][0])),
                   e(L(lang, OUTPUTS[section][1])),
                   "".join('<div class="outline-item">%s<div><h3>%s</h3><p>%s</p></div></div>'
                           % (icon(c[0]), e(L(lang, c[1])), e(L(lang, c[2]))) for c in sec["cards"])))
            parts.append(
                '<section class="section"><div class="container">'
                '<div class="section__head"><span class="eyebrow">%s</span><h2>%s</h2><p>%s</p></div>'
                '<ol class="rail">%s</ol></div></section>'
                % (e(L(lang, ("مسار العمل", "Working path"))),
                   e(L(lang, STEPS_HEAD[section][0])),
                   e(L(lang, STEPS_HEAD[section][1])),
                   "".join('<li><span class="rail__num" aria-hidden="true">%02d</span><h3>%s</h3></li>'
                           % (i + 1, e(L(lang, s))) for i, s in enumerate(sec["process"]))))
            parts.append(related_block(slug, section, lang))
            cv = CTA_VARIANTS[topic["id"] % len(CTA_VARIANTS)]
            parts.append(block_cta({"title": cv[0], "text": cv[1],
                                    "primary": (("طلب شراكة", "Partnership request"), "partnership-request.html"),
                                    "secondary": (("تواصل معنا", "Contact us"), "contact.html")}, lang))
    parts.append('</main>')
    parts.append(build_footer(lang))
    parts.append('<div class="float"><a class="wa" href="%s" target="_blank" rel="noopener" aria-label="%s">%s</a>'
                 '<a class="to-top" href="#top" aria-label="%s">%s</a></div>'
                 % (C.COMPANY["whatsapp"], e(UI[lang]["wa"]), icon("whatsapp"), e(UI[lang]["top"]), icon("arrow-up")))
    parts.append(search)
    parts.append(drawer)
    parts.append('<script src="../assets/app.js?v=%s" defer></script>' % JS_V)
    parts.append('</body>\n</html>\n')
    return "".join(parts)


def related_block(slug, section, lang):
    pool = [t for t in SEC[section] if t["slug"] != slug][:4]
    if len(pool) < 4:
        extra = [t for t in TOPICS if t["slug"] != slug and t not in pool][:4 - len(pool)]
        pool += extra
    cards = []
    for t in pool:
        cards.append('<article class="card card--link"><a href="%s">'
                     '<span class="icon-tile icon-tile--gold">%s</span><h3>%s</h3><p>%s</p>'
                     '<span class="card__more link-arrow">%s %s</span></a></article>'
                     % (file_of(t, lang), icon("arrow"), e(t_title(t, lang)), e(t[lang]["description"]),
                        e(L(lang, ("اقرأ المزيد", "Read more"))), icon("arrow")))
    hub = C.SECTION_TITLES[section]["hub"]
    sec_label = L(lang, NAV_LABELS[section])
    return ('<section class="section section--alt"><div class="container">'
            '<div class="section__head"><span class="eyebrow">%s</span><h2>%s</h2>'
            '<p><a class="link-arrow" href="%s.html">%s %s</a></p></div>'
            '<div class="grid grid-4">%s</div></div></section>'
            % (e(L(lang, ("استكشف", "Explore"))),
               e(L(lang, ("المزيد في %s" % sec_label, "More in %s" % sec_label))),
               hub, e(L(lang, ("عرض القسم كاملًا", "View the whole section"))), icon("arrow"), "".join(cards)))


def build_404():
    body = """
<div class="notfound"><div class="container">
  <img src="/assets/almas-logo.svg" alt="ALMAS PHARMA" width="236" height="56" class="notfound__logo">
  <p class="notfound__code" dir="ltr">404</p>
  <h1>الصفحة غير موجودة</h1>
  <p class="lead">الرابط الذي فتحته لم يعد موجودًا أو تمت كتابته بشكل غير صحيح. يمكنك العودة إلى الصفحة الرئيسية أو البحث في الموقع.</p>
  <p class="lead mt-2" lang="en" dir="ltr">The page you requested does not exist.</p>
  <div class="notfound__actions">
    <a class="btn btn--primary" href="/ar/home.html">الصفحة الرئيسية</a>
    <a class="btn btn--ghost" href="/en/home.html" lang="en">English home</a>
    <a class="btn btn--ghost" href="/ar/contact.html">تواصل معنا</a>
  </div>
  <ul class="notfound__links">
    <li><a href="/ar/products-overview.html">دليل المنتجات</a></li>
    <li><a href="/ar/representation.html">الخدمات</a></li>
    <li><a href="/ar/faq.html">الأسئلة الشائعة</a></li>
    <li><a href="/ar/contact.html">التواصل</a></li>
  </ul>
</div></div>"""
    html_out = ('<!DOCTYPE html>\n<html lang="ar" dir="rtl" class="no-js" data-lang="ar">\n<head>\n'
                '<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
                '<title>الصفحة غير موجودة | ALMAS PHARMA</title>\n'
                '<meta name="robots" content="noindex,follow">\n'
                '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">\n'
                '<link rel="stylesheet" href="/assets/style.css">\n</head>\n<body id="top">%s\n'
                '<script src="/assets/app.js" defer></script></body>\n</html>\n' % body)
    open(os.path.join(SITE, "404.html"), "w", encoding="utf-8", newline="\n").write(html_out)


def build():
    written = 0
    entries = []
    for t in TOPICS:
        for lang in ("ar", "en"):
            path = os.path.join(SITE, t[lang]["url"].replace("/", os.sep))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, "w", encoding="utf-8", newline="\n").write(page(t["slug"], lang))
            written += 1
            la, le, _ = C.LEADS[t["slug"]]
            entries.append({"lang": lang, "url": t[lang]["url"], "title": t[lang]["title"],
                            "description": meta_description(la if lang == "ar" else le, t["section"], lang)})
    json.dump(entries, open(os.path.join(SITE, "search-index.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    urls = []
    for t in TOPICS:
        ar = BASE + "/" + t["ar"]["url"]
        en = BASE + "/" + t["en"]["url"]
        for loc in (ar, en):
            urls.append('  <url><loc>%s</loc><lastmod>%s</lastmod>'
                        '<xhtml:link rel="alternate" hreflang="ar" href="%s"/>'
                        '<xhtml:link rel="alternate" hreflang="en" href="%s"/>'
                        '<xhtml:link rel="alternate" hreflang="x-default" href="%s"/></url>'
                        % (loc, TODAY, ar, en, en))
    open(os.path.join(SITE, "sitemap.xml"), "w", encoding="utf-8", newline="\n").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls) + "\n</urlset>\n")
    open(os.path.join(SITE, "robots.txt"), "w", encoding="utf-8", newline="\n").write(
        "User-agent: *\nAllow: /\nDisallow: /admin\nDisallow: /api/\nSitemap: %s/sitemap.xml\n" % BASE)
    print("pages written:", written, "| sitemap urls:", len(urls))
    build_404()
    print("404 page written")


if __name__ == "__main__":
    build()
