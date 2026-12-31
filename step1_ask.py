import sys
from ai import chat

def answer(question):
    return chat([
        {"role": "system", "content": "You help customers of our bike shop. Answer in one short sentence."},
        {"role": "user", "content": question},
    ])["content"]

if __name__ == "__main__":
    print(answer(sys.argv[1]))
