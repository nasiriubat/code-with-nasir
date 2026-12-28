# What is an API?

The two small programs from the Code with Nasir video "What is an API?".

| File | What it does |
|---|---|
| `ask.py` | Asks a real API (PyPI) for the newest version of a Python package |
| `main.py` | Your own API: ask for a product and get its price |

## Run it

```bash
pip install "fastapi[standard]" requests

python ask.py         # ask a real API
fastapi dev main.py   # start your own
```

Then open these in your browser:

- http://127.0.0.1:8000/price/keyboard gives the price and status code 200
- http://127.0.0.1:8000/price/laptop gives "no such product" and status code 404
- http://127.0.0.1:8000/docs lets you try every question with a click

## Your turn

1. Add a product to `prices` in `main.py` and ask for it.
2. Change `requests` in the address in `ask.py` to your favorite package and find its newest version.

Tested with Python 3.13, FastAPI 0.169.1 and requests 2.34.2 on 28 December 2026. The prices are made up.
