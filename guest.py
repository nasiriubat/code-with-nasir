"""What can another computer do with an open Ollama? Only run this against your own machine.

usage: python guest.py 192.168.1.20
"""
import json
import sys
import urllib.request as u

HOST = f"http://{sys.argv[1]}:11434"
MODEL = "qwen3:4b"


def ask(path, data=None, method=None):
    body = json.dumps(data).encode() if data else None
    return u.urlopen(u.Request(HOST + path, body, method=method)).read()


for m in json.loads(ask("/api/tags"))["models"]:
    print("found:", m["name"])

answer = json.loads(ask("/api/generate", {
    "model": MODEL, "prompt": "Say hello in five words.", "think": False, "stream": False}))
print("answer:", answer["response"])

# only a copy that this script makes itself is deleted
ask("/api/copy", {"source": MODEL, "destination": "test-copy"})
ask("/api/delete", {"model": "test-copy"}, "DELETE")
print("deleted: test-copy")
