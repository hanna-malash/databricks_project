# Plan analizy T04

Zestawy danych: 4 i 14.

Plan jest wspólny dla obu zestawów. Każdy zestaw analizujemy
oddzielnie, stosując te same definicje, hipotezy i metody.
Nie łączymy danych uczestników. Problemy jakości danych,
wyniki oraz weryfikację hipotez dokumentujemy osobno.

## Pytanie biznesowe własnymi słowami

Sieć sklepów chce wybrać 15 par produktów do promocji
„drugi produkt -30%”. Sprawdzimy, które produkty występują
razem częściej, niż wynikałoby to z ich indywidualnej
popularności.

Wybierzemy pary o najwyższym lifcie, obecne na co najmniej
0,1% prawidłowych paragonów sprzedaży. Porównamy ten wybór
z rankingiem opartym wyłącznie na częstości wspólnych zakupów.

## Hipotezy

- H1: Nie więcej niż 7 par będzie wspólnych dla rankingu
  15 najczęstszych par i rankingu 15 par o najwyższym lifcie
  przy wsparciu co najmniej 0,001.
  Weryfikacja: policzymy rozmiar przecięcia zbiorów par.

- H2: Co najmniej 8 z 15 par wybranych dla całego okresu
  będzie miało lift większy od 1 zarówno we wrześniu,
  jak i w październiku.
  Weryfikacja: dla tych samych 15 par obliczymy lift miesięczny.
  Jeśli oba produkty występują w miesiącu, ale nie występują
  razem, lift wynosi 0. Jeśli któryś produkt nie występuje,
  lift jest nieokreślony. Taka para nie spełnia kryterium H2,
  a brak możliwości obliczenia oznaczymy osobno.

- H3: Ranking najczęstszych par będzie silniej zdominowany
  przez najpopularniejsze produkty niż ranking według liftu.
  Weryfikacja: wybierzemy 10 produktów o najwyższym wsparciu.
  W obu rankingach policzymy pary zawierające przynajmniej
  jeden z tych produktów. H3 uznamy za spełnioną, jeśli
  liczba takich par będzie większa w rankingu najczęstszych.
  Przy remisie wsparcia produktów zastosujemy kolejność SKU.

Progi w hipotezach są naszymi kryteriami ustalonymi przed
analizą, a nie wymaganiami z opisu zadania. Każdą hipotezę
zweryfikujemy oddzielnie dla zestawu 4 i zestawu 14.

## Co może być nie tak z danymi

Sprawdzimy:
- zgodność schematów danych własnych i franczyzowych;
- formaty dat i liczb oraz wartości NULL powstałe po konwersji;
- brakujące wartości w kluczowych kolumnach;
- spacje i różnice wielkości liter w SKU;
- unikalność SKU w słowniku produktów;
- produkty sprzedażowe bez dopasowania do słownika;
- powtarzające się identyfikatory paragonów między sklepami
  i datami;
- powtórzone linie oraz wielokrotne wystąpienia SKU w koszyku;
- statusy sprzedaży i anulowania oraz ewentualne inne statusy.

Porównamy dopasowanie SKU przed normalizacją i po niej.
Normalizację zastosujemy po sprawdzeniu, czy nie łączy różnych
prawidłowych kodów. Rekordy testowe lub błędne wykluczymy
wyłącznie na podstawie uzasadnionej reguły.

## Plan w Spark

1. Wczytamy pliki Parquet i CSV oraz sprawdzimy ich schematy.
2. Przygotujemy udokumentowane reguły czyszczenia i połączymy
   dane własne i franczyzowe po ujednoliceniu schematów.
3. Ustalimy klucz jednoznacznie identyfikujący paragon.
4. Utworzymy koszyki jako zbiory różnych SKU na prawidłowych
   paragonach sprzedaży. Ilości i powtórzenia SKU nie będą
   zwiększały liczności produktu w koszyku.
5. Policzmy liczbę koszyków oraz wsparcie produktów.
   Koszyki z jednym produktem również uwzględnimy w mianowniku.
6. Wykonamy samozłączenie produktów w obrębie koszyka
   z warunkiem sku_a < sku_b.
7. Policzymy liczbę koszyków z każdą parą, wsparcie i lift.
   Warunek wsparcia >= 0,001 sprawdzimy bez zaokrąglania.
8. Liczbę koszyków i liczności par zweryfikujemy niezależnie
   w Spark SQL i PySpark DataFrame.
9. Porównamy rankingi i sprawdzimy lift miesięczny wybranych par.
10. Zapiszemy EXPLAIN FORMATTED samozłączenia oraz liczbę
    wierszy powstałych podczas tworzenia par.
    Możliwość broadcast join słownika ocenimy po sprawdzeniu
    jego rozmiaru.

Ścieżki, nazwy plików i granice dat pozostaną w konfiguracji.
Czyszczenie zapiszemy jako funkcje lub widoki, aby można było
przetworzyć drugą dostawę danych.

## Jak przełożymy wynik na decyzję

Dla każdego zestawu wybierzemy osobno 15 par o najwyższym
lifcie przy wsparciu >= 0,001.

Kolejność: lift malejąco, wsparcie malejąco, następnie
sku_a i sku_b rosnąco.

Wynik każdego zestawu zapiszemy w jego gałęzi w pliku
wyniki/decyzja.csv z kolumnami sku_a;sku_b.
Porównamy go z wyborem 15 najczęstszych par.

Lift opisuje współwystępowanie produktów. Sam nie dowodzi,
że promocja zwiększy sprzedaż lub zysk.