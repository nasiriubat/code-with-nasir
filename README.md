# What is MCP? Your first server

Code from the Code with Nasir video "What Is MCP? Build Your First Server in 9 Lines of Python"

- `server.py` is the MCP server. It has one tool, `get_tasks`, which reads `tasks.json`.
- `chat.py` is a very small AI app. It uses a model on your own computer and any MCP server you give it.

## Try it

1. Install [Ollama](https://ollama.com) and get the model (about 2.5 GB):

   ```
   ollama pull qwen3:4b
   ```

2. Install the Python packages (Python 3.10 or newer):

   ```
   pip install -r requirements.txt
   ```

3. Ask without the server, then with it:

   ```
   python chat.py "What do I have to do on Monday?"
   python chat.py "What do I have to do on Monday?" python server.py
   ```

4. Plug in a server that somebody else wrote:

   ```
   pip install mcp-server-time
   python chat.py "What time is it in Tokyo right now?" mcp-server-time
   ```

## Good to know

- The model words its answer differently each time, and on a computer without a graphics card it can take a minute or more.
- Every server you start runs with your permissions. Only use servers you trust.
- This small app runs every tool the model asks for. A real app should ask you first.
