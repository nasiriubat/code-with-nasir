from fastapi import FastAPI, HTTPException

app = FastAPI()

expenses = [
    {"name": "coffee", "price": 3.5},
    {"name": "bus ticket", "price": 2.8},
]


@app.get("/expenses")
def all_expenses():
    return expenses


@app.get("/expenses/{number}")
def one_expense(number: int):
    if number < 0 or number >= len(expenses):
        raise HTTPException(status_code=404, detail="No such expense")
    return expenses[number]
