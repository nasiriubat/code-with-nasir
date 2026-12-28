# LangGraph for beginners

Code from the Code with Nasir video "LangGraph for Beginners". This branch was built by Claude.

A small AI agent that writes a post, checks its length, tries again if it's too long, and asks you before it publishes. Tested with langgraph 1.3.6, langgraph-checkpoint-sqlite 3.2.0, langchain-ollama 1.2.0 and Python 3.13. Nothing is really published: the last step only prints the text.

    python3 -m venv .venv
    source .venv/bin/activate
    pip install langgraph langgraph-checkpoint-sqlite langchain-ollama
    ollama pull gemma3:1b

- `app.py`: write, check, and go back if the post is too long. Run it with `python app.py`.
- `approve.py`: the same, but it stops and waits for you. The state is saved in `memory.db`, so you can answer later.

      python approve.py
      python approve.py "Mention free coffee"
      python approve.py yes

  Start again with `rm memory.db`.

An AI model gives a different text every time, so your posts and the number of tries will differ. With five tries used up, the post goes to you even if it is still too long.

## Your turn

Add a node called `translate` that puts the finished post into your own language. One possible answer:

```python
def translate(state):
    ask = f"Translate into Spanish. Only the translation: {state['post']}"
    return {"post": ai.invoke(ask).content.strip()}
```

A small model makes mistakes in many languages, so check the text or connect a bigger model. Add it with `graph.add_node("translate", translate)`, let `after_me` return `"translate"` instead of `END`, put `"translate"` in the list of that arrow, and finish with `graph.add_edge("translate", END)`. In `approve.py`, import `ai` from `app`.
