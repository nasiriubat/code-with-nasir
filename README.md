# Train a tiny AI from zero

The example from the Code with Nasir video "We Trained an AI From Zero". A small GPT learns to write by
guessing the next letter. It runs on a normal computer without a graphics card.

```
python -m venv .venv && source .venv/bin/activate      (Windows: .venv\Scripts\activate)
pip install -r requirements.txt
python train.py stories.txt
```

`stories.txt` can be any plain text file: a book, your notes, your own messages. More text is better,
aim for a few hundred thousand letters or more. The video used the TinyStories dataset
(https://huggingface.co/datasets/roneneldan/TinyStories, licence CDLA-Sharing-1.0).

It writes a sample after 0, 100, 300, 500 and every 1000 rounds, and saves the network in `network.pkl`.
The network can repeat parts of its text word for word, so don't share one that you trained on private messages.
