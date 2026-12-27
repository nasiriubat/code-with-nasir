# Ollama for beginners

The two examples from the Code with Nasir video. Install Ollama from https://ollama.com first.

Get the model once (about 7 GB), then it works offline:

```
ollama run gemma4:e2b
```

An English teacher that corrects your sentences:

```
ollama create teacher
ollama run teacher
```

A five-line Python app that asks your own model:

```
pip install ollama
python3 app.py
```

Delete them again:

```
ollama rm teacher
ollama rm gemma4:e2b
```
