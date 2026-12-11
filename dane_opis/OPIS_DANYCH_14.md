# T04. Co kupują razem? Piętnaście par do promocji łączonej

Zestaw danych nr **14**. Dane są wyłącznie Twoje: inni studenci mają inne liczby i inne problemy w danych. W komórce konfiguracji notatnika wpisz `INDEKS = "14"` i `TEMAT = "T04"`.

Związek z zajęciami: Z3 (złączenia), Z5 (broadcast join, rozmiar danych). Obowiązkowy element Spark: samozłączenie koszyków (eksplozja par), filtr wsparcia, lift; plan zapytania dla samozłączenia.

## Sytuacja
Sieć 40 sklepów (w tym 10 franczyzowych z osobnym eksportem) planuje w grudniu promocję łączoną „drugi produkt −30%” dla 15 par produktów. Dział kategorii zaproponował pary, które „najczęściej występują razem na paragonach”. Dyrektor handlowy podejrzewa, że to po prostu najpopularniejsze produkty.

## Pytanie
Które 15 par produktów jest najsilniej powiązanych (najwyższy lift przy wsparciu co najmniej 0,1% paragonów)?

## Zasady z opisu biznesowego
- koszyk = zbiór różnych produktów na paragonie (linie i ilości nie mają znaczenia)
- wsparcie pary = odsetek paragonów z oboma produktami; minimum 0,001
- lift(A,B) = wsparcie(A,B) / (wsparcie(A) × wsparcie(B))
- para nieuporządkowana: (A,B) = (B,A)

## Pliki
### dane/paragony.parquet
| kolumna | znaczenie |
|---|---|
| id_paragonu | paragon |
| sklep | sklep |
| data | data |
| sku | produkt |
| ilosc | sztuki |
| status | S = sprzedaż, A = anulowany |
| wartosc | wartość linii [zł] |

### dane/paragony_franczyza.csv
| kolumna | znaczenie |
|---|---|
| (jak wyżej) | eksport sklepów franczyzowych S31–S40 |

### dane/produkty.csv
| kolumna | znaczenie |
|---|---|
| sku | produkt |
| kategoria | kategoria |
| nazwa | nazwa |

Pliki CSV: separator `;`, przecinek dziesiętny, kodowanie UTF-8, pierwszy wiersz to nagłówek. Pliki JSON: jeden obiekt w wierszu (JSON Lines). Opis kolumn podaje znaczenie zamierzone; dane mogą od niego odbiegać — znalezienie i naprawienie tych różnic jest częścią zadania.

## Wynik decyzji
`wyniki/decyzja.csv`: sku_a; sku_b — 15 wierszy, od najsilniejszej pary. Wzór nagłówka: `decyzja_wzor.csv` (separator `;`, przecinek albo kropka dziesiętna).

## Punkty kontrolne (`wyniki/punkty_kontrolne.json`)
Wzór: `punkty_kontrolne_wzor.json`. Wpisz liczby policzone na Twoich danych po czyszczeniu.
- `liczba_paragonow_po_czyszczeniu`: prawdziwe paragony sprzedaży
- `sredni_rozmiar_koszyka`: średnia liczba różnych produktów na paragonie
- `liczba_par_ze_wsparciem_min`: liczba par o wsparciu ≥ 0,001
- `max_lift_par_ze_wsparciem_min`: największy lift wśród tych par

## Wymagane elementy raportu (poza wspólnymi z regulaminu)
- porównanie: 15 par najczęstszych vs 15 par o najwyższym lifcie (ile wspólnych, jakie produkty dominują)
- plan zapytania (EXPLAIN) samozłączenia i komentarz: ile wierszy powstaje po eksplozji par
- ocena stabilności: lift wybranych par osobno we wrześniu i październiku

## Druga dostawa danych (na obronie)
Na obronie dostaniesz nowy plik z danymi z kolejnych dni. Wgrasz go do wolumenu, uruchomisz swój notatnik bez przepisywania kodu i podasz nowe wartości punktów kontrolnych. Dlatego ścieżki, daty graniczne i nazwy plików trzymaj w jednej komórce konfiguracji na początku notatnika, a czyszczenie zapisz jako funkcje albo widoki, a nie jednorazowe poprawki.
