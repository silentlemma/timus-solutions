import sys
from array import array

INDEX_BITS = 16
UNVISITED = (1 << INDEX_BITS) - 1


def main():
    tokens = map(int, sys.stdin.buffer.read().split())
    n, q = next(tokens), next(tokens)
    adj = [[] for _ in range(n + 1)]
    for _ in range(n - 1):
        a, b = next(tokens), next(tokens)
        adj[a].append(b)
        adj[b].append(a)

    def zeros(size):
        return array("H", [0]) * size

    # Vertex <= 20000, directed edges <= 39998, query <= 50000.
    # Every valid ID and depth fits in 16 bits. Zero is the list sentinel.
    ask_head, ask_next = zeros(n + 1), zeros(q + 1)
    distance, answer = zeros(q + 1), zeros(q + 1)
    for i in range(1, q + 1):
        vertex, distance[i] = next(tokens), next(tokens)
        ask_next[i], ask_head[vertex] = ask_head[vertex], i
    del tokens
    path = [0] * (n + 1)

    # Root once at vertex 1 to find a diameter endpoint without scanning queries.
    queue = [1]
    seen = bytearray(n + 1)
    seen[1] = 1
    for v in queue:
        for u in adj[v]:
            if not seen[u]:
                seen[u] = 1
                queue.append(u)
    a = queue[-1]
    del queue, seen

    def walk(root):
        depth = [UNVISITED] * (n + 1)
        depth[root] = 0
        stack = [root]
        deepest = root
        while stack:
            vertex = stack.pop()
            dv = depth[vertex]
            path[dv] = vertex
            if dv > depth[deepest]:
                deepest = vertex
            query = ask_head[vertex]
            pending = 0
            while query:
                following = ask_next[query]
                d = distance[query]
                if d <= dv:
                    answer[query] = path[dv - d]
                else:
                    # Only unresolved queries need to be visited from the other end.
                    ask_next[query] = pending
                    pending = query
                query = following
            ask_head[vertex] = pending
            for child in adj[vertex]:
                if depth[child] == UNVISITED:
                    depth[child] = dv + 1
                    stack.append(child)
        return deepest

    # A path towards one of the diameter ends reaches every feasible distance.
    b = walk(a)
    walk(b)
    sys.stdout.write("\n".join(map(str, answer[1:])) + "\n")


main()
