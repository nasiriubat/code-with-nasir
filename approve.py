import sys
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.types import Command, interrupt
from app import START, END, State, StateGraph, check, write

def ask_me(state):
    answer = interrupt("Publish this? " + state["post"])
    if answer == "yes":
        return {"note": ""}
    return {"note": answer, "tries": 0}

def after_check(state):
    if state["note"] and state["tries"] < 5:
        return "write"
    return "ask_me"

def after_me(state):
    return "write" if state["note"] else END

graph = StateGraph(State)
graph.add_node("write", write)
graph.add_node("check", check)
graph.add_node("ask_me", ask_me)
graph.add_edge(START, "write")
graph.add_edge("write", "check")
graph.add_conditional_edges("check", after_check,
                            ["write", "ask_me"])
graph.add_conditional_edges("ask_me", after_me,
                            ["write", END])

with SqliteSaver.from_conn_string("memory.db") as memory:
    app = graph.compile(checkpointer=memory)
    job = {"configurable": {"thread_id": "cafe"}}
    if len(sys.argv) > 1:
        result = app.invoke(Command(resume=sys.argv[1]), job)
    else:
        result = app.invoke({"topic": "our cafe opens on Monday",
                             "post": "", "note": "", "tries": 0}, job)

if "__interrupt__" in result:
    print("PAUSED:", result["__interrupt__"][0].value)
else:
    print("PUBLISHED:", result["post"])
