'''
text will be def outside
 - tokenize
 - populate count matrix
 - generate for n length
'''
import random


def tokenize(text):
    words = text.split(" ")
    tokens = [item.lower() for item in words]
    return tokens


def train(tokens):
    vocab = list(sorted(set(tokens)))
    n = len(vocab)
    count = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(0, len(tokens) - 1):
        r = vocab.index(tokens[i])
        c = vocab.index(tokens[i + 1])
        count[r][c] += 1
    return count, vocab


def generate(count, vocab, size):

    if not vocab or size <= 0: 
            return ""

    base = vocab[random.randrange(0, len(vocab))]
    n = len(vocab)
    out = [base]
    for i in range(1, size):
        div = 0
        prob = 0
        for c in range(n):
            div += count[vocab.index(base)][c]

        if div == 0:
            base = vocab[random.randrange(0, len(vocab))]
            out.append(base)
            continue

        num = random.random()
        prob = 0
        for c in range(n):
            prob += count[vocab.index(base)][c] / div

            if prob > num:
                base = vocab[c]
                out.append(base)
                break
    return " ".join(out)