import sys

todos = ["buy milk", "call mom", "learn git"]

def show():
    for i, item in enumerate(todos, 1):
        print(f"#{i}  {item.upper()}")

show()
