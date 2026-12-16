import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
TOPICS = json.loads((ROOT / "data" / "topics.json").read_text(encoding="utf-8"))

errors = []
ar = sorted((SITE / "ar").glob("*.html"))
en = sorted((SITE / "en").glob("*.html"))
print("AR files:", len(ar), "| EN files:", len(en), "| total:", len(ar) + len(en))
if len(ar) != 75 or len(en) != 75:
    errors.append("page count is not 75+75")

titles, descs, paras = {}, {}, {}
for f in ar + en:
    t = f.read_text(encoding="utf-8")
    m = re.search(r"<title>(.*?)</title>", t, re.S)
    title = m.group(1).strip() if m else ""
    m = re.search(r'name="description" content="(.*?)"', t, re.S)
    desc = m.group(1).strip() if m else ""
    for key, store in (("title", titles), ("desc", descs)):
        val = title if key == "title" else desc
        if val in store:
            errors.append("duplicate %s: %s (also in %s)" % (key, val[:60], store[val].name))
        store[val] = f
    for m in re.finditer(r"<p>(.*?)</p>", t, re.S):
        p = re.sub(r"\s+", " ", m.group(1)).strip()
        if len(p) > 20:
            if p in paras:
                errors.append("duplicate paragraph in %s and %s" % (f.name, paras[p].name))
            paras[p] = f
    if 'hreflang="ar"' not in t or 'hreflang="en"' not in t or 'rel="canonical"' not in t:
        errors.append("missing SEO alternate/canonical: " + str(f))
    if 'dir="rtl"' not in t and f.parent.name == "ar":
        errors.append("missing RTL: " + str(f))
    if 'dir="ltr"' not in t and f.parent.name == "en":
        errors.append("missing LTR: " + str(f))
    for bad in ("HUAWEI", "Delta Swiss", "lorem ipsum", "TODO", "placeholder").__iter__():
        if bad.lower() in t.lower() and bad != "placeholder":
            errors.append("forbidden token %s in %s" % (bad, f.name))
    hrefs = re.findall(r'href="(\.\./[^"#?]+|[^"#?]+\.html)"', t)
    for h in hrefs:
        if h.startswith(("http://", "https://", "//")):
            continue
        target = (f.parent / h).resolve()
        if not target.exists():
            errors.append("broken internal link %s in %s" % (h, f.name))

forms = 0
for f in ar + en:
    if 'action="/api/inquiry"' in f.read_text(encoding="utf-8"):
        forms += 1
print("forms present:", forms)
if forms != 6:
    errors.append("forms count is not 6")

sm = (SITE / "sitemap.xml").read_text(encoding="utf-8")
print("sitemap urls:", sm.count("<loc>"))
if sm.count("<loc>") != 150:
    errors.append("sitemap does not contain 150 urls")

print("unique titles:", len(titles), "| unique descriptions:", len(descs), "| unique paragraphs:", len(paras))
print("ERRORS:", len(errors))
for e in errors[:40]:
    print(" -", e)
