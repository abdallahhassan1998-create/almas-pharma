import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "site" / "assets" / "images"
OUT.mkdir(parents=True, exist_ok=True)
MANIFEST = ROOT / "data" / "images.json"
UA = {"User-Agent": "AlmasPharmaSiteBuilder/1.0 (educational project; contact: info@almaspharma.com)"}

QUERIES = [
    "pharmaceutical laboratory", "pharmacy research microscope", "DNA helix laboratory",
    "molecular model science", "pharmaceutical manufacturing", "medicine production line",
    "pharmaceutical warehouse", "cold chain logistics pharmacy", "doctor hospital",
    "pharmacist dispensing", "vaccine vials", "laboratory scientist", "biotechnology lab",
    "medical partnership meeting", "pharmaceutical tablets", "clinical research",
    "sterile manufacturing", "supply chain logistics", "hospital pharmacy", "scientific research",
    "pill capsules", "chemical laboratory glassware", "medical gloves", "pharmaceutical packaging",
]

records = {}
for q in QUERIES:
    params = {
        "action": "query", "generator": "search", "gsrsearch": "filetype:bitmap " + q,
        "gsrnamespace": "6", "gsrlimit": "24", "prop": "imageinfo",
        "iiprop": "url|extmetadata", "iiurlwidth": "960", "format": "json",
    }
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    try:
        req = urllib.request.Request(url, headers=UA)
        data = json.loads(urllib.request.urlopen(req, timeout=40).read().decode("utf-8"))
    except Exception as e:
        print("search failed", q, e)
        continue
    for page in data.get("query", {}).get("pages", {}).values():
        ii = (page.get("imageinfo") or [{}])[0]
        thumb = ii.get("thumburl")
        if not thumb or page["title"] in records:
            continue
        md = ii.get("extmetadata", {})
        def g(k):
            return re.sub(r"<[^>]+>", "", md.get(k, {}).get("value", "")).strip()[:120]
        records[page["title"]] = {
            "source_title": page["title"],
            "thumb": thumb,
            "artist": g("Artist") or "Wikimedia Commons contributor",
            "license": g("LicenseShortName") or "See source",
            "description_url": ii.get("descriptionurl", ""),
            "query": q,
        }
    time.sleep(0.2)

print("unique candidates:", len(records))
items = list(records.values())[:210]
manifest = []
for i, rec in enumerate(items, 1):
    ext = Path(urllib.parse.urlparse(rec["thumb"]).path).suffix.lower()
    if ext not in (".jpg", ".jpeg", ".png", ".webp"):
        ext = ".jpg"
    name = "pharma-%03d%s" % (i, ext)
    path = OUT / name
    if not path.exists():
        try:
            req = urllib.request.Request(rec["thumb"], headers=UA)
            raw = urllib.request.urlopen(req, timeout=45).read()
            if len(raw) < 3000:
                continue
            path.write_bytes(raw)
        except Exception as e:
            print("download failed", name, str(e)[:80])
            continue
    manifest.append({
        "file": "assets/images/" + name,
        "bytes": path.stat().st_size,
        "title": rec["source_title"].replace("File:", "")[:100],
        "artist": rec["artist"],
        "license": rec["license"],
        "source": rec["description_url"],
        "topic": rec["query"],
    })
    if i % 25 == 0:
        print("downloaded", i)

MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print("manifest entries:", len(manifest), "| total MB:", round(sum(x["bytes"] for x in manifest) / 1e6, 1))
