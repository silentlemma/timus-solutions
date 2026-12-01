"""Templates: seed, mode, a, b. Mode 1 generates a random forward-reference
templates with up to b generation steps per body. Mode 2 chains a levels
of ten references, ending in one letter, with b extra letters at the root.
Mode 3 reserves links 1->2->...->a->1 while retaining random bodies; each
body is capped at 1000 characters and ten references."""

import random
import string
import sys

REFS = 10
CHAIN = 10
LETTERS = string.ascii_letters + string.digits + ".,!? "


def template(rng, i, n, size):
    parts = []
    for _ in range(rng.randint(0, size)):
        r = rng.random()
        if r < 0.03 and i < n:
            parts.append("*%d" % rng.randint(i + 1, n))
        elif r < 0.08:
            parts.append("\n")
        else:
            parts.append(rng.choice(LETTERS))
    text = "".join(parts)
    while text.count("*") > REFS:
        text = text[text.index("*") + 2 :]
    return text


def cycle_link(text, target):
    """Reserve one complete reference without exceeding either template limit."""
    parts = []
    used = references = position = 0
    while position < len(text):
        token = text[position : position + 2] if text[position] == "*" else text[position]
        position += len(token)
        if token.startswith("*") and references == REFS - 1:
            continue
        if used + len(token) > 998:
            break
        parts.append(token)
        used += len(token)
        references += token.startswith("*")
    return "".join(parts) + "*%d" % target


def main():
    seed, mode, a, b = (int(x) for x in sys.argv[1:5])
    rng = random.Random(seed)
    if mode == 2:
        texts = ["*%d" % (k + 1) * CHAIN for k in range(1, a + 1)] + ["a"]
        texts[0] += "b" * b
    else:
        texts = [template(rng, i, a, b) for i in range(1, a + 1)]
        if mode == 3:
            texts = [cycle_link(text, (i + 1) % a + 1) for i, text in enumerate(texts)]
    lines = [str(len(texts))] + [t + "#" for t in texts]
    sys.stdout.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
