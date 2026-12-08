# Żółta gwiazdka na białej koszulce (w Midjourney bywa pomarańczowa).
# Yellow star on the white T-shirt (Midjourney often draws it orange).
import numpy as np
from PIL import Image
from scipy import ndimage

def zolta(im, obszar=(220, 400, 420, 560)):
    # obszar = gdzie bywa koszulka Amelii / the area where Amelia's shirt can be
    a = np.array(im.convert('RGB')).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    k = (r > 200) & (g > 130) & (g < 225) & (b < 175) & (r - g > 25) & (g - b > 15)
    white = (a.min(-1) > 185) & (a.max(-1) - a.min(-1) < 62)
    lab, n = ndimage.label(k); boxes = ndimage.find_objects(lab); found = []
    for i, sl in enumerate(boxes, 1):
        y, x = sl; h, w = y.stop - y.start, x.stop - x.start
        if not (6 <= h <= 34 and 6 <= w <= 34 and 0.6 < w / h < 1.7): continue
        if not (obszar[0] <= x.start <= obszar[2] and obszar[1] <= y.start <= obszar[3]): continue
        pad = 8
        big = (slice(max(y.start - pad, 0), y.stop + pad), slice(max(x.start - pad, 0), x.stop + pad))
        m = lab[big] == i
        ring = ndimage.binary_dilation(m, iterations=6) & ~ndimage.binary_dilation(m, iterations=2)
        if white[big][ring].mean() < 0.6: continue
        soft = ndimage.binary_dilation(m, iterations=1) & ~white[big] & (a[big].sum(-1) > 300)
        patch = a[big]
        lum = patch[..., 0:3].mean(-1) / max(patch[m].mean(), 1)
        new = np.array([255, 208, 28]) * np.clip(lum, 0.9, 1.05)[..., None]
        patch[soft] = np.clip(new[soft], 0, 255)
        found.append((x.start, y.start, w, h))
    return Image.fromarray(a.astype(np.uint8)), found
