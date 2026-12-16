# What Should I Drink? - Soda Pop Edition

System ekspercki w CLIPS zrealizowany na laboratoria ze Sztucznej Inteligencji (Politechnika Poznańska) na podstawie diagramu decyzyjnego "What should I drink? Soda Pop Edition".

## Autorzy

- Mikołaj Bedyk (164112)
- Paweł Cichecki (163953)

## Środowisko i biblioteki

- Python `3.14.6`
- `clipspy==1.0.6` (CLIPS)
- `tkinter` (biblioteka standardowa Pythona)
- `pyinstaller==6.22.3`

Zależności są zapisane w pliku `requirements.txt`.

## Struktura projektu

- `knowledge_base/soda_advisor.clp` - baza wiedzy w CLIPS (szablony faktów i reguły zadające pytania oraz wyznaczające rekomendacje)
- `resources/texts.json` - plik zasobowy z tekstami pytań, opcji, nazwami napojów i napisami interfejsu powiązanymi z symbolami z bazy wiedzy
- `app/engine.py` - obsługa środowiska CLIPS (`clipspy`), dodawanie faktów i odczyt wniosków
- `app/gui.py` - interfejs graficzny w Tkinterze (przyciski wyboru, cofanie kroków, restart)
- `app/paths.py` - rozwiązywanie ścieżek do plików zasobowych (dla uruchomienia ze źródeł i z `.exe`)
- `main.py` - uruchomienie aplikacji
- `dist/SodaPopExpertSystem.exe` - skompilowana wersja wykonywalna

## Uruchomienie ze źródeł

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

## Budowanie pliku wykonywalnego

```powershell
pyinstaller --noconfirm --onefile --windowed --name SodaPopExpertSystem --add-data "knowledge_base;knowledge_base" --add-data "resources;resources" --collect-all clips main.py
```
