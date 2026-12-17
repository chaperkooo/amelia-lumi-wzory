# Amelia i Lumi

Wszystko do książki „Amelia i Lumi” (Amazon KDP): wzory postaci, ilustracje, tekst i skrypty do składania.

*Everything for the picture book "Amelia and Lumi" (Amazon KDP): character references, illustrations, text and build scripts.*

**Zacznij od `prompty/STAN.md`** – tam jest, co gotowe i co dalej. / **Start with `prompty/STAN.md`.**

| Folder | Co w nim jest / Contents |
|---|---|
| `amelia/`, `lumi/`, `leo/` | Wzory postaci (główne mają „WZOR” w nazwie) / Character references |
| `razem/` | Wzory i sceny z Amelią i Lumi razem / Both characters together |
| `strony/` | `GOTOWE.md` (lista i status stron), podglądy w `gotowe/` i `podglad/`, poprawione w `naprawione/` / Page list and previews |
| `warstwy/` | Tła i postacie składane skryptem (`warstwy/README.md`) / Layered pages |
| `tekst/` | Tekst po polsku i angielsku / Polish and English text |
| `chmurki/` | Chmurki z tekstem i skład PDF / Text clouds and PDF build |
| `prompty/` | Stan prac, instrukcje projektu, prompty, notatki / Status, instructions, prompts, notes |

## Jak złożyć książkę / How to build the book

Po zmianie obrazków uruchom po kolei: `warstwy/sklej.py` → `strony/naprawy.py` → `chmurki/zloz.py`.

```bash
python3 chmurki/zloz.py <folder_wynikowy> [dedykacja.json]
```

Repozytorium jest publiczne: **nie wrzucaj tu PDF-ów ani dedykacji**. / The repo is public: keep PDFs and the dedication out.

Obrazki to podglądy, nie pliki do druku. / Images here are previews, not print files.
