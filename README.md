# Free AI APIs: one script, four providers

The example from the Code with Nasir video. The same code asks Google, Groq, OpenRouter or a model on your own computer (Ollama).

```
pip install openai
```

Make a key on the provider's own page and set it outside the code:

```
export GEMINI_API_KEY="..."        # https://aistudio.google.com
export GROQ_API_KEY="..."          # https://console.groq.com
export OPENROUTER_API_KEY="..."    # https://openrouter.ai
```

Ask a question:

```
python3 ask.py google "What is a token?"
python3 ask.py groq "What is a token?"
python3 ask.py openrouter "What is a token?"
python3 ask.py ollama "What is a token?"
```

Model names and limits change. This was checked on 27 December 2026:

| Provider | Free limit | Official page |
|---|---|---|
| Google Gemini API | depends on the model, shown in your account | https://aistudio.google.com/docs/pricing |
| Groq | 100 requests and 200,000 tokens a day, 8,000 tokens a minute | https://console.groq.com/docs/rate-limits |
| OpenRouter | models ending in `:free`, 20 requests a minute, 50 a day | https://openrouter.ai/docs/api-reference/limits |
| Cloudflare Workers AI | 10,000 neurons a day | https://developers.cloudflare.com/workers-ai/platform/pricing/ |
| Cohere | 1,000 calls a month, testing only | https://docs.cohere.com/docs/rate-limits |

Never write a key into your code, and never commit one.
