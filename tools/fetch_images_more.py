import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "site" / "assets" / "images"
OUT.mkdir(parents=True, exist_ok=True)
MANIFEST = ROOT / "data" / "images.json"
UA = {"User-Agent": "AlmasPharmaSiteBuilder/1.0 (educational project; contact: info@almaspharma.com)"}

QUERIES = [
    "pharmaceutical research laboratory", "biotechnology laboratory", "scientific microscope",
    "DNA sequencing", "cell culture laboratory", "clinical trial research", "medicine manufacturing",
    "pharmaceutical packaging", "cold chain logistics", "medical supply chain", "doctor patient consultation",
    "hospital ward", "pharmacist dispensary", "drug discovery", "chemical compound laboratory",
    "laboratory technician", "vaccine production", "laboratory equipment", "medical research",
    "healthcare partnership meeting", "pharmaceutical distribution", "warehouse logistics",
    "refrigerated truck", "medical conference", "pharmaceutical tablets", "medicine capsules",
    "syringe injection", "laboratory blood test", "microbiology laboratory", "sterile cleanroom",
    "pharmaceutical quality control", "research scientist", "bioreactor laboratory", "molecular biology",
    "protein structure", "hospital pharmacy", "medicine storage", "vial filling line", "scientific poster",
    "medical device factory", "laboratory pipette", "pharmaceutical chemist",
]

manifest = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else []
existing = {x["title"] for x in manifest}
existing_files = {x["file"] for x in manifest}
start = len(manifest) + 1
records = {}
for q in QUERIES:
    params = {"action": "query", "generator": "search", "gsrsearch": "filetype:bitmap " + q,
              "gsrnamespace": "6", "gsrlimit": "30", "prop": "imageinfo",
              "iiprop": "url|extmetadata", "iiurlwidth": "960", "format": "json"}
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    try:
        req = urllib.request.Request(url, headers=UA)
        data = json.loads(urllib.request.urlopen(req, timeout=40).read().decode("utf-8"))
    except Exception as e:
        print("search failed", q, str(e)[:60])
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
    if len(records) > 500:
        break

print("new candidates:", len(records))
added = 0
for rec in records.values():
    n = start + added
    ext = Path(urllib.parse.urlparse(rec["thumb"]).path).suffix.lower()
    if ext not in (".jpg", ".jpeg", ".png", ".webp"):
        ext = ".jpg"
    name = "pharma-%03d%s" % (n, ext)
    rel = "assets/images/" + name
    if rel in existing_files:
        continue
    path = OUT / name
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
    if added % 40 == 0:
        print("added", added)

MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print("total manifest:", len(manifest), "| added:", added, "| MB:", round(sum(x["bytes"] for x in manifest)/1e6, 1))
