import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"

BAD = [
    "شو", "إيش", "ايش", "بدي", "بدك", "بديش", "هلا", "عشان", "هاي", "الي", "بدك", "بتحكي",
    "خليني", "شوف", "قولي", "يلا", "أيوه", "قرف", "بخزي", "عامله", "مالك", "فلتر", "بعدين",
    "خلاص", "كثيرر", "أنا", "انت", "عندك", "مين", "وين", "ليش", "ممكن", "بس ", " يعني ",
    "và", "topic", "builders", "process_", "HUAWEI", "Delta Swiss", "lorem ipsum", "TODO",
    "@@", "%s",
]
TERMS_OK = ["اليقظة الدوائية", "المادة الفعالة", "الشكل الصيدلاني", "النشرة الدوائية", "الامتثال التنظيمي", "الجهات المختصة"]

issues = []
files = sorted((SITE / "ar").glob("*.html")) + sorted((SITE / "en").glob("*.html"))
for f in files:
    t = f.read_text(encoding="utf-8")
    for bad in BAD:
        if re.search(r"\b" + re.escape(bad) + r"\b", t, re.IGNORECASE):
            issues.append((f.name, "forbidden token", bad.strip()))
    if f.parent.name == "ar":
        for m in re.finditer(r"<p>(.*?)</p>", t, re.S):
            p = re.sub(r"\s+", " ", m.group(1)).strip()
            if p and not re.search(r"[\u0600-\u06FF]", p) and len(p) > 30:
                issues.append((f.name, "paragraph without Arabic", p[:50]))

print("files checked:", len(files))
print("forbidden-token issues:", len(issues))
for x in issues[:30]:
    print(" -", x)
print("WHO-aligned term coverage:")
for term in TERMS_OK:
    n = sum(1 for f in files if term in f.read_text(encoding="utf-8"))
    print("  ", term, "->", n, "pages")
