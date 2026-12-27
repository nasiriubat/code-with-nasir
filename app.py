import os
import platform

from flask import Flask

app = Flask(__name__)
FILE = "/data/visits.txt"

@app.route("/")
def home():
    visits = 1
    if os.path.exists(FILE):
        visits = int(open(FILE).read()) + 1
    os.makedirs("/data", exist_ok=True)
    open(FILE, "w").write(str(visits))
    return f"Visit number {visits}, from Python {platform.python_version()}\n"

app.run(host="0.0.0.0", port=8000)
