"""Train a tiny GPT from zero, letter by letter, on any text file. No graphics card needed.

    python train.py stories.txt            4000 rounds, about two hours on 4 processor cores
    python train.py my_text.txt 1000       fewer rounds, faster but less fluent
"""
import collections
import pickle
import sys
import time

import jax
import jax.numpy as jnp
import numpy as np
import optax

WIDTH, HEADS, LAYERS = 192, 6, 4    # the size of the network
CONTEXT, BATCH = 160, 24            # letters it can see, pieces of text per round

# --- 1. the text: every character becomes a number -------------------------------------
path = sys.argv[1]
rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
text = open(path, encoding="utf8", errors="ignore").read()
letters = [c for c, _ in collections.Counter(text).most_common(75)]
number = {c: i for i, c in enumerate(letters)}
data = np.array([number[c] for c in text if c in number], dtype=np.uint8)
if len(data) < 20 * CONTEXT:
    sys.exit("This text is too short. Try at least a few pages, and better a whole book.")
split = max(CONTEXT + 2, len(data) // 100)
test, train = data[-split:], data[:-split]
print(f"{len(data):,} letters, {len(letters)} different ones")


# --- 2. the network: a box of random numbers -------------------------------------------
def new_network(key):
    keys = iter(jax.random.split(key, 100))
    rand = lambda *shape, scale=0.02: jax.random.normal(next(keys), shape) * scale
    out = 0.02 / (2 * LAYERS) ** 0.5
    return {
        "letter": rand(len(letters), WIDTH),
        "place": rand(CONTEXT, WIDTH),
        "blocks": [{"qkv": rand(WIDTH, 3 * WIDTH), "mix": rand(WIDTH, WIDTH, scale=out),
                    "up": rand(WIDTH, 4 * WIDTH), "down": rand(4 * WIDTH, WIDTH, scale=out),
                    "norm1": jnp.ones(WIDTH), "norm2": jnp.ones(WIDTH)} for _ in range(LAYERS)],
        "norm": jnp.ones(WIDTH),
        "out": rand(WIDTH, len(letters)),
    }


def norm(x, gain):
    return x / jnp.sqrt((x * x).mean(-1, keepdims=True) + 1e-6) * gain


def network(p, x):
    """For every position in the text: a score for each possible next letter."""
    n, t = x.shape
    h = p["letter"][x] + p["place"][:t]
    past = jnp.tril(jnp.ones((t, t), bool))              # a letter may only look back
    for b in p["blocks"]:
        parts = jnp.split(norm(h, b["norm1"]) @ b["qkv"], 3, -1)
        q, k, v = (y.reshape(n, t, HEADS, -1).transpose(0, 2, 1, 3) for y in parts)
        look = (q @ k.transpose(0, 1, 3, 2)) / q.shape[-1] ** 0.5
        look = jax.nn.softmax(jnp.where(past, look, -1e9), -1)
        h = h + (look @ v).transpose(0, 2, 1, 3).reshape(n, t, WIDTH) @ b["mix"]
        h = h + jax.nn.gelu(norm(h, b["norm2"]) @ b["up"]) @ b["down"]
    return norm(h, p["norm"]) @ p["out"]


# --- 3. guess, check, nudge ------------------------------------------------------------
def mistakes(p, x, y):
    return optax.softmax_cross_entropy_with_integer_labels(network(p, x), y).mean()


speed = optax.warmup_cosine_decay_schedule(0, 2e-3, min(200, rounds // 4), rounds, 1e-4)
optimizer = optax.chain(optax.clip_by_global_norm(1.0), optax.adamw(speed, weight_decay=0.01))


@jax.jit
def one_round(p, state, x, y):
    loss, direction = jax.value_and_grad(mistakes)(p, x, y)
    step, state = optimizer.update(direction, state, p)
    return optax.apply_updates(p, step), state, loss


dice = np.random.default_rng(1)


def pieces(source):
    start = dice.integers(0, len(source) - CONTEXT - 1, BATCH)
    x = np.stack([source[i:i + CONTEXT] for i in start]).astype(np.int32)
    y = np.stack([source[i + 1:i + CONTEXT + 1] for i in start]).astype(np.int32)
    return x, y


# --- 4. let it write -------------------------------------------------------------------
scores = jax.jit(lambda p, x, i: network(p, x)[0, i])


def write(p, start, length=300, freedom=0.7):
    ids = [number[c] for c in start if c in number]
    for _ in range(length):
        seen = ids[-CONTEXT:]
        x = np.zeros((1, CONTEXT), np.int32)
        x[0, :len(seen)] = seen
        s = np.asarray(scores(p, x, len(seen) - 1)) / freedom
        chance = np.exp(s - s.max())
        ids.append(int(dice.choice(len(letters), p=chance / chance.sum())))
    return "".join(letters[i] for i in ids)


p = new_network(jax.random.PRNGKey(7))
state = optimizer.init(p)
print(f"{sum(x.size for x in jax.tree.leaves(p)):,} numbers in the network, all random")
start, began = text[:16], time.time()
for i in range(rounds + 1):
    if i in (0, 100, 300, 500) or i % 1000 == 0 or i == rounds:
        loss = float(mistakes(p, *pieces(test)))
        print(f"\n--- round {i}, {(time.time() - began) / 60:.0f} min, mistakes {loss:.2f}")
        print(write(p, start), flush=True)
        with open("network.pkl", "wb") as f:
            pickle.dump((jax.tree.map(np.asarray, p), letters), f)
    if i < rounds:
        p, state, _ = one_round(p, state, *pieces(train))
