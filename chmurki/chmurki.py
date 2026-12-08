# Tekst w chmurce na ilustracji. / Text in a soft cloud on top of a page picture.
# *gwiazdki* = myśli w głowie (kursywa, fiolet). / *asterisks* = inner talk (italic, violet).
import os, re, sys
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageFilter

ALPHA = 245                    # krycie chmurki 0–255 / cloud opacity 0–255
S = 1400                       # robocza wielkość strony / working page size
INK, VIOLET, EDGE = (45, 34, 40), (92, 60, 150), (120, 140, 185)
FONTY = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonty')
F = lambda i, s: ImageFont.truetype(f'{FONTY}/Mali-Medium{"Italic" if i else ""}.ttf', s)

def wrap(text, size, width):
    lines, cur, w, ital = [], [], 0, False
    space = F(False, size).getlength(' ')
    for tok in text.split():
        start = tok.startswith('*'); ital = ital or start
        word = tok.replace('*', ''); style = ital
        if '*' in tok[1:] or (tok == '*'): ital = False
        L = F(style, size).getlength(word)
        if cur and w + space + L > width: lines.append((cur, w)); cur, w = [], 0
        w += (space if cur else 0) + L; cur.append((word, style, L))
    lines.append((cur, w))
    return lines, space

def cloud_mask(size, box, r):
    # prostokąt z falistym brzegiem / rectangle with a scalloped edge
    m = Image.new('L', size, 0); d = ImageDraw.Draw(m); x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=r, fill=255)
    def row(a, b): n = max(2, round((b - a) / (r * 1.5))); return [a + (b - a) * i / n for i in range(n + 1)]
    for i, x in enumerate(row(x0 + r, x1 - r)):
        k = r * (1.0 if i % 2 else 0.8)
        for y in (y0 + r * 0.35, y1 - r * 0.35): d.ellipse((x - k, y - k, x + k, y + k), fill=255)
    for y in row(y0 + r, y1 - r):
        for x in (x0 + r * 0.35, x1 - r * 0.35): d.ellipse((x - r * .8, y - r * .8, x + r * .8, y + r * .8), fill=255)
    return m

def page(src, text, out=None, top=80, size=40, width=1120, side=S):
    # top/size/width liczone dla strony 1400 px i skalowane do `side` / values are for a 1400 px page, scaled to `side`
    k = side / 1400
    im = (src if isinstance(src, Image.Image) else Image.open(src)).convert('RGBA').resize((side, side), Image.LANCZOS)
    top, size, width = round(top * k), round(size * k), round(width * k)
    lines, space = wrap(text, size, width)
    lh = int(size * 1.42); tw = max(w for _, w in lines); th = lh * len(lines)
    pad, r = round(34 * k), round(46 * k)
    box = ((side - tw) / 2 - pad, top, (side + tw) / 2 + pad, top + th + 2 * pad)
    m = cloud_mask(im.size, box, r)
    # cień i obwódka tylko NA ZEWNĄTRZ, żeby nie przyciemniały wnętrza / shadow and edge only OUTSIDE the cloud
    def layer(rgb, mask, alpha):
        l = Image.new('RGBA', im.size, rgb + (0,)); l.putalpha(mask.point(lambda v: v * alpha // 255)); return l
    outside = lambda x: ImageChops.subtract(x, m)
    im.alpha_composite(layer((40, 40, 70), outside(ImageChops.offset(m.filter(ImageFilter.GaussianBlur(12 * k)), 0, round(8 * k))), 45))
    im.alpha_composite(layer(EDGE, outside(m.filter(ImageFilter.MaxFilter(round(3 * k) * 2 + 1))), 170))
    im.alpha_composite(layer((255, 255, 253), m, ALPHA))
    d = ImageDraw.Draw(im)
    for i, (words, w) in enumerate(lines):
        x = (side - w) / 2; y = top + pad + i * lh
        for word, it, L in words:
            d.text((x, y), word, font=F(it, size), fill=VIOLET if it else INK); x += L + space
    im = im.convert('RGB')
    if out: im.save(out)
    return im, len(lines), (box[3] + r) / k
