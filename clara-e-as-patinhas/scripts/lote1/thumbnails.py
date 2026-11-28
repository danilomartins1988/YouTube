"""Lote 1 thumbnails: ONE protagonist, clean (blurred) background, PT/EN/ES text + universal no-text.
Usage: thumbnails.py SLUG FRAME.png CX CY W   (crop centre/width in source pixels; 16:9 crop)"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
slug, src, cx, cy, w = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
OUT = f'{ROOT}/thumbnails/lote1/{slug}'; os.makedirs(OUT, exist_ok=True)
F7 = f'{ROOT}/assets/branding/fonts/fredoka-latin-700-normal.woff'
TXT = json.load(open(f'{ROOT}/metadata/lote1/thumb_texts.json'))[slug]
h = int(w * 9 / 16); im = Image.open(src).convert('RGB').crop((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2)).resize((1280, 720), Image.LANCZOS)
# clean background: blur everything outside a soft ellipse around the protagonist (left-centre)
mask = Image.new('L', (1280, 720), 0); ImageDraw.Draw(mask).ellipse([200, 60, 860, 720], fill=255); mask = mask.filter(ImageFilter.GaussianBlur(60))
bg = im.filter(ImageFilter.GaussianBlur(14)); im = Image.composite(im, bg, mask)
im = ImageEnhance.Color(im).enhance(1.12)
im.save(f'{OUT}/thumb_universal_notext.jpg', quality=90)
for lg, txt in TXT.items():
    t = im.copy(); d = ImageDraw.Draw(t); words = txt.split(' ')
    if ',' in txt: lines = [txt.split(',', 1)[0] + ',', txt.split(',', 1)[1].strip()]
    else: lines = [' '.join(words[:len(words) // 2 + len(words) % 2]), ' '.join(words[len(words) // 2 + len(words) % 2:])] if len(words) > 1 else [txt]
    for i, (ln, col, sz) in enumerate(zip(lines, ('#FFFFFF', '#FFC81A'), (96, 112))):
        f = ImageFont.truetype(F7, sz)
        while d.textlength(ln, font=f) > 520 and sz > 40: sz -= 4; f = ImageFont.truetype(F7, sz)
        d.text((1240, 210 + i * 130), ln, font=f, fill=col, stroke_width=11, stroke_fill='#5C331A', anchor='rm')
    t.save(f'{OUT}/thumb_{lg}.jpg', quality=90)
print(sorted(os.listdir(OUT)))
