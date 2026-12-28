# The task from the end of the video: add this function to main.py.
@app.delete("/expenses/{number}")
def remove_expense(number: int):
    if number < 0 or number >= len(expenses):
        raise HTTPException(status_code=404, detail="No such expense")
    return expenses.pop(number)
