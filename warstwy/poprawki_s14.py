# Str. 14: usuwa starego tatę z planszy i daje nowemu brązowe oczy (jak na str. 8). Współrzędne dla 700 px.
# Page 14: removes the old Dad from the plate and gives the new one brown eyes (as on page 8). 700 px coordinates.
import numpy as np
from PIL import Image
from scipy import ndimage

a = np.array(Image.open('zrodla/s14_oryginal.png').convert('RGB'))
out = a.copy()
for x0, y0, x1, y1 in [(384, 386, 576, 532), (362, 532, 576, 672), (416, 370, 464, 386)]:
    for x in range(x0, x1):
        dy = round((x - 640) * 0.014)
        for y in range(y0, y1):
            if x >= 408: out[y, x] = a[y - dy, 640]          # ściana, listwa i podłoga z czystej kolumny / clean column
            else: out[y, x] = a[y, x] if y > 566 and x < 384 else a[470, 396]
# lewa strona narożnika: ściana, listwa, podłoga / left of the corner: wall, skirting, floor
for x in range(362, 408):
    top = round(570 + (408 - x) * 0.235)                     # górna krawędź listwy / top of skirting
    for y in range(532, 672):
        d = y - top
        if d < -2: out[y, x] = a[470, 396]
        else: out[y, x] = a[min(702, round(y + (x - 340) * 0.235)), 340]
out[386:570, 404:414] = a[196:380, 404:414]                  # linia narożnika / corner line
out[374:389, 412:418] = a[470, 396]                          # resztki starej głowy / old head leftovers
out[384:389, 460:496] = a[470, 396]
out[381:389, 410:414] = a[470, 396]
box = out[512:546, 260:294]                                  # żółta gwiazdka jak na str. 8 / yellow star as on page 8
star = (box[..., 0] > 200) & (box[..., 0].astype(int) - box[..., 2] > 50) & (box[..., 1] > 120)
light = star & (box[..., 1] > 180)
box[light] = (255, 214, 36); box[star & ~light] = (226, 170, 10)
print('star', star.sum())
Image.fromarray(out).save('zrodla/plansza_deszcz.png')

t = np.array(Image.open('zrodla/s14_tata_oryg.png').convert('RGB')).astype(float)
yy, xx = np.mgrid[:t.shape[0], :t.shape[1]]
for ex, ey in [(272, 153), (320, 141)]:
    lab, _ = ndimage.label((t.sum(-1) < 120) & (((xx-ex)/8)**2 + ((yy-ey)/12)**2 <= 1))
    assert lab[ey, ex], (ex, ey)
    m = lab == lab[ey, ex]; ys, xs = np.where(m); mx, my = xs.mean(), ys.mean()
    inner = ndimage.binary_erosion(m)
    t[inner] = (128, 74, 34)
    t[inner & (((xx-mx)/2.8)**2 + ((yy-my)/5)**2 <= 1)] = (25, 12, 6)
    t[(xx-mx-1.5)**2 + (yy-my+4)**2 <= 3] = (255, 252, 245)
Image.fromarray(t.astype(np.uint8)).save('zrodla/s14_tata.png')
