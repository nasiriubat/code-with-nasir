import subprocess, sys
from pathlib import Path
from ollama import chat

def read_file(path: str) -> str:
    """Read a file, such as one named in the test output."""
    return Path(path).read_text()

def edit_file(path: str, old: str, new: str) -> str:
    """Replace old text in a file. Read the file first."""
    text = Path(path).read_text()
    if text.count(old) != 1:
        return "error: old text must appear exactly once"
    Path(path).write_text(text.replace(old, new))
    return "saved"

def run_tests() -> str:
    """Run all the tests. Do this first, and after every edit."""
    cmd = [sys.executable, "-B", "-m", "pytest", "-q"]
    done = subprocess.run(cmd, capture_output=True, text=True)
    return done.stdout[-2000:]

tools = {f.__name__: f for f in (read_file, edit_file, run_tests)}
messages = [{"role": "user", "content": sys.argv[1]}]

while True:
    reply = chat("qwen3", messages, tools=[*tools.values()]).message
    messages.append(reply)
    if not reply.tool_calls:
        break
    for call in reply.tool_calls:
        name, args = call.function.name, call.function.arguments
        print(">", name, args)
        try:
            result = tools[name](**args)
        except Exception as e:
            result = f"error: {e}"
        messages.append({"role": "tool", "tool_name": name,
                         "content": result})
print(reply.content)
