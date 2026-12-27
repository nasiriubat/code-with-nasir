# How AI coding agents really work

Code from the Code with Nasir video: a small coding agent in 40 lines of Python.

- `agent.py`: the agent
- `auth.py`, `test_auth.py`: a tiny project with one bug for it to fix

## Run it

1. Install [Ollama](https://ollama.com), then get the model (about 5 GB): `ollama pull qwen3`
2. `pip install ollama pytest`
3. `python agent.py "The login test is failing. Fix it."`

The agent edits files, so run it only in a test project. Tested with Qwen3 8B. Results vary from run to run, and smaller models are less reliable.
