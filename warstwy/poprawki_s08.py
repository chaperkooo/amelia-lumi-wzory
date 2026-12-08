# Poprawki str. 8: guzik, klocek, oczy, kołnierz, gwiazdka. Współrzędne dla podglądu 700 px.
# Page 8 fixes: button, block, eyes, collar, star. Coordinates are for the 700 px preview.
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

def load(p): return np.array(Image.open(p).convert('RGB')).astype(float)
def region(mask, seed):
    lab, _ = ndimage.label(mask); x, y = seed
    assert lab[y, x], seed
    return lab == lab[y, x]

t = load('zrodla/s08_tata_oryg.png')
r, g, b = t[..., 0].copy(), t[..., 1].copy(), t[..., 2].copy()

# 1. kołnierz w kolorze płaszcza / collar in coat colour
light = (r > 180) & (g > 140) & (b > 105) & (b < 240)
coat = np.array(t[430, 520])
for seed in [(375, 240), (365, 295), (515, 240), (485, 310)]:
    m = region(light, seed); print('collar', seed, m.sum(), 'coat', coat)
    m = ndimage.binary_dilation(m) & light
    t[m] = np.clip(t[m] * (coat / np.array([243, 227, 201])), 0, 255)

# 2. usunięcie brązowego klocka / remove the brown block
brown = (r > 70) & (r < 170) & (g > 30) & (g < 80) & (b < 50)
m = region(brown, (390, 540)); print('block', m.sum(), ndimage.find_objects(m.astype(int)))
near = ndimage.binary_dilation(m, iterations=5)
low = np.zeros(m.shape, bool); low[556:580, 362:432] = True
t[ndimage.binary_dilation(m, iterations=1) | (near & low)] = 255

# resztki po klocku / leftovers of the block
poly = Image.new('L', (t.shape[1], t.shape[0]), 0)
ImageDraw.Draw(poly).polygon([(356, 519), (434, 525), (436, 577), (371, 577), (369, 553), (356, 537)], fill=255)
t[np.array(poly) > 0] = 255

# 3. brakujący guzik: puste miejsce, dziurki i nitka / missing button: spot, holes, thread
yy, xx = np.mgrid[:t.shape[0], :t.shape[1]]
cy, cx = 520, 505
ring = ((xx - cx)**2 + (yy - cy)**2 > 22**2) & ((xx - cx)**2 + (yy - cy)**2 < 27**2) & (t[..., 0] > 190) & (t[..., 1] > 130)
fill = np.median(t[ring], axis=0)
t[(xx - cx)**2 + (yy - cy)**2 <= 21**2] = fill
S = 4
im = Image.fromarray(t.astype(np.uint8))
big = im.resize((im.width * S, im.height * S), Image.LANCZOS); d = ImageDraw.Draw(big)
for dx, dy in [(-4, -3), (4, -3)]:
    d.ellipse([(cx+dx-2.2)*S, (cy+dy-2.2)*S, (cx+dx+2.2)*S, (cy+dy+2.2)*S], fill=(60, 25, 10))
d.arc([(cx-13)*S, (cy-13)*S, (cx+13)*S, (cy+13)*S], 0, 360, fill=(150, 98, 52), width=int(1.6*S))
d.line([(p[0]*S, p[1]*S) for p in [(cx-4, cy-3), (cx+4, cy-3), (cx+1, cy+4), (cx+9, cy+13), (cx+3, cy+24), (cx+8, cy+31)]], fill=(70, 30, 12), width=int(2.6*S), joint='curve')

# 4. brązowe oczy / brown eyes
arr = np.array(big.resize(im.size, Image.LANCZOS)).astype(float)
for ex, ey in [(402, 144), (450, 142)]:
    dark = (arr.sum(-1) < 120)
    m = region(dark & (((xx-ex)/7.5)**2 + ((yy-ey)/11)**2 <= 1), (ex, ey))
    ys, xs = np.where(m); mx, my = xs.mean(), ys.mean()
    inner = ndimage.binary_erosion(m, iterations=1)
    arr[inner] = (128, 74, 34)
    arr[inner & (((xx-mx)/2.8)**2 + ((yy-my)/5)**2 <= 1)] = (25, 12, 6)
    arr[(xx-mx-1.5)**2 + (yy-my+4)**2 <= 3] = (255, 252, 245)
Image.fromarray(arr.astype(np.uint8)).save('zrodla/s08_tata.png')

a = load('zrodla/s08_amelia_lumi_oryg.png')
box = a[385:430, 308:352]
star = (box[..., 0] > 200) & (box[..., 0] - box[..., 2] > 50)
fillm = star & (box[..., 1] > 180); edge = star & ~fillm
box[fillm] = (255, 214, 36); box[edge] = (226, 170, 10)
print('star', star.sum())
Image.fromarray(a.astype(np.uint8)).save('zrodla/s08_amelia_lumi.png')
