import os
import sys
from openai import OpenAI

PROVIDERS = {
    "google": ("https://generativelanguage.googleapis.com/v1beta/openai/",
               "GEMINI_API_KEY", "gemini-3.8-flash"),
    "groq": ("https://api.groq.com/openai/v1",
             "GROQ_API_KEY", "openai/gpt-oss-20b"),
    "openrouter": ("https://openrouter.ai/api/v1",
                   "OPENROUTER_API_KEY", "google/gemma-4-26b-a4b-it:free"),
    "ollama": ("http://localhost:11434/v1", None, "gemma4:e2b"),
}

name, question = sys.argv[1], sys.argv[2]
url, key_name, model = PROVIDERS[name]
key = os.environ[key_name] if key_name else "not-needed"

client = OpenAI(base_url=url, api_key=key)
answer = client.chat.completions.create(
    model=model, messages=[{"role": "user", "content": question}])
print(answer.choices[0].message.content)
print("tokens used:", answer.usage.total_tokens)
