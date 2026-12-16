import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "site" / "assets" / "images"
MANIFEST = ROOT / "data" / "images.json"
UA = {"User-Agent": "AlmasPharmaSiteBuilder/1.0 (educational project; contact: info@almaspharma.com)"}

QUERIES = [
    "science laboratory", "medical research", "biology", "chemistry", "pharmacy",
    "hospital", "doctor", "medicine", "laboratory equipment", "scientific experiment",
    "microscope", "cell biology", "DNA", "protein", "drug", "clinical",
    "healthcare", "researcher", "biotechnology", "medical", "pills", "vaccine",
    "syringe", "warehouse", "logistics", "factory", "cleanroom", "quality control",
    "conference", "pharmaceutical industry", "chemical", "biology laboratory",
]

manifest = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else []
existing = {x["title"] for x in manifest}
existing_files = {x["file"] for x in manifest}
start = len(manifest) + 1
records = {}
for q in QUERIES:
    params = {"action": "query", "generator": "search", "gsrsearch": "filetype:bitmap " + q,
              "gsrnamespace": "6", "gsrlimit": "50", "prop": "imageinfo",
              "iiprop": "url|extmetadata", "iiurlwidth": "960", "format": "json"}
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    try:
        req = urllib.request.Request(url, headers=UA)
        data = json.loads(urllib.request.urlopen(req, timeout=40).read().decode("utf-8"))
    except Exception:
        continue
    for page in data.get("query", {}).get("pages", {}).values():
        title = page["title"].replace("File:", "")
        if title in existing or page["title"] in records:
            continue
        ii = (page.get("imageinfo") or [{}])[0]
        thumb = ii.get("thumburl")
        if not thumb:
            continue
        md = ii.get("extmetadata", {})
        def g(k):
            return re.sub(r"<[^>]+>", "", md.get(k, {}).get("value", "")).strip()[:120]
        records[page["title"]] = {"title": title, "thumb": thumb,
            "artist": g("Artist") or "Wikimedia Commons contributor",
            "license": g("LicenseShortName") or "See source",
            "source": ii.get("descriptionurl", ""), "topic": q}
    if len(records) > 700:
        break

print("candidates:", len(records))
added = 0
for rec in records.values():
    n = start + added
    ext = Path(urllib.parse.urlparse(rec["thumb"]).path).suffix.lower()
    if ext not in (".jpg", ".jpeg", ".png", ".webp"):
        ext = ".jpg"
    rel = "assets/images/pharma-%04d%s" % (n, ext)
    if rel in existing_files:
        continue
    path = OUT / Path(rel).name
    if not path.exists():
        try:
            req = urllib.request.Request(rec["thumb"], headers=UA)
            raw = urllib.request.urlopen(req, timeout=45).read()
            if len(raw) < 3000:
                continue
            path.write_bytes(raw)
        except Exception:
            continue
    manifest.append({"file": rel, "bytes": path.stat().st_size, "title": rec["title"],
                     "artist": rec["artist"], "license": rec["license"],
                     "source": rec["source"], "topic": rec["topic"]})
    existing_files.add(rel)
    added += 1
    if added % 50 == 0:
        print("added", added)
MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print("total:", len(manifest), "| added:", added)
