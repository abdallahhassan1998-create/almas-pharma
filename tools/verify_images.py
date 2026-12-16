import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
errors, usage = [], Counter()
files = sorted((SITE / "ar").glob("*.html")) + sorted((SITE / "en").glob("*.html"))
total_imgs = 0
for f in files:
    t = f.read_text(encoding="utf-8")
    refs = re.findall(r'(?:src|href)="((?:\.\./)?assets/images/[^"]+)"', t) + re.findall(r"url\('?((?:\.\./)?assets/images/[^')]+)'?\)", t)
    total_imgs += len(refs)
    if not refs:
        errors.append("no image on " + f.name)
    for r in refs:
        usage[r] += 1
        normalized = r.replace("../", "", 1)
        if not (SITE / normalized).resolve().exists():
            errors.append("missing image %s in %s" % (r, f.name))
    if 'Wikimedia Commons' not in t:
        errors.append("missing image credit on " + f.name)

library = sorted((SITE / "assets" / "images").glob("*"))
print("pages:", len(files), "| image refs:", total_imgs, "| library files:", len(library))
print("distinct images used:", len(usage), "| max reuse of one image:", (usage.most_common(1)[0][1] if usage else 0))
print("errors:", len(errors))
for e in errors[:25]:
    print(" -", e)
