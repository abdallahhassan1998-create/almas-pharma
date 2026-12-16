# أدوات الموقع — دليل مختصر

## المولّد الوحيد
```
python tools/build_v2.py
```
- يقرأ: `data/topics.json` (75 موضوعًا)، `reference.json`، `data/image_meta.json`، `tools/content_data.py`، `tools/content_pages.py`.
- يكتب: `site/ar/*.html` و`site/en/*.html` (150 صفحة بأسماء ثابتة)، `site/sitemap.xml`، `site/robots.txt`، `site/search-index.json`، `site/404.html`.
- **لا تعدّل HTML يدويًا**: أي تعديل سيُفقد عند التوليد التالي. عدّل `content_data.py` / `content_pages.py` ثم أعد التوليد.

## الصور
```
python tools/optimize_images.py
```
- ينتج `site/assets/img/<name>-480.webp` و`-960.webp` من `site/assets/images/` (لا يمسّ الأصل)، ويكتب `data/image_meta.json` (الأبعاد) و`site/assets/og-default.jpg`.

## الخطوط
```
python tools/fetch_fonts.py          # النسخ الثابتة (المستخدمة)
python tools/fetch_fonts_var.py      # Inter متغيّر
```
الملفات الناتجة في `site/assets/fonts/`. المطلوب فعليًا: `ibm-plex-sans-arabic-{400,600}-{arabic,latin}.woff2` + `var-inter-latin.woff2`.

## القياس والفحص
```
python tools/audit_v2.py                        # درجة 0–100 + مؤشرات (يكتب data/audit_current.json)
python tools/audit_v2.py --site <path>/site     # قياس نسخة أخرى (خط الأساس)
python tools/crawl.py                           # 150 صفحة + روابط + لوحة + API (يتطلب تشغيل server.py)
```

## المولّدات القديمة
`build_site.py`, `redesign_2026.py`, `flightpath_style.py`, `premium.py`, `final_branding.py`, `add_forms.py`, `enrich_content.py`
كلها محميّة: ترفض العمل إلا بـ `--force-legacy`، لأنها تكتب فوق الموقع الحالي.

## هيكل الملفات المهم
```
site/assets/style.css      نظام التصميم (كل الأنماط)
site/assets/admin.css      لوحة الإدارة فقط
site/assets/app.js         السلوك (بلا مكتبات): قائمة، بحث، نماذج، دليل منتجات
site/assets/img/           الصور المحسّنة
site/assets/fonts/         الخطوط
site/assets/vendor/        مكتبات قديمة غير محمّلة (يمكن حذفها بأمر المالك)
```
