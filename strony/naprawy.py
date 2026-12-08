# Usuwa małe plamki ze strony 27. Strony 11 i 15 to nowe, czyste zrzuty z Midjourney (bez strzałki).
# Removes small spots on page 27. Pages 11 and 15 are fresh clean captures from Midjourney (no pointer).
import cv2, numpy as np, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
im = cv2.imread('../warstwy/strona_27_warstwy.png'); m = np.zeros(im.shape[:2], np.uint8)
for x0, y0, x1, y1 in [(72,460,92,474),(385,436,397,447),(153,301,165,315),(492,560,552,574)]:
    m[y0:y1, x0:x1] = 255
cv2.imwrite('naprawione/strona_27.png', cv2.inpaint(im, m, 4, cv2.INPAINT_TELEA))

# strona 28: ciemna kreska pod Lumi / page 28: dark dash under Lumi
im = cv2.imread('../warstwy/strona_28_warstwy.png'); m = np.zeros(im.shape[:2], np.uint8); m[424:437, 315:356] = 255
cv2.imwrite('naprawione/strona_28.png', cv2.inpaint(im, m, 4, cv2.INPAINT_TELEA))

# strona 22: resztki linii klocka koło Leo -> piksele z planszy tła / block-line leftovers -> background plate pixels
from PIL import Image
pg = Image.open('../warstwy/strona_22_warstwy.png').convert('RGB')
bg = Image.open('../warstwy/zrodla/plansza_schody.png').convert('RGB'); w, h = bg.size
bg = bg.crop((6, 6, w - 6, min(h, w) - 6)).resize((700, 700), Image.LANCZOS)
for b in [(46,540,63,551),(125,662,135,671),(174,641,184,653),(186,642,197,650),(227,586,232,615)]:
    pg.paste(bg.crop(b), b)
pg.save('naprawione/strona_22.png')

# strona 24: luźna kreska nad włosami Leo / page 24: stray line above Leo's hair
pg = Image.open('../warstwy/strona_24_warstwy.png').convert('RGB')
for b in [(34,268,66,281),(66,268,94,274),(134,272,176,288)]: pg.paste(bg.crop(b), b)
pg.save('naprawione/strona_24.png')
