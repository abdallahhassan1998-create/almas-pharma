# --- LEGACY GUARD (added 2026): these scripts were superseded by tools/build_v2.py
import sys as _sys
if __name__ == '__main__' and '--force-legacy' not in _sys.argv:
    raise SystemExit('LEGACY generator: use "python tools/build_v2.py". '
                     'Re-run with --force-legacy only if you intend to overwrite site/.')
# --- end guard
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FORMS = {
    "contact": {
        "ar": ("نموذج التواصل", "أرسل رسالتك وسنرد عليك في أقرب وقت."),
        "en": ("Contact Form", "Send us a message and we will reply shortly."),
    },
    "partnership-request": {
        "ar": ("طلب شراكة", "قدّم طلب شراكة أو وكالة دوائية."),
        "en": ("Partnership Request", "Submit a partnership or pharmaceutical agency request."),
    },
    "product-information-request": {
        "ar": ("طلب معلومات عن منتج", "اطلب معلومات علمية إضافية."),
        "en": ("Product Information Request", "Request additional scientific information."),
    },
}

TMPL_AR = """
<section class="card reveal"><h2>{title}</h2><p>{desc}</p>
<form method="post" action="/api/inquiry" style="display:grid;gap:10px">
<input name="form_type" type="hidden" value="{slug}">
<input name="name" required maxlength="80" placeholder="الاسم الكامل">
<input name="email" type="email" required maxlength="120" placeholder="البريد الإلكتروني">
<input name="phone" maxlength="30" placeholder="الهاتف / واتساب">
<textarea name="message" required maxlength="2000" rows="5" placeholder="رسالتك"></textarea>
<input name="website" type="text" autocomplete="off" style="display:none">
<button type="submit" style="background:#0F2147;color:#fff;border:0;padding:12px;border-radius:8px;cursor:pointer">إرسال الطلب</button>
</form></section>
"""
TMPL_EN = """
<section class="card reveal"><h2>{title}</h2><p>{desc}</p>
<form method="post" action="/api/inquiry" style="display:grid;gap:10px">
<input name="form_type" type="hidden" value="{slug}">
<input name="name" required maxlength="80" placeholder="Full name">
<input name="email" type="email" required maxlength="120" placeholder="Email">
<input name="phone" maxlength="30" placeholder="Phone / WhatsApp">
<textarea name="message" required maxlength="2000" rows="5" placeholder="Your message"></textarea>
<input name="website" type="text" autocomplete="off" style="display:none">
<button type="submit" style="background:#0F2147;color:#fff;border:0;padding:12px;border-radius:8px;cursor:pointer">Send request</button>
</form></section>
"""

for slug, langs in FORMS.items():
    for lang in ("ar", "en"):
        path = ROOT / "site" / lang / (slug + ".html")
        if not path.exists():
            print("MISSING", path)
            continue
        html = path.read_text(encoding="utf-8")
        if 'action="/api/inquiry"' in html:
            continue
        title, desc = langs[lang]
        tmpl = TMPL_AR if lang == "ar" else TMPL_EN
        block = tmpl.format(title=title, desc=desc, slug=slug)
        html = html.replace('<div class="cta">', block + '\n<div class="cta">', 1)
        path.write_text(html, encoding="utf-8")
        print("form added:", path.name, lang)
