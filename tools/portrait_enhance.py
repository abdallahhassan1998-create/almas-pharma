from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter, ImageOps, ImageDraw

SRC = Path(r"C:\Users\hp\Downloads\WhatsApp Image 2026-12-16 at 6.48.21 AM.jpeg")
OUT = Path(r"C:\Users\hp\Desktop\AlmasPharma\site\assets\images\dr-ridha-portrait.jpg")

im = Image.open(SRC).convert("RGB")
w, h = im.size
print("source size:", w, h)

# Crop tightly around the doctor on the RIGHT: head and shoulders.
left = int(w * 0.575)
top = int(h * 0.255)
right = int(w * 0.995)
bottom = int(h * 0.905)
crop = im.crop((left, top, right, bottom))

# Upscale for a crisp corporate portrait.
scale = 2
crop = crop.resize((crop.width * scale, crop.height * scale), Image.Resampling.LANCZOS)

# Natural, balanced enhancement.
crop = ImageOps.autocontrast(crop, cutoff=1)
crop = ImageEnhance.Brightness(crop).enhance(1.04)
crop = ImageEnhance.Contrast(crop).enhance(1.12)
crop = ImageEnhance.Color(crop).enhance(1.08)
crop = ImageEnhance.Sharpness(crop).enhance(1.25)
crop = crop.filter(ImageFilter.UnsharpMask(radius=1.6, percent=115, threshold=3))

# Portrait-style depth: keep the face sharp, soften the background gently.
cw, ch = crop.size
sharp = crop.copy()
blurred = crop.filter(ImageFilter.GaussianBlur(16))
mask = Image.new("L", (cw, ch), 0)
md = ImageDraw.Draw(mask)
fx, fy = int(cw * 0.52), int(ch * 0.235)
rx, ry = int(cw * 0.34), int(ch * 0.17)
md.ellipse((fx - rx, fy - ry, fx + rx, fy + ry), fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(70))
crop = Image.composite(sharp, blurred, mask)

# Subtle navy corporate tint, strongest away from the face.
overlay = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
d = ImageDraw.Draw(overlay)
for i in range(ch):
    a = int(26 * (abs(i - fy) / ch))
    a = max(0, min(26, a))
    d.line([(0, i), (cw, i)], fill=(11, 24, 51, a))
for i in range(cw):
    a = int(20 * (abs(i - fx) / cw))
    d.line([(i, 0), (i, ch)], fill=(11, 24, 51, int(a)))
crop = Image.alpha_composite(crop.convert("RGBA"), overlay).convert("RGB")

OUT.parent.mkdir(parents=True, exist_ok=True)
crop.save(OUT, "JPEG", quality=96, subsampling=0, optimize=True)
print("saved:", OUT, crop.size, OUT.stat().st_size, "bytes")
