# 1109. The fewest edges touching every vertex of a bipartite graph

[Timus 1109](https://acm.timus.ru/problem.aspx?space=1&num=1109) · difficulty 249 · matching

Original problem from the Bulgarian National Olympiad in Informatics, Day 1.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A bipartite graph has `M` vertices on the left and `N` on the right
(`M, N ≤ 1000`) and `K` edges, each joining a left vertex to a right one;
every vertex has at least one edge. Find the smallest number of edges
such that every vertex is an end of at least one chosen edge.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

`M N K`, then `K` lines `a b`: an edge between left vertex `a` and right
vertex `b`. Edges may repeat.

Left labels satisfy 1<=a<=M and right labels 1<=b<=N.

## Output

The smallest number of edges.

## Checking

The checker compares the answer tokens in order, ignoring whitespace differences.

## Examples

### Example 1

Input:

```
3 3 4
1 1
1 2
2 3
3 3
```

Output:

```
4
```

## Solution

Make the delegates vertices of a bipartite graph and allowed calls
its edges. Every vertex has a neighbor, as promised. If a maximum matching
has size `q`, its edges cover `2q` vertices; add an incident edge for each
remaining vertex. Two unmatched vertices cannot be adjacent, or the matching
could grow. This constructs an edge cover of `M+N−q` edges.

For the lower bound, consider any edge cover with `c` connected components.
It has at least `M+N−c` edges. Taking one edge from each component gives
a matching of size `c`, so `c≤q`. Every cover therefore has at least
`M+N−q` edges. The answer is exactly `M+N−q`; the no-isolated-vertex
promise is essential.

The preferred C++ teaching source uses Kuhn DFS. Start with any greedy
matching, then search one augmenting path for each initially unmatched
left vertex, using a visit timestamp for right vertices. The greedy match
is already maximum on the subset of left vertices it covers. Adding one
free left vertex can increase the optimum by at most one, and any new
augmenting path must start there. A successful DFS flips a path and
increases size by one; failure leaves the optimum unchanged. Induction
proves maximal size after all vertices. This shorter algorithm is verified
on C++; no claim is made about untested ports. Time `O(M(V+K))`, space
`O(V+K)`, where `V=M+N`, including initialization.

All five earlier Accepted layered BFS/DFS sources are retained. Their
searches continue until no augmenting path exists, which proves maximum
matching by symmetric difference. They do not restrict every successful
path to the shortest free-right distance: for rows `[1,2,3]`, `[2,3]`,
`[1]`, Python can take a five-edge path while a three-edge one exists.
Use the safe bound `O(L(V+K))` for these implementations, with current-arc
iterators and at most `L=min(M,N)` successful phases, rather than assuming
the strict shortest-path Hopcroft–Karp bound. Their space is `O(V+K)`.

Each layered phase starts BFS at all free left vertices. DFS follows increasing layers through matched partners and reuses a current-edge cursor per vertex. Basic Python first greedily takes available neighbors and uses an explicit stack for DFS. The other layered variants use recursion.

The statement gives no separate upper bound for K. The list implementations stream the pairs. For K ≤ MN they store at most MN entries directly. When K > MN they mark seen pairs in an MN-cell table and append only the first occurrence of each. Parallel edges add no possible partner. Graph storage is thus O(V + min(K, MN)), plus input buffers. Reading all records still takes at least K steps.

## Optimized solutions

The new algorithm stores one adjacency bitset per left vertex,
orienting the smaller side as `L=min(M,N)` and the other as `R=max(M,N)`.
For each new left root, BFS searches an alternating path. First intersect
its neighbors with all free right vertices; a hit ends the search. Otherwise
all neighbors are matched: visit each unseen right vertex once, record its
left parent, and queue its unique matched left partner. The queue has at
most `L` entries. Flip parent links using the old matching until the free
root is reached. No free-right hit means no augmenting path, so the same
incremental-optimum argument proves maximum matching.

Repeated edges set the same bit. Unused bits in the last word of each adjacency row stay zero. In C++, Go and Rust, each word holds w = 64 bits. With B = ceil(R/w), the bounds are O(K+L²B+LR) word operations and O(LB+V) words of space. Each search can scan up to L rows and visit at most L matched right vertices, each once. The Python costs below also account for operations on wide integers.

## Language notes

The answer remains the minimum edge cover M+N minus the maximum matching; the input guarantees no isolated vertex. Put L=min(M,N), R=max(M,N). A 4096-byte token reader carries both unfinished numbers and half edge pairs across blocks. Build integer adjacency masks by OR-ing precomputed right-vertex bits; repeated edges are idempotent. Breadth-first augmenting paths first test a free-neighbor mask, then visit each matched right vertex at most once per root. Parent links flip the path. With B=max(1,ceil(R/w)) integer limbs, a conservative bound is O(I+(K+LR)*B) time and O((L+R)*B) peak graph/mask storage, plus bounded input and matching arrays; wide Python operations are not constant time. Flush the one answer before os._exit(0) inside main. This retains the BFS/bitmask algorithm, distinct from the teaching DFS and retained layered search.

Packed rows can scan empty words on sparse graphs, where lists visit only stored edges. In the recorded runs C++ improved both measures. Go used less memory at equal time. The Python bitset search was faster but used more memory than the compact array version. These measurements do not imply a speedup for every graph.

The teaching Python version reads one pair per line into compact unsigned short arrays. A complete 1000 by 1000 graph needs a million endpoint entries, about 2 MB of payload, without retaining two million byte tokens.

The Rust bitset version uses a fixed input buffer and packs each row into 64-bit words. Its time matched the streaming list version, with lower memory use.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1109_dfs_matching.cpp](1109_dfs_matching.cpp) | G++ 13.2 x64 | dfs, matching | O(M(V+K)) | AC | 0.031 s | 504 KB | 11342294 |
| [1109_matching.go](1109_matching.go) | Go 1.14 x64 | matching | O(L(V+K)) | AC | 0.015 s | 2504 KB | 11342296 |
| [1109_matching.java](1109_matching.java) | Java 1.8 | matching | O(L(V+K)) | AC | 0.078 s | 1296 KB | 11342292 |
| [1109_matching.py](1109_matching.py) | Python 3.12 x64 | matching | O(L(V+K)) | AC | 0.109 s | 1016 KB | 11342297 |
| [1109_matching.rs](1109_matching.rs) | Rust 1.75 x64 | matching | O(L(V+K)) | AC | 0.031 s | 1292 KB | 11342319 |
| [1109_matching.cpp](1109_matching.cpp) | G++ 13.2 x64 | matching | O(L(V+K)) | AC | 0.062 s | 456 KB | 11342295 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1109_bfs_bitmask_matching_optimized.cpp](1109_bfs_bitmask_matching_optimized.cpp) | G++ 13.2 x64 | bfs, bitmask, matching | O(K+L²B+LR) | AC | 0.015 s | 284 KB | 11342291 |
| [1109_bfs_bitmask_matching_optimized.go](1109_bfs_bitmask_matching_optimized.go) | Go 1.14 x64 | bfs, bitmask, matching | O(K+L²B+LR) | AC | 0.015 s | 1240 KB | 11342326 |
| [1109_bfs_bitmask_matching_optimized.py](1109_bfs_bitmask_matching_optimized.py) | Python 3.12 x64 | bfs, bitmask, matching | O(I+(K+LR)*B) time; O((L+R)*B) peak state | AC | 0.078 s | 1240 KB | 11342386 |
| [1109_bfs_bitmask_matching_optimized.rs](1109_bfs_bitmask_matching_optimized.rs) | Rust 1.75 x64 | bfs, bitmask, matching | O(K+L²B+LR) | AC | 0.031 s | 356 KB | 11308431 |
