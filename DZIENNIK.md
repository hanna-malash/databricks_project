# Dziennik pracy

Po każdej sesji zapisujemy wykonane zadania, obserwacje, problemy i następny krok.

## 2026-12-11

Uczestnik: Hanna Malash, zestaw 4.

Wpis uzupełniający dotychczasowe przygotowanie projektu i bieżące kontrole, sporządzony na podstawie historii commitów oraz wyników uruchomień w Databricks.

- Zrobiłam: przygotowaliśmy repozytorium z oficjalnego szablonu i wspólny PLAN.md dla zestawów 4 i 14, a w swojej gałęzi zestaw-4 skonfigurowałam notatnik, połączenie z GitHubem i wolumenem oraz dodałam OPIS_DANYCH.md w katalogu głównym.
- Dane: wczytałam w Spark pliki paragony.parquet (1 366 021 wierszy), paragony_franczyza.csv (454 270 wierszy) i produkty.csv (301 wierszy), sprawdziłam schematy oraz przykładowe rekordy.
- Odkryłam: w obu źródłach paragonów występuje wyłącznie status S, słownik nie ma powtórzonych SKU według oryginalnego zapisu, a T000 oznacza torbę z kategorii opakowania i nie został uznany za rekord testowy.
- Problem / pytanie: po rozwiązaniu problemu z uprawnieniami aplikacji Databricks do repozytorium pozostały do zbadania między innymi różnice zapisu SKU (np. p203), powtórzone pozycje w podglądzie oraz poprawność klucza paragonu; czyszczenie i obliczanie rankingu nie zostały jeszcze wykonane na zestawie 4.
- Następny krok: uzgodnić podział prac z kolegą, który zajmuje się czyszczeniem, oraz schemat wyniku tego etapu potrzebny do tworzenia koszyków i par; wyniki i kontrole każdego zestawu będą zapisywane oddzielnie.
