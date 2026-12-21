"""Road maps from a seed, M, N, mode and offset.

Modes 1 to 4 start with a random forest and ignore N. Mode 1 keeps it.
Mode 2 adds a cycle only if a city has a grandparent to connect to.
Mode 3 adds a loop. Mode 4 duplicates an existing road in reverse if
available. An empty final map is rejected. S is the original forest
diameter plus the offset, clamped to 1..2000000.

Mode 5 prints N independent random roads and uses the offset itself
as S, clamped to the same range.
"""

import random
import sys

LONGEST = 32000


def diameter(m, roads):
    adj = [[] for _ in range(m + 1)]
    for p, q, r in roads:
        adj[p].append((q, r))
        adj[q].append((p, r))

    def far(s):
        dist = {s: 0}
        stack = [s]
        while stack:
            v = stack.pop()
            for u, r in adj[v]:
                if u not in dist:
                    dist[u] = dist[v] + r
                    stack.append(u)
        return max(dist.items(), key=lambda kv: kv[1])

    return max(far(far(v)[0])[1] for v in range(1, m + 1))


def main():
    seed, m, n, mode, offset = (int(x) for x in sys.argv[1:6])
    rng = random.Random(seed)
    if mode == 5:
        s = min(2 * 10**6, max(1, offset))
        lines = ["%d %d %d" % (m, n, s)]
        for _ in range(n):
            lines.append(
                "%d %d %d" % (rng.randint(1, m), rng.randint(1, m), rng.randint(1, LONGEST))
            )
        sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))
        return
    roads = [
        (v, rng.randint(1, v - 1), rng.randint(1, LONGEST))
        for v in range(2, m + 1)
        if rng.random() < 0.9
    ]
    best = diameter(m, roads)
    # every road joins a city to an earlier one, its parent in the tree
    par = {v: q for v, q, _ in roads}
    deep = [v for v in par if par[v] in par]
    if mode == 2 and deep:
        v = rng.choice(deep)
        roads.append((v, par[par[v]], rng.randint(1, LONGEST)))
    elif mode == 3:
        v = rng.randint(1, m)
        roads.append((v, v, rng.randint(1, LONGEST)))
    elif mode == 4 and roads:
        p, q, _ = rng.choice(roads)
        roads.append((q, p, rng.randint(1, LONGEST)))
    if not roads:
        raise ValueError("A valid road map must contain at least one road.")
    rng.shuffle(roads)
    s = min(2 * 10**6, max(1, best + offset))
    lines = ["%d %d %d" % (m, len(roads), s)] + ["%d %d %d" % r for r in roads]
    sys.stdout.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
