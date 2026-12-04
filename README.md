# Projekt zaliczeniowy: Big Data dla ekonomistów

Repozytorium z kodem i wynikami projektu. **Dane nie trafiają do repozytorium**: leżą w wolumenie Databricks.

## Start (raz, ok. 30 minut)

1. **GitHub.** Na stronie szablonu kliknij **Use this template → Create a new repository**, nazwa np. `bigdata-projekt-<numer>_<temat>`, widoczność **Private**.
   (Jeśli dostałeś szablon jako zip: utwórz puste prywatne repozytorium i wgraj jego zawartość: Add file → Upload files albo `git push`.) Dodaj prowadzącego jako współpracownika (Settings → Collaborators).
2. **Paczka danych.** Rozpakuj swój zestaw `<numer>_<temat>.zip` (numer z listy prowadzącego) na swoim komputerze. `OPIS_DANYCH.md` skopiuj do repozytorium (główny folder).
   `decyzja_wzor.csv` i `punkty_kontrolne_wzor.json` to wzory plików wyników.
3. **Databricks Free Edition** (to samo konto co na zajęciach):
   - Catalog → `workspace` → `default` → Create → Volume, nazwa `projekt`.
   - W wolumenie: Upload to this volume → zaznacz **wszystkie pliki z folderu `dane/`** (dla tematu T06 także folder `zdarzenia/`: utwórz w wolumenie katalog `zdarzenia` i wgraj do niego pliki JSON).
   - Workspace → Create → Git folder → adres Twojego repozytorium z GitHuba (przy pierwszym razie Databricks poprosi o połączenie z kontem GitHub).
   - Otwórz `notatniki/projekt.ipynb` w Git folderze, wpisz numer zestawu (`INDEKS`), temat i ścieżkę wolumenu w komórce konfiguracji.
4. **Zapisuj pracę często**: w Git folderze przycisk z nazwą gałęzi → wpisz opis zmian → Commit & Push. Co najmniej raz na każdą sesję pracy.

Jeśli Git folder nie działa: File → Export → IPython Notebook, a plik wgraj do repozytorium przez GitHub (Add file → Upload files) z opisem zmian.

## Pliki do uzupełnienia

| plik | co zawiera | kiedy |
|---|---|---|
| `PLAN.md` | pytanie, hipotezy, plan analizy | przed analizą (K1) |
| `DZIENNIK.md` | krótkie wpisy po każdej sesji pracy | na bieżąco |
| `REJESTR_AI.md` | każde użycie AI: cel, prompt, odpowiedź, sprawdzenie, decyzja | na bieżąco |
| `notatniki/projekt.ipynb` | cała analiza w Spark SQL i PySpark | K1–K3 |
| `wyniki/punkty_kontrolne.json` | liczby kontrolne z Twoich danych | K1 |
| `wyniki/plan_zapytania.txt` | `EXPLAIN FORMATTED` najważniejszego zapytania | K2 |
| `wyniki/decyzja.csv` | decyzja w formacie z `decyzja_wzor.csv` | K3 |
| `wyniki/projekt_wykonany.html` | eksport wykonanego notatnika (File → Export → HTML) | K3 |
| `RAPORT.md` | raport dla zarządu: odpowiedź, dane, metoda, decyzja, ograniczenia | K3 |

Przed każdym kamieniem milowym uruchom `python sprawdz_repo.py` (w Codespaces repozytorium: Code → Codespaces → Create; albo na swoim komputerze).
