# Dziennik pracy

Po każdej sesji pracy dopisz wpis (3–6 zdań): co zrobiłeś, co odkryłeś, jaki problem napotkałeś, co dalej.
Nagłówek wpisu to data w formacie RRRR-MM-DD.

## 2026-12-11
Zrobiłem: Podczas zajęć pracowałem w Databricks nad przygotowaniem i czyszczeniem danych do projektu T04. Połączyłem dane z plików Parquet i CSV, ujednoliciłem typy kolumn, formaty dat oraz kody SKU. Przygotowałem widoki i funkcje do dalszej analizy danych.

Odkryłem: Dane obejmują 40 sklepów i 301 produktów. Po czyszczeniu uzyskałem 1 719 456 wierszy sprzedażowych oraz 466 719 paragonów. Wykryłem również powtarzające się SKU na paragonach: 58 070 nadmiarowych wystąpień, które mogłyby powodować dodatkowe kombinacje par podczas analizy.

Problem / pytanie: Eksport franczyzowy miał inny format danych niż plik Parquet, dlatego konieczna była normalizacja typów i kodów SKU. Sprawdziłem także poprawność statusów paragonów, dat, kluczy oraz zgodność produktów z katalogiem.

Następny krok: Zaktualizować notebook w repozytorium GitHub, uzupełnić dokumentację projektu i przekazać kod czyszczenia drugiej osobie z zespołu. Następnie przejść do analizy koszyków oraz obliczania Support i Lift.

