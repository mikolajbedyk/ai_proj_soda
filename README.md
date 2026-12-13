# What Should I Drink? — Soda Pop Edition (Regułowy System Ekspercki)

Regułowy system ekspercki zrealizowany w ramach laboratorium ze Sztucznej Inteligencji (Politechnika Poznańska), oparty na diagramie decyzyjnym *„What should I drink? Soda Pop Edition”*.

## Autorzy

- *(Uzupełnij imię i nazwisko / numer indeksu)*

## Środowisko i wersje bibliotek

- **Język:** Python `3.14.6`
- **Silnik wnioskowania:** CLIPS poprzez bibliotekę `clipspy==1.0.6`
- **Interfejs graficzny:** `tkinter` (biblioteka standardowa Pythona)
- **Obsługa grafiki:** `pillow==13.0.0`
- **Budowanie pliku wykonywalnego:** `pyinstaller==6.22.3`

Pełna lista zależności znajduje się w pliku `requirements.txt`.

## Architektura projektu

Projekt zachowuje pełną separację trzech warstw systemu eksperckiego oraz zewnętrznych plików zasobowych:

- **`knowledge_base/soda_advisor.clp`** — baza wiedzy i reguły produkcji w CLIPS:
  - wszystkie decyzje przedmiotowe znajdują się wyłącznie w części warunkowej (LHS) reguł (brak `if-then-else`, brak pętli, brak `salience` i sztucznych faktów sterujących),
  - wnioski końcowe (`recommendation`) powstają dynamicznie w wyniku odpalania reguł produkcji (brak statycznej bazy napojów w `deffacts`),
  - dialog jest sterowany kontekstem zgromadzonych faktów przedmiotowych (`user-answer`).
- **`resources/texts.json`** — zewnętrzny plik zasobowy (poza bazą wiedzy i poza kodem GUI) zawierający treści pytań, opcji, nazw i opisów napojów oraz etykiety interfejsu w dwóch wersjach językowych (**PL / EN**), powiązane z bazą wiedzy przez czytelne identyfikatory symboliczne.
- **`app/engine.py`** — cienki wrapper łączący GUI z silnikiem `clipspy` (bez logiki i danych przedmiotowych).
- **`app/gui.py`** — warstwa interfejsu graficznego (Tkinter) z naturalnymi kontrolkami wyboru (przyciski opcji `Radiobutton` / `Checkbutton`), obsługą cofania kroków, restartu oraz przełączania języka PL/EN w locie.
- **`main.py`** — punkt uruchomieniowy aplikacji.
- **`tests/test_knowledge_base.py`** — automatyczne testy przechodzące wszystkie 29 ścieżek decyzyjnych oraz sprawdzające zgodność pliku `.clp` z wymaganiami.

## Uruchomienie ze źródeł

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

## Uruchomienie testów

```powershell
python tests/test_knowledge_base.py
```

## Plik wykonywalny (.exe)

Gotowy plik wykonywalny znajduje się w katalogu `dist/SodaPopExpertSystem.exe`.
Można go również zbudować samodzielnie poleceniem:

```powershell
pyinstaller --noconfirm --onefile --windowed --name SodaPopExpertSystem --add-data "knowledge_base;knowledge_base" --add-data "resources;resources" --collect-all clips main.py
```
