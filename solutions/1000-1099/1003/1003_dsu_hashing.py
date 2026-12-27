import sys

END_OF_INPUT = -1
INPUT_BUFFER_BYTES = 4096
SPACE = ord(" ")
ZERO = ord("0")
NINE = ord("9")
MINUS = ord("-")
ODD_INITIAL = ord("o")


def find(parent, parity, x):
    """Root of x and the parity between x and the root, with path compression."""
    path = []
    while parent[x] != x:
        path.append(x)
        x = parent[x]
    root, acc = x, 0
    for node in reversed(path):
        acc ^= parity[node]
        parity[node] = acc
        parent[node] = root
    return root, (parity[path[0]] if path else 0)


def solve(questions):
    parent, parity, ids = [], [], {}

    def node(pos):
        if pos not in ids:
            ids[pos] = len(parent)
            parent.append(len(parent))
            parity.append(0)
        return ids[pos]

    for i, (left, right, w) in enumerate(questions):
        # ones in [left, right] = prefix(right) - prefix(left - 1)
        rx, px = find(parent, parity, node(left - 1))
        ry, py = find(parent, parity, node(right))
        if rx == ry:
            if px ^ py != w:
                return i
        else:
            parent[ry] = rx
            parity[ry] = px ^ py ^ w
    return len(questions)


def values():
    # Numeric fields become integers; valid even/odd words become 0/1.
    # Parse across fixed blocks without storing an input line or a token.
    value, negative, active = 0, False, False
    while True:
        block = sys.stdin.buffer.read(INPUT_BUFFER_BYTES)
        if not block:
            break
        for byte in block:
            if byte <= SPACE:
                if active:
                    yield -value if negative else value
                    value, negative, active = 0, False, False
            else:
                active = True
                if ZERO <= byte <= NINE:
                    value = value * 10 + byte - ZERO
                elif byte == MINUS:
                    negative = True
                elif byte == ODD_INITIAL:
                    value = 1
    if active:
        yield -value if negative else value


def main():
    tokens = values()
    for size in tokens:
        if size == END_OF_INPUT:
            break
        count = next(tokens)
        questions = [(next(tokens), next(tokens), next(tokens)) for _ in range(count)]
        print(solve(questions))


main()
