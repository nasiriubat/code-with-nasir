from fastapi import FastAPI, HTTPException

app = FastAPI()
prices = {"keyboard": 49, "mouse": 19, "monitor": 180}


@app.get("/price/{product}")
def price(product: str):
    if product not in prices:
        raise HTTPException(404, "no such product")
    return {"product": product, "price": prices[product]}
