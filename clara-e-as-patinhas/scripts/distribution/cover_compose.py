"""Capa oficial do single (3000x3000) a partir do still renderizado no Blender (cover_render.py).
Só texto em Fredoka (OFL): título + nome do artista. Sem logotipo, URL, data ou preço (Apple Music Style Guide 7.3).
Saída: PNG RGB 8 bits sRGB sem perfil ICC embutido (Spotify: 24 bits por pixel, sem perfis embutidos) + prévias 64/300 px.
  python3 cover_compose.py PLATE.png OUTDIR"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F7 = f'{ROOT}/assets/branding/fonts/fredoka-latin-700-normal.woff'
plate, outdir = sys.argv[1], sys.argv[2]; os.makedirs(outdir, exist_ok=True)
VARIANTS = {  # slug: (título na capa = título do metadado, linha pequena opcional)
    'pt': ('Naná Patinhas', None),
    'en': ('Nana, Little Paws', None),
    'es': ('Nana, Patitas', None),
    'instrumental': ('Naná Patinhas', 'Instrumental'),
}
ARTIST = 'Clara & Paws'
S = 3000
base = Image.open(plate).convert('RGB')
if base.size != (S, S): raise SystemExit(f'plate must be {S}x{S}, got {base.size} (do not upscale)')
base = ImageEnhance.Color(base).enhance(1.08)
# legibilidade: céu um pouco mais escuro no topo e grama mais escura embaixo (gradientes suaves)
grad = Image.new('L', (1, S))
for y in range(S):
    top = max(0.0, 1 - y / 900) ** 1.6 * 0.38; bot = max(0.0, (y - 2350) / 650) ** 1.4 * 0.55
    grad.putpixel((0, y), int(255 * min(1.0, top + bot)))
grad = grad.resize((S, S))
night = Image.new('RGB', (S, S), (10, 14, 40))
base = Image.composite(night, base, grad)

def text_block(img, txt, cy, size, fill, stroke, sw, maxw=2700, glow=None):
    d = ImageDraw.Draw(img); f = ImageFont.truetype(F7, size)
    while d.textlength(txt, font=f) > maxw: size -= 8; f = ImageFont.truetype(F7, size)
    if glow:  # brilho suave atrás do texto
        g = Image.new('L', img.size, 0); ImageDraw.Draw(g).text((S // 2, cy), txt, font=f, anchor='mm', fill=255, stroke_width=sw * 3)
        g = g.filter(ImageFilter.GaussianBlur(40)); img.paste(Image.new('RGB', img.size, glow), (0, 0), g.point(lambda v: int(v * 0.55)))
        d = ImageDraw.Draw(img)
    d.text((S // 2, cy), txt, font=f, anchor='mm', fill=fill, stroke_width=sw, stroke_fill=stroke)
    return size

for slug, (title, small) in VARIANTS.items():
    im = base.copy()
    text_block(im, title, 360, 340, '#FFF6DC', '#1B2350', 16, glow=(255, 214, 120))
    if small: text_block(im, small, 620, 150, '#CFE0FF', '#1B2350', 10)
    text_block(im, ARTIST, 2740, 250, '#FFC81A', '#5C331A', 16)
    name = f'nana-patinhas_cover_{slug}_3000'
    im.save(f'{outdir}/{name}.png', optimize=True)          # RGB 8 bits, sem ICC
    if os.environ.get('JPG_DIR'): im.save(f"{os.environ['JPG_DIR']}/{name}.jpg", quality=95, subsampling=0)  # JPG fora do git
    im.resize((300, 300), Image.LANCZOS).save(f'{outdir}/{name.replace("_3000", "_preview300")}.png')
    im.resize((64, 64), Image.LANCZOS).save(f'{outdir}/{name.replace("_3000", "_preview64")}.png')
print(sorted(os.listdir(outdir)))
