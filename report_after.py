import json
from urllib.request import urlopen

import polars as pl
from diskcache import Cache
from pydantic import BaseModel
from tenacity import retry, stop_after_attempt, wait_random_exponential

class Settings(BaseModel):
    top: int

cache = Cache(".cache")

@cache.memoize(expire=3600)
@retry(stop=stop_after_attempt(5), wait=wait_random_exponential(max=2))
def get_rate(currency):
    return json.load(urlopen(f"http://127.0.0.1:8123/{currency}"))

def read_orders():
    return (pl.scan_csv("orders.csv")
              .group_by("country", "currency")
              .agg(pl.col("amount").sum())
              .collect())

def main():
    settings = Settings.model_validate_json(open("settings.json").read())
    euros = {country: total * get_rate(cur) for country, cur, total in read_orders().iter_rows()}
    best = sorted(euros.items(), key=lambda x: -x[1])[:settings.top]
    for country, total in best:
        print(f"{country:12} {total:14,.0f} EUR")

main()
