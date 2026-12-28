# FastAPI for beginners

Code from the video "FastAPI for beginners" on the YouTube channel Code with Nasir.
Built by Claude for Nasir's videos. Tested in December 2026 with Python 3.13 and FastAPI 0.169.

## Run it

```
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install "fastapi[standard]"
fastapi dev main.py
```

Open http://127.0.0.1:8000/docs and try every address there.

- `main.py`: the finished expense tracker
- `steps/1_hello.py`: the first version
- `steps/2_read.py`: reading the list
- `steps/4_delete.py`: the solution to the task at the end

The list lives in memory, so your changes are gone after a restart. There is no login. Don't put it online as it is.
