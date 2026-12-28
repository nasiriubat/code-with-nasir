# Your first AI agent

A small agent that sorts a messy folder, from the video. It runs on your own computer with a free model.
Tested with Ollama 0.40.26, the `ollama` Python package 0.6.5 and the model `qwen3:4b` on Linux.

## Set it up

1. Install Ollama: https://ollama.com/download
2. Get the model, about 2.5 GB: `ollama pull qwen3:4b`
3. Get the Python package: `pip install ollama`

## Run it

Start with the test files, not with your real folder.

    bash make_test_files.sh
    python agent.py Downloads "Sort the files in this folder into three subfolders: Invoices, Recipes and Travel. The names are misleading, so read each file first."

The agent asks before every move. Answer `y` or `n`.

## What keeps it safe

- It asks you before it moves a file.
- It can't read or move anything outside the folder you give it.
- It never replaces a file that already exists.

It is a learning example. It reads text files only, and a small model can still choose the wrong folder,
so read each question before you answer.

## Your turn

Add the `rename_file` tool from `rename.py`:

1. Paste the function into `agent.py`, above `TOOLS`.
2. Add the line `"rename_file": rename_file,` to `TOOLS`.
3. Ask: "Read each file in this folder and rename it, so the new name says what is in it. Keep .txt at the end."

`rename_file` doesn't ask first. Can you add that question yourself?
