# dumbest-llms

I'm trying to actually understand how the core of LLMs work instead of just nodding along when someone says "attention is all you need."

So naturally, I'm starting from the very bottom. Welcome to **v1: the Bigram model** — officially the dumbest of them all.

## How it works (no neural nets, no GPUs, no dignity)

The original experiment lives inside [`scratpad/chap1.ipynb`](./scratpad/chap1.ipynb), and now there's a reusable helper in [`bigram.py`](./bigram.py) so other files can import this "dumbest-llm" directly. The whole brain of this "LLM" is:

1. Take a tiny paragraph about a cat, a dog, a bird, and a surprisingly busy neighborhood.
2. Split it into words and count how many times word B appears right after word A.
3. Put those counts in a 2D list (`count[row][col]`).
4. Start with a seed word (`"the"`).
5. Roll a random number (`random.random()`) and pick the next word based on those probabilities.
6. Repeat 10 times and pretend it's writing poetry.

That's it. It has a memory of **one single word**. It does not know what a sentence is. It does not know what a cat is. It barely knows where it is right now.

## Actual output

```
small
bird
the
wind
blew
through
the
bird
flew
over
```

Shakespeare is sweating.

## Usage (`bigram.py` helper)

`bigram.py` is set up as a tiny helper module you can import directly as your very own "dumbest-llm" (see [`test.py`](./test.py) for a full example):

```python
from bigram import tokenize, train, generate

text = "your tiny training text goes here"
tokens = tokenize(text)
matrix, vocab = train(tokens)

print(generate(matrix, vocab, 10))
```

Or run the demo script:

```bash
python test.py
```

## Roadmap (slowly getting less dumb)

- [x] **v1 — Bigram** (1-word memory, pure vibes and `random.random()`)
- [ ] **v2 — Trigram** (2-word memory, doubling the IQ to ~2)
- [ ] Whatever comes next as I keep poking at the guts of LLMs
