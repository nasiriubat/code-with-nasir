# AI roadmap for developers

The five steps from the Code with Nasir video, as small Python files. Claude (AI) built this example for Nasir. The bike shop is made up.

- `ai.py`: one function that talks to the model
- `step1_ask.py`: call a model from your own code
- `step2_notes.py`: give it your own data (a very simple form of RAG, it picks lines by matching words)
- `step3_tools.py`: let it look something up, in a loop
- `step4_test.py`: ten questions with known answers
- `notes.md`: the rules of the shop

Step five is putting it online: set a spending limit, keep your key on the server, and don't let the model do anything you can't undo.

## Try it

You need Python 3 and [Ollama](https://ollama.com). No packages to install, and it runs on your own computer.

```bash
ollama pull qwen3.5:2b
python step1_ask.py "Are you open on Monday?"
python step2_notes.py "Are you open on Monday?"
python step3_tools.py "Where is my order 1042?"
python step4_test.py
```

We got 1 of 10 without the notes and 8 of 10 with them. Your numbers can differ a little. Then we changed the first line of `notes.md` to this, and got 9 of 10:

> Returns: you can return anything you bought, also lights and helmets, within 45 days. You need the receipt.

The test only looks for one word or number in each answer. So read the answers too.
