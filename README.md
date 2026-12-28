# dumbest-llms

I'm trying to actually understand how the core of LLMs work instead of just nodding along when someone says "attention is all you need."

So naturally, I'm starting from the very bottom. Welcome to **v1: the Bigram model** — officially the dumbest of them all.

## How it works (no neural nets, no GPUs, no dignity)

It's inside [`chap1.ipynb`](./chap1.ipynb). The whole brain of this "LLM" is:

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

## Roadmap (slowly getting less dumb)

- [x] **v1 — Bigram** (1-word memory, pure vibes and `random.random()`)
- [ ] **v2 — Trigram** (2-word memory, doubling the IQ to ~2)
- [ ] Whatever comes next as I keep poking at the guts of LLMs
