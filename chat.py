"""A very small AI app: a local model, plus any MCP server you give it.

python chat.py "question"                    the model alone
python chat.py "question" python server.py   the model with an MCP server
"""
import asyncio
import json
import sys
from contextlib import AsyncExitStack

import ollama
from mcp import Client, StdioServerParameters

MODEL = "qwen3:4b"


async def main(question, *server):
    messages = [{"role": "user", "content": question}]
    async with AsyncExitStack() as stack:
        client, tools = None, []
        if server:
            command = StdioServerParameters(command=server[0], args=list(server[1:]))
            client = await stack.enter_async_context(Client(command))
            for t in (await client.list_tools()).tools:
                print("tool found:", t.name)
                tools.append({"type": "function", "function": {
                    "name": t.name, "description": t.description, "parameters": t.input_schema}})
        while True:
            answer = ollama.chat(MODEL, messages, tools=tools).message
            if not answer.tool_calls:
                return print("AI:", answer.content.strip())
            messages.append(answer)
            for call in answer.tool_calls:
                args = dict(call.function.arguments)
                print("AI calls:", call.function.name, json.dumps(args))
                result = await client.call_tool(call.function.name, args)
                text = "\n".join(c.text for c in result.content)
                messages.append({"role": "tool", "content": text})


asyncio.run(main(*sys.argv[1:]))
