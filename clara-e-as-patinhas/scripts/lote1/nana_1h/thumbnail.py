"""Naná Patinhas 1h thumbnails (PT only): same still/style as the published Naná thumbnail
(thumb_universal_notext.jpg: Clara asleep on the pillow) + a soft crescent moon and a few stars,
and, in the PT version, a "1 HORA" badge above "NANÁ PATINHAS" (Fredoka 700, white/yellow, brown stroke)."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SRC = f'{ROOT}/thumbnails/lote1/nana-patinhas/thumb_universal_notext.jpg'
OUT = f'{ROOT}/thumbnails/lote1/nana-patinhas-1h'; os.makedirs(OUT, exist_ok=True)
F7 = f'{ROOT}/assets/branding/fonts/fredoka-latin-700-normal.woff'
BROWN = '#5C331A'
im = Image.open(SRC).convert('RGB'); assert im.size == (1280, 720)

# gentle night tint towards blue at the top (no large black areas)
grad = Image.linear_gradient('L').resize((1280, 720)).point(lambda v: int((255 - v) * 0.45))
im = Image.composite(Image.new('RGB', im.size, '#1E2A5A'), im, grad)

# moon: soft glow + crescent (top-left, away from the face and the text)
cx, cy, r = 150, 120, 62
glow = Image.new('L', im.size, 0); ImageDraw.Draw(glow).ellipse([cx - r * 2.2, cy - r * 2.2, cx + r * 2.2, cy + r * 2.2], fill=55)
glow = glow.filter(ImageFilter.GaussianBlur(50)); im = Image.composite(Image.new('RGB', im.size, '#FFF3C4'), im, glow)
moon = Image.new('L', im.size, 0); dm = ImageDraw.Draw(moon)
dm.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255); dm.ellipse([cx - r + 34, cy - r - 14, cx + r + 34, cy + r - 14], fill=0)
moon = moon.filter(ImageFilter.GaussianBlur(1.2)); im = Image.composite(Image.new('RGB', im.size, '#FFE48A'), im, moon)
d = ImageDraw.Draw(im)
for x, y, s in [(300, 60, 7), (390, 140, 5), (250, 230, 4), (560, 50, 6), (700, 110, 4), (90, 290, 5)]:
    d.polygon([(x, y - s * 2), (x + s * .6, y - s * .6), (x + s * 2, y), (x + s * .6, y + s * .6), (x, y + s * 2), (x - s * .6, y + s * .6), (x - s * 2, y), (x - s * .6, y - s * .6)], fill='#FFF6D0')
im.save(f'{OUT}/thumb_1h_universal_notext.jpg', quality=90)

t = im.copy(); d = ImageDraw.Draw(t)
# "1 HORA" badge
fb = ImageFont.truetype(F7, 92); txt = '1 HORA'; w = d.textlength(txt, font=fb)
x1, y1 = 1240, 58; x0 = x1 - w - 64
d.rounded_rectangle([x0, y1, x1, y1 + 128], radius=40, fill='#3B4FA0', outline='#FFFFFF', width=7)
d.text(((x0 + x1) / 2, y1 + 66), txt, font=fb, fill='#FFFFFF', anchor='mm')
for i, (ln, col, sz) in enumerate(zip(['NANÁ', 'PATINHAS'], ('#FFFFFF', '#FFC81A'), (96, 112))):
    f = ImageFont.truetype(F7, sz)
    d.text((1240, 290 + i * 130), ln, font=f, fill=col, stroke_width=11, stroke_fill=BROWN, anchor='rm')
t.save(f'{OUT}/thumb_1h_pt.jpg', quality=90)
print(sorted(os.listdir(OUT)))
