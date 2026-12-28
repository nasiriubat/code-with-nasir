from typing import TypedDict
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, START, END

ai = ChatOllama(model="gemma3:1b")

class State(TypedDict):
    topic: str
    post: str
    note: str
    tries: int

def write(state):
    ask = "Write one short post about: "
    ask += state["topic"] + ". No emojis."
    if state["note"]:
        ask = "Rewrite this in one sentence. "
        ask += state["note"] + ": " + state["post"]
    post = ai.invoke(ask).content.strip()
    print("write:", post)
    return {"post": post, "tries": state["tries"] + 1}

def check(state):
    n = len(state["post"])
    note = "" if n <= 80 else "Make it much shorter"
    print("check:", n, "characters", note)
    return {"note": note}

def route(state):
    if state["note"] and state["tries"] < 5:
        return "write"
    return END

graph = StateGraph(State)
graph.add_node("write", write)
graph.add_node("check", check)
graph.add_edge(START, "write")
graph.add_edge("write", "check")
graph.add_conditional_edges("check", route,
                            ["write", END])
app = graph.compile()

if __name__ == "__main__":
    app.invoke({"topic": "our cafe opens on Monday",
                "post": "", "note": "", "tries": 0})
