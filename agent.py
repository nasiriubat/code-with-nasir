"""A small AI agent that tidies a folder."""
import sys
from pathlib import Path
from ollama import chat

FOLDER = Path(sys.argv[1]).resolve()


def inside(name: str) -> Path:
    path = (FOLDER / name).resolve()
    if FOLDER not in path.parents:
        raise ValueError("That is outside the folder.")
    return path


def list_files() -> str:
    """List the files that aren't sorted yet."""
    files = filter(Path.is_file, FOLDER.iterdir())
    names = sorted(f.name for f in files)
    return "\n".join(names) or "nothing left"


def read_file(name: str) -> str:
    """Read the start of a text file."""
    text = inside(name).read_text(errors="replace")
    return text[:300]


def move_file(name: str, folder: str) -> str:
    """Move a file into a subfolder."""
    source = inside(name)
    target = inside(folder) / source.name
    answer = input(f"Move {name} to {folder}? [y/n] ")
    if answer != "y":
        return "The user said no. Leave it there."
    if target.exists():
        return "That name is already taken there."
    target.parent.mkdir(exist_ok=True)
    source.rename(target)
    return f"moved {name} to {folder}"


TOOLS = {
    "list_files": list_files,
    "read_file": read_file,
    "move_file": move_file,
}
messages = [{"role": "user", "content": sys.argv[2]}]

for step in range(30):
    reply = chat("qwen3:4b", messages, think=False,
                 tools=TOOLS.values()).message
    messages.append(reply)
    if not reply.tool_calls:
        print(reply.content)
        break
    for call in reply.tool_calls:
        name = call.function.name
        arguments = call.function.arguments
        print(f"→ {name}", *arguments.values())
        try:
            result = TOOLS[name](**arguments)
        except Exception as error:
            result = f"Error: {error}"
        messages.append({"role": "tool",
                         "tool_name": name,
                         "content": result})
