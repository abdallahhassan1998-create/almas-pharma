# -*- coding: utf-8 -*-
"""Automated audit for the ALMAS PHARMA site (read-only).
Usage:
  python tools/audit_v2.py               # current site
  python tools/audit_v2.py --site PATH   # any site folder (e.g. an extracted backup)
"""
import collections
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
if '--site' in sys.argv:
    SITE = os.path.abspath(sys.argv[sys.argv.index('--site') + 1])
LANGS = ('ar', 'en')


def files(lang):
    d = os.path.join(SITE, lang)
    return sorted(f for f in os.listdir(d) if f.endswith('.html')) if os.path.isdir(d) else []


def read(p):
    return open(p, encoding='utf-8').read()


def size(p):
    return os.path.getsize(p) if os.path.exists(p) else 0


def main():
    out = {}
    all_files = [(l, f) for l in LANGS for f in files(l)]
    out['pages'] = len(all_files)

    titles, descs, h1s = [], [], []
    empty_alt = total_img = labels = inputs = 0
    hreflang_bad = 0
    placeholders = 0
    jsonld_bad = 0
    no_skip = 0
    h1_multi = 0
    h2_counter = collections.Counter()
    broken = []
    canonical_missing = 0
    og_missing = 0
    favicon_missing = 0
    for lang, f in all_files:
        p = os.path.join(SITE, lang, f)
        s = read(p)
        t = re.search(r'<title>(.*?)</title>', s)
        d = re.search(r'name="description" content="(.*?)"', s)
        titles.append(t.group(1) if t else '')
        descs.append(d.group(1) if d else '')
        h1 = re.findall(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        if len(h1) != 1:
            h1_multi += 1
        h1s.append(re.sub('<[^>]+>', '', h1[0]).strip() if h1 else '')
        empty_alt += len(re.findall(r'alt=""', s))
        total_img += len(re.findall(r'<img', s))
        labels += len(re.findall(r'<label', s))
        inputs += len(re.findall(r'<input(?![^>]*type="hidden")', s))
        for tag in ('ar', 'en'):
            m = re.search(r'hreflang="%s" href="([^"]+)"' % tag, s)
            want = 'https://almaspharma.com/%s/%s' % (tag, f)
            if not m or m.group(1) != want:
                hreflang_bad += 1
                break
        if '%s' in s or '@@' in s:
            placeholders += 1
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            try:
                json.loads(block)
            except Exception:
                jsonld_bad += 1
        if 'skip-link' not in s:
            no_skip += 1
        if '<link rel="canonical"' not in s:
            canonical_missing += 1
        if 'og:title' not in s:
            og_missing += 1
        if 'rel="icon"' not in s:
            favicon_missing += 1
        for h in re.findall(r'<h2[^>]*>(.*?)</h2>', s, re.S):
            h2_counter[re.sub('<[^>]+>', '', h).strip()] += 1
        for href in re.findall(r'href="([^"#]+)"', s):
            href = href.split('?')[0]
            if href.startswith(('http', 'mailto:', 'tel:', '../')):
                if href.startswith('../'):
                    target = os.path.normpath(os.path.join(SITE, lang, href))
                    if not os.path.exists(target) and not href.startswith('../sitemap'):
                        broken.append((lang, f, href))
                continue
            target = os.path.join(SITE, lang, href.split('?')[0])
            if not os.path.exists(target):
                broken.append((lang, f, href))

    n = max(1, len(all_files))
    out['unique_titles'] = len(set(titles))
    out['unique_descriptions'] = len(set(descs))
    out['unique_h1'] = len(set(h1s))
    out['desc_min'] = min(len(x) for x in descs) if descs else 0
    out['desc_max'] = max(len(x) for x in descs) if descs else 0
    out['desc_avg'] = round(sum(len(x) for x in descs) / n, 1)
    out['desc_in_range'] = sum(1 for x in descs if 120 <= len(x) <= 158)
    out['h1_not_single'] = h1_multi
    out['images'] = total_img
    out['empty_alt'] = empty_alt
    out['labels'] = labels
    out['inputs'] = inputs
    out['hreflang_bad'] = hreflang_bad
    out['unresolved_placeholders'] = placeholders
    out['jsonld_invalid'] = jsonld_bad
    out['missing_skip_link'] = no_skip
    out['missing_canonical'] = canonical_missing
    out['missing_og'] = og_missing
    out['missing_favicon'] = favicon_missing
    out['broken_links'] = len(broken)
    out['broken_sample'] = broken[:8]

    deg = {}
    for lang in LANGS:
        deg[lang] = collections.Counter()
        for f in files(lang):
            s = read(os.path.join(SITE, lang, f))
            targets = set(h.split('/')[-1] for h in re.findall(r'href="([^"#:]+\.html)"', s))
            for t in targets:
                if os.path.exists(os.path.join(SITE, lang, t)):
                    deg[lang][t] += 1
    orphans = sum(1 for lang in LANGS for f in files(lang) if deg[lang][f] <= 1)
    out['orphan_pages'] = orphans
    out['min_indegree'] = min((deg['ar'][f] for f in files('ar')), default=0)

    out['h2_unique'] = len(h2_counter)
    out['h2_total'] = sum(h2_counter.values())
    out['h2_max_repeat'] = h2_counter.most_common(1)[0] if h2_counter else ('', 0)

    css = size(os.path.join(SITE, 'assets', 'style.css'))
    js = size(os.path.join(SITE, 'assets', 'app.js'))
    vendor = 0
    vdir = os.path.join(SITE, 'assets', 'vendor')
    if os.path.isdir(vdir):
        vendor = sum(os.path.getsize(os.path.join(vdir, f)) for f in os.listdir(vdir))
    # JS actually referenced by pages (scripts + vendor libs included in <script src>)
    ref_js = set()
    for lang, f in all_files:
        for src in re.findall(r'<script src="([^"]+)"', read(os.path.join(SITE, lang, f))):
            ref_js.add(src.split('?')[0].replace('../', ''))
    js_loaded = sum(size(os.path.join(SITE, x)) for x in ref_js)
    out['js_loaded_per_page'] = js_loaded
    out['vendor_dir_bytes'] = vendor
    home = os.path.join(SITE, 'ar', 'home.html')
    hero_img = 0
    if os.path.exists(home):
        hs = read(home)
        m = re.search(r'imagesrcset="\.\./assets/img/([^"\s,]+)', hs)
        if m:
            hero_img = size(os.path.join(SITE, 'assets', 'img', m.group(1)))
        else:
            m2 = re.search(r'background-image:url\(\'\.\./([^\']+)\'\)', hs)
            if m2:
                hero_img = size(os.path.join(SITE, m2.group(1)))
    font = size(os.path.join(SITE, 'assets', 'fonts', 'ibm-plex-sans-arabic-400-arabic.woff2'))
    out['html_home_bytes'] = size(home)
    out['css_bytes'] = css
    out['js_bytes'] = js
    out['hero_image_bytes'] = hero_img
    out['first_load_kb'] = round((size(home) + css + js_loaded + hero_img + font) / 1024)
    out['webp_derivatives'] = len(os.listdir(os.path.join(SITE, 'assets', 'img'))) if os.path.isdir(os.path.join(SITE, 'assets', 'img')) else 0

    # --- score (deterministic, 100 points) ---
    def ratio(a, b):
        return 0 if b == 0 else max(0.0, min(1.0, a / b))

    seo = (5 * ratio(len(set(titles)), n) + 10 * ratio(out['desc_in_range'], n)
           + 8 * ratio(n - hreflang_bad, n) + 4 * ratio(n - jsonld_bad, n)
           + 3 * ratio(n - canonical_missing, n))
    links = 8 * ratio(n - len(broken), n) + 7 * ratio(n - orphans, n)
    a11y = (6 * ratio(total_img - empty_alt, total_img) + 6 * ratio(min(labels, inputs), max(1, inputs))
            + 4 * ratio(n - no_skip, n) + 4 * ratio(n - h1_multi, n))
    app_js = read(os.path.join(SITE, 'assets', 'app.js')) if os.path.exists(os.path.join(SITE, 'assets', 'app.js')) else ''
    perf = (7 * (1 if js_loaded <= 20000 else max(0.0, 1 - (js_loaded - 20000) / 200000))
            + 7 * (1 if out['first_load_kb'] <= 300 else max(0.0, 1 - (out['first_load_kb'] - 300) / 700))
            + 2 * (1 if not any('http' in x for x in ref_js) else 0)
            + 4 * (1 if out['webp_derivatives'] > 0 else 0))
    func = (3 * (1 if 'search-index.json' in app_js else 0)
            + 3 * (1 if 'api/catalog' in app_js else 0)
            + 4 * (1 if os.path.exists(os.path.join(SITE, '404.html')) else 0))
    max_rep = h2_counter.most_common(1)[0][1] if h2_counter else 0
    content = 5 * (1 - (max_rep / max(1, sum(h2_counter.values()))))
    total = round(seo + links + a11y + perf + func + content, 1)
    out['score_seo'] = round(seo, 1)
    out['score_links'] = round(links, 1)
    out['score_a11y'] = round(a11y, 1)
    out['score_perf'] = round(perf, 1)
    out['score_function'] = round(func, 1)
    out['score_content'] = round(content, 1)
    out['score_total'] = total

    tag = 'current' if SITE == os.path.join(ROOT, 'site') else 'baseline'
    json.dump(out, open(os.path.join(ROOT, 'data', 'audit_%s.json' % tag), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    for k, v in out.items():
        print('%-24s %s' % (k, v))
    print('SCORE (%s): %s/100' % (tag, total))


if __name__ == '__main__':
    main()
