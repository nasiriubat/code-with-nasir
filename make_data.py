"""Makes orders.csv: two million example orders from an invented shop."""
import random
random.seed(7)
countries = {"Finland": "EUR", "Germany": "EUR", "Sweden": "SEK", "Norway": "NOK", "Denmark": "DKK",
             "Poland": "PLN", "Japan": "JPY", "India": "INR", "Brazil": "BRL", "Canada": "CAD",
             "Mexico": "MXN", "Turkey": "TRY", "Bangladesh": "BDT", "Switzerland": "CHF", "Australia": "AUD"}
names = list(countries)
with open("orders.csv", "w") as f:
    f.write("order_id,country,currency,amount\n")
    for i in range(2_000_000):
        c = names[int(random.random() ** 1.6 * len(names))]
        f.write(f"{i},{c},{countries[c]},{random.uniform(5, 300):.2f}\n")
