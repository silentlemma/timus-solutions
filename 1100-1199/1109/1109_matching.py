import sys
from array import array
from collections import deque


def max_matching(adj, n):
    """BFS layers guide iterative augmenting-path DFS with current-arc iterators.
    Free right endpoints are accepted at any depth, not only the shortest one."""
    m = len(adj)
    match_l, match_r = [-1] * m, [-1] * n
    for v in range(m):
        for u in adj[v]:
            if match_r[u] < 0:
                match_l[v], match_r[u] = u, v
                break
    while True:
        dist = [-1] * m
        queue = deque(v for v in range(m) if match_l[v] < 0)
        for v in queue:
            dist[v] = 0
        found = False
        while queue:
            v = queue.popleft()
            for u in adj[v]:
                w = match_r[u]
                if w < 0:
                    found = True
                elif dist[w] < 0:
                    dist[w] = dist[v] + 1
                    queue.append(w)
        if not found:
            return sum(1 for u in match_l if u >= 0)
        it = [0] * m
        for root in range(m):
            if match_l[root] >= 0:
                continue
            path = [root]
            while path:
                v = path[-1]
                if it[v] == len(adj[v]):
                    dist[v] = -1
                    path.pop()
                    continue
                u = adj[v][it[v]]
                it[v] += 1
                w = match_r[u]
                if w < 0:
                    # flip the path: every left vertex on it takes its next edge
                    for x in reversed(path):
                        y = adj[x][it[x] - 1]
                        match_l[x], match_r[y] = y, x
                    break
                if dist[w] == dist[v] + 1:
                    path.append(w)


def main():
    read = sys.stdin.buffer.readline
    m, n, k = map(int, read().split())
    # Store only the endpoint indices. Right labels run from 0 to at most 999, so 16 bits suffice.
    adj = [array("H") for _ in range(m)]
    # Beyond M*N records, discard repeats so the lists still store at most M*N entries.
    present = bytearray(m * n) if k > m * n else None
    for _ in range(k):
        a, b = map(int, read().split())
        if present is not None:
            index = (a - 1) * n + b - 1
            if present[index]:
                continue
            present[index] = 1
        adj[a - 1].append(b - 1)
    # a minimum edge cover takes a maximum matching and one more edge for
    # every vertex the matching leaves uncovered
    print(m + n - max_matching(adj, n))


main()
