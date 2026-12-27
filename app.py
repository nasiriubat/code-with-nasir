import sys

todos = ["buy milk", "call mom"]

def show():
    for i, item in enumerate(todos, 1):
        print(i, item)

show()
