# Rejestr użycia AI

Każde użycie narzędzia AI (czat, asystent w Databricks, asystent w edytorze) zapisz jako osobny wpis. Wpis bez pola „Jak sprawdziłem”
się nie liczy. Wymagane: co najmniej 6 kompletnych wpisów, w tym co najmniej 2 z decyzją „zmienione” albo „odrzucone”.
Prompty kopiuj dosłownie. Na obronie możesz zostać poproszony o pokazanie rozmowy.

## Wpis 1 — 2026-12-01 (przykład formatu; zastąp własnym)
**Cel:** chciałem zamienić tekst z przecinkiem dziesiętnym na liczbę w Spark.
**Prompt:** „Jak w PySpark zamienić kolumnę tekstową z wartościami typu '1 234,50' na double?”
**Odpowiedź AI (skrót):** F.regexp_replace(F.regexp_replace("kol", " ", ""), ",", ".").cast("double").
**Jak sprawdziłem:** policzyłem, ile wartości po konwersji jest NULL (0 z 41 230); suma 20 wierszy zgadza się z sumą policzoną ręcznie.
**Decyzja:** przyjęte.
