# 2034. The safest bottleneck among shortest routes

[Timus 2034](https://acm.timus.ru/problem.aspx?space=1&num=2034) · difficulty 283 · bfs, dp

Original problem by Oleg Merkurev, from the Ural Regional Team Programming Contest 2014.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A connected simple undirected graph has unit-length edges. Three
distinct vertices `s,f,r` are given. A route must be a shortest path
from `s` to `f`. Its score is the smallest graph distance from `r` to
any vertex on that route, including both endpoints. Find the largest
possible score over all such shortest routes. Distances from `r` use all
graph edges, independently of the chosen route. A longer route cannot be
selected even if its score is larger.

Constraints: `3 ≤ n ≤ 100000`, `2 ≤ m ≤ 100000`, no loops or repeated edges.
The graph is connected. Time limit: 1 second; memory limit: 64 MB.

## Input

The first line contains n and m. Each of the next m lines gives two endpoints in 1..n. The last line contains three distinct vertices s, f and r in that order.

## Output

One integer, the maximum of the minimum distance along a shortest route.
Zero is valid when every shortest route contains `r`. The endpoints are possible
nearest vertices and must be included.

## Checking

Outputs are compared token by token.

## Examples

```
8 8
1 2
2 3
3 8
1 5
5 6
6 8
2 7
7 4
1 8 7
```

```
2
```

## Solution

Run BFS from `s`, obtaining distances `ds` and visitation order. Run BFS
from `r` to obtain clearances `dr`. Orient a usable edge `u→v` only when
`ds[v]=ds[u]+1`. These edges form a directed acyclic graph ordered by
BFS layers.

Let `best[v]` be the largest minimum clearance among all shortest paths from
`s` to `v`. Initialize `best[s]=dr[s]` and the other entries to `-1`.
Process vertices in the BFS order from `s`. For each usable edge, update
`best[v]=max(best[v],min(best[u],dr[v]))`. Output `best[f]`.

### Correctness

Every prefix of a shortest route is itself shortest: replacing a longer prefix
would shorten the full route. Thus every route edge increases `ds` by one.
Conversely, any path from `s` to `f` consisting of such edges has exactly
`ds[f]` edges and is shortest.

The initial value includes the starting vertex. Every shortest path to `v`
ends at a predecessor `u` in the previous BFS layer, with score equal to the
minimum of its prefix score and `dr[v]`. This minimum is monotone in the
prefix score, so keeping only the best prefix at each `u` loses no candidate.
Taking the maximum over all predecessors gives exactly `best[v]`.
BFS order processes every predecessor first; induction proves the answer at `f`.

Vertices outside all shortest `s-f` routes may also be processed. They
can affect `f` only through a path of strictly increasing layers, which
would itself be a valid shortest route. Their presence therefore does
not change the result.

The example has two shortest routes of three edges: 1-2-3-8 has minimum clearance 1 from origin 7, at vertex 2. Route 1-5-6-8 has clearances 2,3,4,3, so its score is 2. No route can score above 2 because the starting vertex itself is at distance 2 from 7. Hence the answer is 2.

Two BFS traversals and one edge scan take `O(n+m)` time. Adjacency, distance,
order and dynamic-programming arrays use `O(n+m)` memory.

Pitfalls:

- Maximize over routes after taking the minimum over a route's vertices.
- Restrict transitions to an increase of exactly one BFS layer.
- Use full-graph distances from `r` and include `s` and `f` in each score.
- Zero is a legitimate result when `r` cannot be avoided on shortest routes.
- A safer detour with more edges is not a valid competitor.

## Optimized solutions

C++ and Python first compute distances from r. During BFS from the start they propagate the best clearance only from layer d to d+1. Another parent can improve the score after discovery. All parents have been processed when the destination leaves the queue. Go and Rust perform both searches before a separate DP pass in BFS order over the same layer edges.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Python** — less time, less memory.
- **Go** — less time, less memory.
- **Rust** — less time, less memory.

## Language notes

The optimized C++, Go, Python and Rust programs store adjacency links in flat arrays. Python uses packed integer arrays. This reduces object overhead without changing O(n+m) time and space. Java retains the basic version.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2034_bfs_dp.cpp](2034_bfs_dp.cpp) | G++ 13.2 x64 | bfs, dp | O(n+m) | AC | 0.078 s | 6892 KB | 11293137 |
| [2034_bfs_dp.go](2034_bfs_dp.go) | Go 1.14 x64 | bfs, dp | O(n+m) | AC | 0.109 s | 11080 KB | 11293143 |
| [2034_bfs_dp.java](2034_bfs_dp.java) | Java 1.8 | bfs, dp | O(n+m) | AC | 0.171 s | 8272 KB | 11309217 |
| [2034_bfs_dp.py](2034_bfs_dp.py) | Python 3.12 x64 | bfs, dp | O(n+m) | AC | 0.515 s | 28236 KB | 11293145 |
| [2034_bfs_dp.rs](2034_bfs_dp.rs) | Rust 1.75 x64 | bfs, dp | O(n+m) | AC | 0.078 s | 13112 KB | 11293149 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2034_bfs_dp_optimized.cpp](2034_bfs_dp_optimized.cpp) | G++ 13.2 x64 | bfs, dp | O(N+M) | AC | 0.031 s | 3228 KB | 11309340 |
| [2034_bfs_dp_optimized.py](2034_bfs_dp_optimized.py) | Python 3.12 x64 | bfs, dp | O(N+M) | AC | 0.468 s | 4072 KB | 11309323 |
| [2034_bfs_dp_optimized.go](2034_bfs_dp_optimized.go) | Go 1.14 x64 | bfs, dp | O(n+m) | AC | 0.031 s | 5244 KB | 11328337 |
| [2034_bfs_dp_optimized.rs](2034_bfs_dp_optimized.rs) | Rust 1.75 x64 | bfs, dp | O(N+M) time; O(N+M) space | AC | 0.062 s | 3448 KB | 11325553 |
