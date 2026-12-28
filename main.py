from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

expenses = [
    {"name": "coffee", "price": 3.5},
    {"name": "bus ticket", "price": 2.8},
]


class Expense(BaseModel):
    name: str
    price: float


@app.get("/expenses")
def all_expenses():
    return expenses


@app.get("/expenses/{number}")
def one_expense(number: int):
    if number < 0 or number >= len(expenses):
        raise HTTPException(status_code=404, detail="No such expense")
    return expenses[number]


@app.post("/expenses", status_code=201)
def add_expense(expense: Expense):
    expenses.append(expense.model_dump())
    return expenses[-1]


@app.get("/total")
def total():
    return {"total": sum(e["price"] for e in expenses)}
