# STAN PRAC — czytaj najpierw / WORK STATUS — read first
Ostatnia aktualizacja / last update: 17.12.2026 (uporządkowane według notatek z 08.12)

## Najnowsze / Latest (08.12.2026)
- Skrypt składa próbną książkę PL i EN: 32 strony + pełna okładka, z białymi chmurkami na tekst. / The script builds PL and EN proofs: 32 pages + full cover, white text clouds.
- Nowy tata: strona 8 (34 str.) zaakceptowana, strona 14 (34 str., dzień zoo) **czeka na ocenę**. / New Dad: page 8 approved, page 14 waiting.
- **Uwaga na numery:** „34 str.” to numeracja planowanej wersji 34-stronicowej. Skrypt składa na razie 32 strony: nowa 8 stoi na str. 6, a nowa 14 na str. 12. / "34 str." is the planned 34-page numbering; the script still builds 32 pages.

### Do decyzji autora / Author decisions
1. Strona 14 (dzień zoo): akceptacja. / Approve page 14.
2. Dłuższe teksty i 34 strony (ustalone 19.11): w `tekst/` jest nadal wersja na 32 strony. / Longer text and 34 pages: `tekst/` still holds the 32-page version.
3. Biedronki nie widać na str. 6. / Ladybug not visible on page 6.
4. Piżama ma różne wzory (8/26 i 27). / Pyjama pattern differs.
5. Lumi ma inne oczy na str. 5, 7 i 21. / Lumi's eyes differ on pages 5, 7, 21.

## Ilustracje, stan z 15.11 / Illustrations, as of 15.11
- Wszystkie strony z ilustracjami 3–30 i przód okładki mają ilustracje. / All illustrated pages 3–30 and the front cover have pictures.
- ZAAKCEPTOWANE wszystkie strony z ilustracjami 3–30 i przód okładki, także nowe wersje stron 8 i 26 z miejscem na tekst (15.11). / ALL illustrated pages 3–30 and the front cover are approved, including the new pages 8 and 26.
- Zasada: to samo miejsce = w 100% to samo tło (metoda WARSTW i twarze.py). / Rule: same place = 100% identical background.

## Lista stron / Page list (szczegóły: `strony/GOTOWE.md`)
| Strona | Jak powstała / How made | Źródło w MJ / MJ source |
|---|---|---|
| 3–7 | zwykłe obrazki / plain images | 3 = 4a1312f2/1, 7 = 2d8601d8/3 (reszta w Organize) |
| 8 | pomniejszona w edytorze, miejsce na tekst / shrunk for text space | 264cb94e-df21-420b-958a-6038f8dfe847/1 (stara: 61abad49/0) |
| 9–18 | zwykłe obrazki | GOTOWE.md |
| 19–24 | warstwy na planszy schodów | 44370eb9/0 + postacie (warstwy/s19–s24.json) |
| 25 | zwykły obrazek | 6c2cf30e/2 |
| 26 | nowa strona 8 + twarze (`warstwy/twarze.py s26.json`) | 264cb94e/1 + 61abad49/0 + c3cb5766/0 |
| 27 | warstwy, pokój ze strony 7 nocą | aa753681/0 + 47839ddb/1 |
| 28 | warstwy, podwórko ze strony 17 | b4633e1c/0 + postacie (s28.json) |
| 29 | warstwy, ogród ze strony 3 | 649eacce/0 + c935a72c/0 |
| 30 | warstwy, ten sam ogród wieczorem | 649eacce/0 + 8ec79ce1/2 + fe3196a4/0 |
| okładka (przód) | warstwy, ogród ze strony 3 | 649eacce/0 + 0a8fefbd/0 |

Folder MJ „KSIAZKA strony gotowe”: zaakceptowane strony + źródła warstw (plansze i postacie), w tym 264cb94e/1 i 61abad49/0 (dodane 15.11). Stare strony 19–21 (stare schody) trzeba stamtąd usunąć. / MJ folder holds approved pages and layer sources.

## Plansze (tła) / Plates
| Miejsce / Place | Plik | Job MJ | Strony / Pages |
|---|---|---|---|
| schody / stairs | `warstwy/zrodla/plansza_schody.png` | 44370eb9-9dcb-4097-9df3-b5a49e6f94a6/0 | 19–24 |
| podwórko / playground | `warstwy/zrodla/plansza_podworko.png` | b4633e1c-3a6b-4568-95ed-bb836275d3cf/0 | 28 (17) |
| ogród ze strony 3 / garden | `warstwy/zrodla/plansza_ogrod.png` | 649eacce-628e-4193-8f2d-026f76e316d4/0 | 29, 30 (wieczór), okładka |
| sypialnia ze strony 7 / bedroom | `warstwy/zrodla/plansza_sypialnia.png` | aa753681-839b-47b6-9d96-c472043cb4a9/0 | 27 (noc) |
| łóżko ze strony 8 / bed | `warstwy/zrodla/plansza_lozko.png` | 264cb94e-df21-420b-958a-6038f8dfe847/1 | 8, 26 |

## Skrypty / Scripts (w folderze `warstwy/`)
- `pip install --break-system-packages "rembg[cpu]" scipy`
- `python3 sklej.py sNN.json` — postacie na planszy. Klucze: `skala`, `x`, `y`, `cien`, `biale`, `wytnij` (prostokąt albo wielokąt), `usun_biale`, `wieczor`, `noc`, `blask`.
- `python3 twarze.py s26.json` — nowe twarze na planszy innej strony; sam dopasowuje skalę i położenie.
- Teraz pliki to podglądy ze zrzutów (700 px). Do druku: podmienić na pełną jakość z MJ i uruchomić skrypty jeszcze raz. / Previews from screenshots; rerun with full-quality files for print.

## Jak robić warstwy w Midjourney / How to make layers in MJ
- Postać na „plain flat solid white background, nothing else in the picture” (+ --no grass, ground, floor, shadow, wall, chair).
- Biblioteka (panel 248,41): rząd 1 y≈226: x 1148 = amelia_08_spokoj; rząd 2 y≈322: 957 leo_01, 1050 amelia_01_WZOR, 1148 lumi_01_WZOR. Kłódka zostawia załączniki po wysłaniu.
- Zrzut: job → najedź na (1100,690) → zoom [402,105,962,667] (okno 703 wys.) albo [430,106,934,610] (okno 647 wys.) z save_to_disk.
- Dodawanie do folderu: na stronie joba przycisk „Add to folder” → „KSIAZKA strony gotowe” (działa też przez JavaScript).
- Długi prompt: „type” zgłasza timeout, ale się wpisuje — odczekaj 30 s i sprawdź zrzutem.

## Następne kroki / Next steps
1. Decyzje autora z listy na górze. / Author decisions listed at the top.
2. Jeśli 34 strony: dopisać teksty w `tekst/` i przerobić `chmurki/zloz.py` z 32 na 34 strony (także grzbiet okładki). / If 34 pages: extend the text and update `zloz.py`, including the cover spine.
3. Druk: pobrać folder MJ „KSIAZKA strony gotowe” w pełnej jakości (robi użytkownik) i złożyć strony jeszcze raz; teraz obrazki mają ok. 80 DPI. / Print: download full quality and rebuild; images are about 80 DPI now.
4. Porządki w MJ: usunąć z tego folderu stare strony 19–21 (stare schody). / Remove old pages 19–21 from the MJ folder.
5. Sprawdzić wymiary, spad i grzbiet na stronie KDP. / Check KDP specs online.
6. Potem: tytuł, opis, słowa kluczowe i kategorie na KDP; kolorowanki. / Then: KDP listing, colouring books.
