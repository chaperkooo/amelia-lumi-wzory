# Składa PDF-y próbne (wnętrze 32 str. + okładka), PL i EN. / Builds proof PDFs (32-page interior + cover), PL and EN.
# Użycie / use:  python3 chmurki/zloz.py <folder_wynikowy> [dedykacja.json]
# Wymiary KDP: strona ze spadem 8,625 x 8,75 cala; okładka (32 str., premium color) 17,325 x 8,75 cala.
import io, json, os, re, sys
import numpy as np
from scipy import ndimage
from PIL import Image, ImageDraw
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from chmurki import page as chmurka, F, INK, VIOLET
from gwiazdka import zolta

DPI = 300
PW, PH = 2588, 2625                       # 8.625 x 8.75 in
CREAM, GOLD = (255, 251, 242), (242, 190, 40)
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
DED = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {'PL': ['(dedykacja)'], 'EN': ['(dedication)']}

def obraz(n):
    if n in (3, 4, 5, 7, 8): p = f'strony/podglad/strona_{n:02d}_podglad.png'
    elif n in (11, 15, 22, 24, 27, 28): p = f'strony/naprawione/strona_{n}.png'
    elif n in (9, 10, 13, 14, 16, 17, 18, 25): p = f'strony/gotowe/strona_{n:02d}_podglad.png'
    elif n == 6: p = 'warstwy/strona_08n_warstwy.png'
    elif n == 12: p = 'warstwy/strona_14n_warstwy.png'
    else: p = f'warstwy/strona_{n}_warstwy.png'
    im = Image.open(os.path.join(ROOT, p)).convert('RGB').resize((700, 700), Image.LANCZOS)
    if n != 27: im, _ = zolta(im)            # str. 27 to piżama / page 27 is pyjamas
    return im

def teksty(lang):
    s = open(os.path.join(ROOT, f'tekst/tekst_{lang}.md'), encoding='utf-8').read()
    parts = re.split(r'^## (?:Str\.|Page) (\d+)\s*$', s, flags=re.M)
    t = {int(parts[i]): ' '.join(parts[i + 1].split()) for i in range(1, len(parts), 2)}
    assert sorted(t) == list(range(3, 31)), sorted(t)
    return t

# ustawienia chmurek dla stron, gdzie domyślne nie pasują / cloud settings for pages that need their own
UKLAD = {16: dict(width=940, size=38), 25: dict(width=1200, size=34, top=56)}
W_DOL = {25: 62}                          # obrazek przesunięty w dół, żeby chmurka nie zakrywała głów / shifted down

def na_papier(sq, nr):
    # kwadrat 2625 -> strona 2588: obcinamy od strony grzbietu / square -> page: trim on the binding side
    big = sq.resize((PH, PH), Image.LANCZOS); cut = PH - PW
    x = cut if nr % 2 == 1 else 0
    return big.crop((x, 0, x + PW, PH))

def linie(d, cx, y, items, size, fill=INK, lh=1.45, ital=False):
    for t in items:
        f = F(ital, size); d.text((cx - f.getlength(t) / 2, y), t, font=f, fill=fill); y += int(size * lh)
    return y

def lamanie(text, f, width):
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if f.getlength(t) > width and cur: out.append(cur); cur = w
        else: cur = t
    return out + [cur]

def gwiazda(d, x, y, r, fill=GOLD):
    import math
    d.polygon([(x + r * (1 if k % 2 == 0 else .45) * math.sin(k * math.pi / 5), y - r * (1 if k % 2 == 0 else .45) * math.cos(k * math.pi / 5)) for k in range(10)], fill=fill)

def wycinek(p, box=None, h=400):
    im = Image.open(os.path.join(ROOT, p)).convert('RGB')
    if box: im = im.crop(box)
    a = np.array(im).astype(int)
    jasne = (a.min(-1) > 232)                           # białe tło połączone z brzegiem / white touching the border
    lab, _ = ndimage.label(np.pad(jasne, 1, constant_values=True))
    tlo = (lab == lab[0, 0])[1:-1, 1:-1]
    lab2, n = ndimage.label(~tlo)                       # zostaje tylko największy kształt / keep the largest shape
    sizes = ndimage.sum(~tlo, lab2, range(1, n + 1))
    keep = ndimage.binary_fill_holes(lab2 == 1 + int(np.argmax(sizes)))
    a[~keep] = CREAM
    ys, xs = np.where(keep)
    im = Image.fromarray(a.astype(np.uint8)).crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)

def tytulowa(lang):
    im = Image.new('RGB', (PW, PH), CREAM); d = ImageDraw.Draw(im); cx = PW / 2
    linie(d, cx, 420, ['Amelia i Lumi' if lang == 'PL' else 'Amelia and Lumi'], 270)
    gwiazda(d, cx, 900, 70)
    l = wycinek('lumi/lumi_01_spokojny_WZOR.png', h=900); im.paste(l, (int(cx - l.width / 2), 1080))
    linie(d, cx, 2150, ['Tomasz Zakrzewski'], 100)
    return im

def dedykacja(lang):
    im = Image.new('RGB', (PW, PH), CREAM); d = ImageDraw.Draw(im); cx = PW / 2
    y = linie(d, cx, 330, DED[lang], 76, VIOLET)
    gwiazda(d, cx, y + 90, 50)
    stopka = (['Tekst i opracowanie: Tomasz Zakrzewski', '© 2026 Tomasz Zakrzewski. Wszelkie prawa zastrzeżone.', 'Ilustracje powstały z użyciem narzędzi AI (Midjourney).']
              if lang == 'PL' else
              ['Text and concept: Tomasz Zakrzewski', '© 2026 Tomasz Zakrzewski. All rights reserved.', 'Illustrations created with AI tools (Midjourney).'])
    linie(d, cx, 2250, stopka, 48, (110, 100, 105))
    return im

def dla_doroslych(lang):
    s = open(os.path.join(ROOT, 'tekst/ksiazka_pl_en.md'), encoding='utf-8').read()
    blok = s.split('## Str. 31')[1].split('## Str. 32')[0]
    blok = blok.split('### PL')[1].split('### EN')[0] if lang == 'PL' else blok.split('### EN')[1]
    akapity = [a.strip() for a in blok.replace('---', '').split('\n') if a.strip()]
    L, R, TOP, BOT = 260, PW - 260, 200, PH - 200
    for size in range(66, 40, -1):                       # największa czcionka, która się mieści / largest size that fits
        im = Image.new('RGB', (PW, PH), CREAM); d = ImageDraw.Draw(im); y = TOP
        for a in akapity:
            head = a.startswith('**'); bullet = a.startswith('- ')
            t = a.replace('**', '')[2 if bullet else 0:]
            fs = int(size * 1.35) if head else size
            f = F(False, fs); x = L + (60 if bullet else 0)
            if bullet: gwiazda(d, L + 18, y + fs * .65, fs * .28)
            for ln in lamanie(t, f, R - x):
                d.text((x, y), ln, font=f, fill=VIOLET if head else INK); y += int(fs * 1.34)
            y += int(size * (0.15 if bullet else 0.55))
        if y <= BOT: return im, round(size * 72 / DPI, 1)
    raise SystemExit('str. 31 się nie mieści / page 31 does not fit')

def emocje(lang):
    im = Image.new('RGB', (PW, PH), CREAM); d = ImageDraw.Draw(im); cx = PW / 2
    pl = lang == 'PL'
    linie(d, cx, 170, ['Jak czuje się Lumi?' if pl else 'How does Lumi feel?'], 150, VIOLET)
    S2 = 'lumi/lumi_02_emocje_sciaga.png'
    pola = [('lumi/lumi_01_spokojny_WZOR.png', None, 410, ['Spokojny Lumi'] if pl else ['Calm Lumi']),
            (S2, (402, 80, 790, 480), 420, ['Radosny Lumi'] if pl else ['Happy Lumi']),
            (S2, (795, 130, 1180, 515), 400, ['Smutny Lumi'] if pl else ['Sad Lumi']),
            ('lumi/lumi_03_kolczasty.png', None, 360, ['Kolczasty Lumi:', 'wszystkiego jest za dużo'] if pl else ['Spiky Lumi:', 'everything is too much']),
            (S2, (1620, 290, 1860, 510), 240, ['Malutki Lumi:', 'trochę się boi'] if pl else ['Tiny Lumi:', 'a little scared'])]
    gdzie = [(480, 440), (1294, 440), (2108, 440), (800, 1180), (1788, 1180)]
    for (p, box, h, podpis), (x, y) in zip(pola, gdzie):
        c = wycinek(p, box, h); im.paste(c, (x - c.width // 2, y + 430 - c.height))
        linie(d, x, y + 465, podpis, 70)
    q = (['Pokaż, jak dziś czuje się twój Lumi.', 'Kiedy ty bywasz kolczasty?', 'Co ci wtedy pomaga?'] if pl else
         ['Show how your Lumi feels today.', 'When do you feel spiky?', 'What helps you then?'])
    linie(d, cx, 2070, q, 92, VIOLET)
    return im

def okladka(lang):
    W, H = 5198, PH                                   # 17.325 x 8.75 in
    pl = lang == 'PL'
    im = Image.new('RGB', (W, H), CREAM)
    art = Image.open(os.path.join(ROOT, 'warstwy/okladka_warstwy.png')).convert('RGB').resize((700, 700))
    art, _ = zolta(art)
    big = art.resize((H, H), Image.LANCZOS)
    front = big.crop(((H - PW) // 2, 0, (H - PW) // 2 + PW, H))
    # tył: to samo niebo i trawa co na przodzie, bez postaci / back: same sky and grass as the front, no characters
    niebo = big.crop((0, 0, 4, int(H * .72))).resize((1, int(H * .86))).resize((W - PW, int(H * .86)))
    back = Image.new('RGB', (W - PW, H), niebo.getpixel((0, niebo.height - 1))); back.paste(niebo, (0, 0))
    grass = big.getpixel((30, H - 40)); g = ImageDraw.Draw(back)
    g.ellipse((-500, int(H * .755), W - PW + 500, int(H * .90)), fill=grass); g.rectangle((0, int(H * .82), W - PW, H), fill=grass)
    im.paste(back, (0, 0)); im.paste(front, (W - PW, 0))
    d = ImageDraw.Draw(im)
    fx = W - PW + (PW - 38) / 2
    linie(d, fx, 270, ['Amelia i Lumi' if pl else 'Amelia and Lumi'], 300 if pl else 270)
    linie(d, fx, 690, ['Opowieść o przyjaźni i byciu sobą' if pl else 'A story about friendship and being yourself'], 95 if pl else 88, VIOLET)
    linie(d, fx, H - 250, ['Tomasz Zakrzewski'], 90, (255, 255, 255))
    blurb = ('Amelia ma przyjaciela, którego widzi tylko ona. Lumi pomaga jej słyszeć koncert świata i zauważać to, co inni mijają. '
             'Ale gdy robi się za głośno, jego miękkie futerko zamienia się w kolce. Ciepła opowieść o wrażliwości, przyjaźni '
             'i o pytaniu, które potrafi zmienić wszystko: „Czego potrzebujesz?”.' if pl else
             'Amelia has a friend that only she can see. Lumi helps her hear the concert of the world and notice what others miss. '
             'But when everything gets too loud, his soft fur turns into spikes. A warm story about sensitivity, friendship '
             'and the one question that can change everything: “What do you need?”')
    f = F(False, 82); ln = lamanie(blurb, f, 1850)
    bcx = (W - PW) / 2; th = len(ln) * int(82 * 1.5)
    d.rounded_rectangle((bcx - 1060, 420, bcx + 1060, 420 + th + 180), radius=90, fill=(255, 255, 253))
    linie(d, bcx, 510, ln, 82, lh=1.5)
    # prawy dolny róg tyłu zostaje pusty na kod kreskowy KDP / lower right of the back stays empty for the KDP barcode
    return im

def pdf(sciezka, strony, w, h):
    c = canvas.Canvas(sciezka, pagesize=(w * 72, h * 72))
    for s in strony:
        b = io.BytesIO(); s.save(b, 'JPEG', quality=92); b.seek(0)
        c.drawImage(ImageReader(b), 0, 0, w * 72, h * 72); c.showPage()
    c.save()

for lang in ('PL', 'EN'):
    t = teksty(lang); strony = [tytulowa(lang), dedykacja(lang)]
    for n in range(3, 31):
        src = obraz(n)
        if n in W_DOL:
            dy = W_DOL[n]; nowy = src.copy()
            nowy.paste(src.crop((0, 0, 700, 700 - dy)), (0, dy))
            nowy.paste(src.crop((0, 0, 700, 4)).resize((700, dy)), (0, 0))
            src = nowy
        sq, ile, dol = chmurka(src, t[n], side=PH, **UKLAD.get(n, {}))
        print(lang, n, ile, 'lines, cloud bottom', int(dol))
        strony.append(na_papier(sq, n))
    im31, pt = dla_doroslych(lang); print(lang, 'p31 font', pt, 'pt'); strony += [im31, emocje(lang)]
    assert len(strony) == 32
    nazwa = 'Amelia_i_Lumi_PL' if lang == 'PL' else 'Amelia_and_Lumi_EN'
    pdf(f'{OUT}/{nazwa}_wnetrze.pdf', strony, 8.625, 8.75)
    cov = okladka(lang); pdf(f'{OUT}/{nazwa}_okladka.pdf', [cov], 17.325, 8.75)
    os.makedirs(f'{OUT}/podglad_{lang}', exist_ok=True)
    for i, s in enumerate(strony, 1): s.resize((600, 608), Image.LANCZOS).save(f'{OUT}/podglad_{lang}/str_{i:02d}.jpg', quality=88)
    cov.resize((1560, 788), Image.LANCZOS).save(f'{OUT}/podglad_{lang}/okladka.jpg', quality=90)
