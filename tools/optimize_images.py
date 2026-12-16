# -*- coding: utf-8 -*-
"""Build responsive WebP derivatives for the curated image set.
Originals in site/assets/images are never modified or deleted.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
SRC = os.path.join(SITE, 'assets', 'images')
OUT = os.path.join(SITE, 'assets', 'img')
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, 'tools'))

from content_data import PAGE_IMG, SECTION_IMG  # noqa: E402

WIDTHS = (480, 960)
used = {}
for p in list(PAGE_IMG.values()) + list(SECTION_IMG.values()):
    used[os.path.basename(p)] = p
# extra images used inside blocks / hero of custom pages
for extra in ('pharma-181.jpg', 'pharma-0799.jpg', 'pharma-407.jpg', 'pharma-1430.jpg',
              'pharma-1132.jpg', 'pharma-646.jpg', 'pharma-634.jpg', 'pharma-188.jpg',
              'pharma-343.jpg', 'pharma-669.jpg', 'pharma-1143.jpg', 'pharma-328.jpg',
              'pharma-410.jpg', 'pharma-1244.jpg', 'pharma-620.jpg', 'pharma-086.jpg',
              'pharma-407.jpg', 'pharma-443.jpg', 'pharma-684.jpg', 'pharma-0846.jpg',
              'pharma-029.jpg', 'pharma-422.jpg', 'pharma-191.jpg', 'pharma-171.jpeg',
              'dr-ridha-portrait.jpg'):
    used[extra] = 'assets/images/' + extra

meta = {}
for name, rel in sorted(used.items()):
    path = os.path.join(SRC, name)
    if not os.path.exists(path):
        print('MISSING', name)
        continue
    base = os.path.splitext(name)[0]
    im = Image.open(path)
    im = im.convert('RGB')
    w0, h0 = im.size
    biggest = None
    for w in WIDTHS:
        if w > w0:
            w = w0
        h = round(h0 * w / w0)
        out = os.path.join(OUT, '%s-%d.webp' % (base, w))
        if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(path):
            im.resize((w, h), Image.LANCZOS).save(out, 'WEBP', quality=76, method=6)
        biggest = (w, h)
    meta[name] = {'w': biggest[0], 'h': biggest[1], 'base': base}
    print('%-28s %4dx%-4d -> %s' % (name, w0, h0, biggest))

# ---- Open Graph image (1200x630) ----
og_src = os.path.join(SRC, 'pharma-181.jpg')
og_out = os.path.join(SITE, 'assets', 'og-default.jpg')
if os.path.exists(og_src):
    im = Image.open(og_src).convert('RGB')
    tw, th = 1200, 630
    scale = max(tw / im.width, th / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    left = (im.width - tw) // 2
    top = (im.height - th) // 2
    im = im.crop((left, top, left + tw, top + th))
    grad = Image.new('L', (tw, 1))
    for x in range(tw):
        grad.putpixel((x, 0), int(250 - 120 * (x / tw)))
    mask = grad.resize((tw, th))
    navy = Image.new('RGB', (tw, th), (10, 34, 57))
    im = Image.composite(navy, im, mask.point(lambda v: min(235, int(v * 0.92))))
    d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 62)
    f2 = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 26)
    f3 = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 21)
    d.text((72, 250), 'ALMAS PHARMA', font=f1, fill=(255, 255, 255))
    d.text((74, 326), 'SCIENTIFIC BUREAU', font=f3, fill=(169, 138, 70))
    d.text((72, 400), 'Better health  \u00b7  A brighter tomorrow', font=f2, fill=(200, 216, 232))
    d.text((72, 470), 'Baghdad, Iraq  \u00b7  +964 771 055 7972', font=f3, fill=(160, 182, 205))
    im.save(og_out, 'JPEG', quality=86, optimize=True, progressive=True)
    print('og-default.jpg', os.path.getsize(og_out), 'bytes')

json.dump(meta, open(os.path.join(ROOT, 'data', 'image_meta.json'), 'w', encoding='utf-8'), indent=1)
print('images:', len(meta))
