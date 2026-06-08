KURS_USD = 3.68
KURS_EUR = 4.24
KURS_GBP = 4.95
KURS_JPY = 0.034
KURS_CHF = 4.10
KURS_CNY = 0.57
KURS_AUD = 2.70
KURS_CAD = 2.90
try:
    kwota = float(input("Wpisz kwotę w PLN: "))
except ValueError:
    print('Wpisz tylko liczby')
    raise SystemExit(1)

wynik_usd = kwota / KURS_USD
wynik_eur = kwota / KURS_EUR
wynik_gbp = kwota / KURS_GBP
wynik_jpy = kwota / KURS_JPY
wynik_chf = kwota / KURS_CHF
wynik_cny = kwota / KURS_CNY
wynik_aud = kwota / KURS_AUD
wynik_cad = kwota / KURS_CAD

print("--- WYNIK ---")
print(f"{kwota} PLN to:")
print(f"{round(wynik_usd, 2)} USD")
print(f"{round(wynik_eur, 2)} EUR")
print(f"{round(wynik_gbp, 2)} GBP")
print(f"{round(wynik_jpy, 2)} JPY")
print(f"{round(wynik_chf, 2)} CHF")
print(f"{round(wynik_cny, 2)} CNY")
print(f"{round(wynik_aud, 2)} AUD")
print(f"{round(wynik_cad, 2)} CAD")
