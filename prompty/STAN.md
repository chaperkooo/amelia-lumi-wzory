# STAN PRAC — czytaj najpierw / WORK STATUS — read first
Ostatnia aktualizacja / last update: 18.12.2026 (stan z 08.12 uzupełniony i zapisany na GitHubie / state of 08.12, now saved on GitHub)

## Gdzie jesteśmy / Where we are
- Strona 8 z nowym tatą (w książce 34 str. to str. 8; w numeracji 32-stronicowej str. 6) — ZAAKCEPTOWANA (08.12). Job 789db4bb-ebcc-480c-ba84-2b43439f4410/1; `warstwy/s08.json`, `warstwy/poprawki_s08.py`, `warstwy/strona_08n_warstwy.png`. Ten tata jest wzorem dla innych stron. / Page 8 with the new Dad APPROVED (08.12); he is the reference for other pages.
- Strona 14 (dzień zoo, w książce str. 12) z tym samym tatą — CZEKA na ocenę. Job 0383a3a5-8c35-4ff1-a79e-5ae1f09ca20a/1; `warstwy/s14.json`, `warstwy/poprawki_s14.py`. Po akceptacji: joby 0383a3a5/1 i 5c51fe72/1 do folderu MJ „KSIAZKA strony gotowe”, status w `strony/GOTOWE.md`. / Page 14 (zoo day) with the same Dad waiting for review.
- Cała książka z BIAŁYMI chmurkami na tekst złożona (tekst v2, 32 str. + okładka, PL i EN); PDF-y próbne poszły do użytkownika w rozmowie. Skrypt: `chmurki/zloz.py` (commit 77c81e9). Kolejność przy zmianach: `warstwy/sklej.py` → `strony/naprawy.py` → `chmurki/zloz.py`. / Whole book built with white text clouds; proof PDFs were sent in chat.
- PDF-ów i dedykacji nie ma w repo (repo jest publiczne). Dedykację trzeba podać skryptowi jako plik JSON; jej treść jest w PDF, str. 2. / PDFs and the dedication are not in the public repo.
- Wszystkie strony z ilustracjami 3–30 i przód okładki są ZAAKCEPTOWANE (numeracja 32-stronicowa). / All illustrated pages 3–30 and the front cover are approved (32-page numbering).
- Zasada: to samo miejsce = w 100% to samo tło (metoda WARSTW i twarze.py). / Rule: same place = 100% identical background.

## Otwarte sprawy / Open points
- Biedronki nie widać na str. 6. / The ladybug is not visible on page 6.
- Różne wzory piżamy (str. 8/26 i 27). / Pyjama patterns differ (pages 8/26 and 27).
- Inne oczy Lumi na str. 5, 7, 21. / Lumi's eyes differ on pages 5, 7, 21.
- Fioletowy kolor obejmuje też myśli Amelii (miał być tylko dla Lumi). / Violet text also covers Amelia's thoughts.
- Tekst na tylnej okładce to tylko propozycja. / Back-cover text is only a proposal.
- Na podglądach stron 14 i 17 (dawne 12 i 15) widać strzałkę myszki; zniknie po podmianie na pełną jakość. / Mouse cursor visible on those previews.
- Do druku potrzebne obrazki w pełnej jakości (teraz ok. 80 DPI). / Print needs full-quality images (now about 80 DPI).

## UWAGA: czego NIE ma na GitHubie / NOT on GitHub
- Zmiany z 19.11: folder `ksiazka/` (`sklad.py`, `ksiazka.json`), tekst v3 (34 str., rozwinięty), nowe str. 7 (guzik), 18 (klasa), 22, 23 (schody), ostrzejsza 27, zamienione 28 i 29, autor Tomasz Zakrzewski, dedykacja nr 2. Kopia: archiwum .tar.gz w rozmowie „Uwagi do stron książki” — poprosić użytkownika o załączenie, wtedy dodać do repo (bez dedykacji, repo jest publiczne). Stara wersja tekstu v2 jest w `tekst/`. / The 19.11 changes live only in a .tar.gz in the chat "Uwagi do stron książki"; ask the user to attach it, then add to the repo (without the dedication).
- Numeracja plików źródłowych jest stara (np. `strona_20_warstwy.png` = str. 22 w książce 34-stronicowej); mapa stron → plików była w `ksiazka/ksiazka.json`. / Source file numbering is the old one.

## Lista stron / Page list (numeracja 32-stronicowa; szczegóły: `strony/GOTOWE.md`)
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
| 8 (34 str.) | warstwy: ogród + Amelia + nowy tata | 649eacce/0 + b17a04c7/2 + 789db4bb/1 (s08.json) |
| 14 (34 str.) | warstwy: str. 12 bez starego taty + nowy tata | 5c51fe72/1 + 0383a3a5/1 (s14.json) |

Folder MJ „KSIAZKA strony gotowe”: zaakceptowane strony + źródła warstw (plansze i postacie). Stare strony 19–21 usunięte, plansze dodane (19.11). / MJ folder holds approved pages and layer sources.

## Plansze (tła) / Plates
| Miejsce / Place | Plik | Job MJ | Strony / Pages |
|---|---|---|---|
| schody / stairs | `warstwy/zrodla/plansza_schody.png` | 44370eb9-9dcb-4097-9df3-b5a49e6f94a6/0 | 19–24 |
| podwórko / playground | `warstwy/zrodla/plansza_podworko.png` | b4633e1c-3a6b-4568-95ed-bb836275d3cf/0 | 28 (17) |
| ogród ze strony 3 / garden | `warstwy/zrodla/plansza_ogrod.png` | 649eacce-628e-4193-8f2d-026f76e316d4/0 | 29, 30 (wieczór), okładka, 8 (34 str.) |
| sypialnia ze strony 7 / bedroom | `warstwy/zrodla/plansza_sypialnia.png` | aa753681-839b-47b6-9d96-c472043cb4a9/0 | 27 (noc) |
| łóżko ze strony 8 / bed | `warstwy/zrodla/plansza_lozko.png` | 264cb94e-df21-420b-958a-6038f8dfe847/1 | 8, 26 |

## Skrypty / Scripts (w folderze `warstwy/`)
- `pip install --break-system-packages "rembg[cpu]" scipy`
- `python3 sklej.py sNN.json` — postacie na planszy. Klucze: `skala`, `x`, `y`, `cien`, `biale`, `wytnij` (prostokąt albo wielokąt), `usun_biale`, `wieczor`, `noc`, `blask`.
- `python3 twarze.py s26.json` — nowe twarze na planszy innej strony; sam dopasowuje skalę i położenie.
- `poprawki_s08.py`, `poprawki_s14.py` — poprawki taty skryptem (kołnierz, klocek, oczy, guzik, gwiazdka); `*_oryg.png` w `zrodla/` to oryginały. Do druku przeskalować współrzędne do pełnej jakości. / Dad fixes by script; rescale for print.
- Teraz pliki to podglądy ze zrzutów (700 px). Do druku: podmienić na pełną jakość z MJ i uruchomić skrypty jeszcze raz. / Previews from screenshots; rerun with full-quality files for print.

## Jak robić warstwy w Midjourney / How to make layers in MJ
- Postać na „plain flat solid white background, nothing else in the picture” (+ --no grass, ground, floor, shadow, wall, chair).
- Dorośli: wzory Amelii i Leo w „Style reference”, w opisie „grown-up man … smaller head, small simple eyes”, --no boy, teenager. Quick Edit zachowuje postać przy zmianie ubrania i pozy. / Adults: Amelia and Leo as style references; Quick Edit keeps the character.
- Biblioteka (panel 248,41): rząd 2 y≈322: 1052 leo_01, 1148 amelia_01_WZOR, 1243 lumi (08.12; kolejność się zmienia — wybieraj po wyglądzie). Kłódka zostawia załączniki po wysłaniu.
- Zrzut: job → najedź na (1100,690) → zoom [402,105,962,667] (okno 703 wys.) albo [430,106,934,610] (okno 647 wys.) z save_to_disk.
- Dodawanie do folderu: na stronie joba przycisk „Add to folder” → „KSIAZKA strony gotowe”.
- Długi prompt: „type” może zgłosić timeout, ale się wpisuje — odczekaj i sprawdź zrzutem.

## Następne kroki / Next steps
1. Ocena strony 14 z nowym tatą (po akceptacji: joby do folderu MJ, wpis w GOTOWE.md). / Review page 14.
2. Użytkownik załącza archiwum z 19.11 (`ksiazka/`, tekst v3, nowe strony) → dodać do repo i przebudować PDF-y. / User attaches the 19.11 archive; add it to the repo and rebuild the PDFs.
3. Otwarte sprawy z listy wyżej (biedronka, piżama, oczy Lumi, kolor myśli, tył okładki). / Open points above.
4. Wymiary KDP (sprawdzone 15.11): strona ze spadem 8,625 × 8,75 cala; okładka 17,33 × 8,75 cala, grzbiet 0,080 cala (34 str., premium color). Poniżej 79 stron bez tekstu na grzbiecie. Przed składaniem sprawdzić jeszcze raz na stronie KDP. / KDP sizes (checked 15.11); verify again before building.
5. Druk: pobrać folder „KSIAZKA strony gotowe” w pełnej jakości (robi użytkownik) i złożyć strony z warstw jeszcze raz. / Download full quality and rebuild layered pages.
6. Potem: tytuł, opis, słowa kluczowe i kategorie na KDP; kolorowanki. / Then: KDP listing, colouring books.
