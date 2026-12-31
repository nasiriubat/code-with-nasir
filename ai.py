import json, urllib.request

def chat(messages, tools=None):
    body = {"model": "qwen3.5:2b", "messages": messages, "tools": tools or [],
            "stream": False, "think": False, "options": {"temperature": 0, "seed": 1}}
    req = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode())
    return json.load(urllib.request.urlopen(req))["message"]
