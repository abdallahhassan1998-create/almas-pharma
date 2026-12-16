# -*- coding: utf-8 -*-
"""End-to-end check: crawl every page, validate links/SEO, exercise admin + API.
Usage: python tools/crawl.py
"""
import http.cookiejar
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "http://127.0.0.1:8080"
FAIL = []


def client():
    cj = http.cookiejar.CookieJar()
    return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))


def req(opener, path, data=None, headers=None, method=None):
    url = BASE + path
    body = urllib.parse.urlencode(data).encode() if data else None
    r = urllib.request.Request(url, data=body, headers=headers or {}, method=method)
    try:
        with opener.open(r, timeout=20) as resp:
            return resp.status, resp.read(), resp.headers
    except urllib.error.HTTPError as e:
        return e.code, e.read(), e.headers


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
    return cond


def main():
    op = client()
    # 1. crawl all 300 language URLs + assets
    pages = 0
    for lang in ("ar", "en"):
        for name in sorted(__import__("os").listdir("site/" + lang)):
            if not name.endswith(".html"):
                continue
            code, body, _ = req(op, "/%s/%s" % (lang, name))
            pages += 1
            check(code == 200, "%s/%s -> %s" % (lang, name, code))
            text = body.decode("utf-8", "replace")
            check(text.count("<h1") == 1, "%s/%s h1 count" % (lang, name))
            check('name="description"' in text, "%s/%s no description" % (lang, name))
            check("skip-link" in text, "%s/%s no skip link" % (lang, name))
            for href in re.findall(r'href="([^"#:]+\.html)"', text):
                h = href.split("?")[0]
                if h.startswith("../"):
                    target = "/" + h.replace("../", "")
                else:
                    target = "/%s/%s" % (lang, h)
                c2, _, _ = req(op, target)
                check(c2 == 200, "%s/%s broken link %s (%s)" % (lang, name, href, c2))
    print("crawled pages:", pages)

    # 2. core endpoints
    for path, want in (("/", 200), ("/ar/", 200), ("/en/", 200), ("/sitemap.xml", 200),
                       ("/robots.txt", 200), ("/favicon.ico", 200), ("/api/catalog", 200),
                       ("/assets/style.css", 200), ("/assets/app.js", 200),
                       ("/assets/img/pharma-181-480.webp", 200),
                       ("/assets/fonts/ibm-plex-sans-arabic-400-arabic.woff2", 200),
                       ("/ar/does-not-exist.html", 404)):
        code, _, _ = req(op, path)
        check(code == want, "%s -> %s (want %s)" % (path, code, want))
    code, body, _ = req(op, "/robots.txt")
    check(b"Disallow: /admin" in body, "robots missing admin disallow")
    code, body, _ = req(op, "/api/catalog")
    cat = json.loads(body)
    check(set(cat) == {"products", "partners", "news"}, "catalog shape")
    check("inquiries" not in cat, "catalog leaks inquiries")

    # 3. headers
    code, _, hdrs = req(op, "/ar/home.html")
    for h in ("Content-Security-Policy", "X-Frame-Options", "Referrer-Policy", "X-Content-Type-Options"):
        check(bool(hdrs.get(h)), "missing header " + h)
    code, _, hdrs = req(op, "/ar/home.html", headers={"Accept-Encoding": "gzip"})
    check(hdrs.get("Content-Encoding") == "gzip", "html not gzipped")

    # 4. admin flow
    code, body, _ = req(op, "/admin")
    check(code == 200 and "لوحة إدارة" in body.decode("utf-8"), "admin login page")
    code, body, hdrs = req(op, "/admin/login", {"username": "admin", "password": "Almas@2026"})
    check(code in (200, 303), "login failed: %s" % code)
    code, body, _ = req(op, "/admin/dashboard")
    html = body.decode("utf-8")
    check(code == 200 and "إضافة منتج" in html, "dashboard not reachable")
    m = re.search(r'name="_csrf" value="([^"]+)"', html)
    check(bool(m), "csrf token missing")
    csrf = m.group(1) if m else ""
    code, _, _ = req(op, "/admin/save", {"_csrf": csrf, "entity": "products",
                                         "name": "TEST-PRODUCT", "category": "TEST",
                                         "ingredient": "TEST", "form": "tablet", "notes": "e2e"})
    check(code in (200, 303), "save product failed")
    code, body, _ = req(op, "/api/catalog")
    items = json.loads(body)["products"]
    found = [x for x in items if x.get("name") == "TEST-PRODUCT"]
    check(bool(found), "product not exposed through /api/catalog")
    if found:
        code, _, _ = req(op, "/admin/delete", {"_csrf": csrf, "entity": "products", "id": found[0]["id"]})
        check(code in (200, 303), "delete product failed")
    code, body, _ = req(op, "/api/catalog")
    items = json.loads(body)["products"]
    check(not [x for x in items if x.get("name") == "TEST-PRODUCT"], "product not deleted")
    # csrf must be enforced
    code, _, _ = req(op, "/admin/save", {"_csrf": "wrong", "entity": "products", "name": "X"})
    check(code == 403, "csrf not enforced (%s)" % code)
    # traversal on download
    code, _, _ = req(op, "/admin/download/..%2f..%2fserver.py")
    check(code in (400, 404), "download traversal not blocked (%s)" % code)

    # 5. inquiry endpoint
    code, body, _ = req(op, "/api/inquiry", {"form_type": "contact", "name": "E2E",
                                             "email": "e2e@example.com", "message": "test message for e2e"},
                        headers={"X-Requested-With": "fetch", "Accept": "application/json"})
    check(code == 200 and json.loads(body).get("ok") is True, "inquiry json failed")
    code, _, _ = req(op, "/api/inquiry", {"name": "x", "email": "bad", "message": "y"},
                     headers={"X-Requested-With": "fetch"})
    check(code == 400, "inquiry invalid not rejected")
    # cleanup test inquiry
    cat_path = "data/catalog.json"
    data = json.load(open(cat_path, encoding="utf-8"))
    data["inquiries"] = [i for i in data.get("inquiries", []) if i.get("email") != "e2e@example.com"]
    json.dump(data, open(cat_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    print("checks failed:", len(FAIL))
    for f in FAIL[:40]:
        print("  -", f)
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
