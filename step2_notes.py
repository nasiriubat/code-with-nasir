import re, sys
from ai import chat

NOTES = open("notes.md").read().splitlines()
words = lambda text: {w[:5] for w in re.findall(r"[a-z0-9]{3,}", text.lower())}

def find(question, n=3):
    return sorted(NOTES, key=lambda line: -len(words(line) & words(question)))[:n]

def answer(question):
    return chat([
        {"role": "system", "content": "You help customers of our bike shop. Answer in one short sentence. "
         "Use only these notes. If they don't have the answer, say you don't know.\n" + "\n".join(find(question))},
        {"role": "user", "content": question},
    ])["content"]

if __name__ == "__main__":
    print(answer(sys.argv[1]))
