from ollama import chat

question = input("Ask your AI: ")
answer = chat("gemma4:e2b", think=False,
    messages=[{"role": "user", "content": question}])
print(answer.message.content)
