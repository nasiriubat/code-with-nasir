import csv, json
from urllib.request import urlopen

def get_rate(currency):
    return json.load(urlopen(f"http://127.0.0.1:8123/{currency}"))

def read_orders():
    totals = {}
    with open("orders.csv") as f:
        for row in csv.DictReader(f):
            key = (row["country"], row["currency"])
            totals[key] = totals.get(key, 0) + float(row["amount"])
    return totals

def main():
    settings = json.load(open("settings.json"))
    totals = read_orders()
    euros = {country: total * get_rate(cur) for (country, cur), total in totals.items()}
    best = sorted(euros.items(), key=lambda x: -x[1])[:settings["top"]]
    for country, total in best:
        print(f"{country:12} {total:14,.0f} EUR")

main()
