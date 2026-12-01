# 1752. Tree 2

[Timus 1752](https://acm.timus.ru/problem.aspx?space=1&num=1752) · difficulty 259 · graphs

Original problem by Petr Lezhankin, from the Ufa SATU Contest at the Petrozavodsk summer training camp, August 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

In a tree of n vertices, the distance between two vertices is the
number of edges on the path between them. For each query, a vertex v
and a number d, find a vertex at distance exactly d from v.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

n (1 ≤ n ≤ 20000) and q (1 ≤ q ≤ 50000), then the n − 1 edges, then q
queries v (1 ≤ v ≤ n) and d (0 ≤ d ≤ n).

## Output

For each query a vertex at distance d from v, or 0 if there is none.
Any fitting vertex is accepted.

## Checking

The semantic checker requires exactly q integer tokens in 0..n. If the reference token is zero, the contestant must also give zero: the checker trusts reference impossibility instead of proving it independently. Otherwise it checks a nonzero answer by a separately built LCA distance table. Any vertex at the required distance is valid; whitespace and alternative witnesses are allowed, extra tokens fail. Independent local BFS/diameter checks validate reference feasibility separately.

## Examples

### Example 1

Input:

```
7 8
1 2
2 3
3 4
2 5
5 6
5 7
2 0
2 3
4 4
1 2
3 2
6 3
7 1
5 7
```

Output:

```
2
0
6
5
1
1
5
0
```

## Solution

For any fixed diameter of the tree, the longest path in it, at least
one of its ends is farthest from each vertex v. So if a vertex at
distance d exists, then one of the two ends, a or b, is at distance at
least d, and the path from v towards it passes a vertex at distance
exactly d.

The ends are found the usual way: the deepest vertex seen from vertex
1 is a, and the deepest vertex seen from a is b. Walking the tree from
a root in depth-first order, the current path from the root is kept in
an array by depth. When the walk reaches v at depth h, every query at v
with d ≤ h that is still unanswered is answered by the vertex at depth
h − d on that path. Three walks, from 1, from a and from b, answer every
query that has an answer; the rest get 0. Time and space are `O(n + q)`.

Integer tokens are separated by whitespace, including tabs. All five
versions push neighbors onto the stack in reverse input order and keep
the first answer found, so they choose the same vertices.

In our example the third query may return 6 or 7: both are four edges from vertex 4. Query (2,0) returns 2; no vertex is three edges from 2 or seven edges from 5, so those answers are zero.

Pitfalls:

- skip all whitespace before each integer, including the leading tab
  in test 06; otherwise a valid query can be read as vertex 0;
- a query with d = 0 is answered by v itself;
- a path of 20000 vertices is too deep for recursion in some languages,
  so the walk uses its own stack;
- the queries are many, so they are grouped by vertex rather than
  answered by a walk each.

Independent all-pairs BFS checks every vertex/distance query on small trees with mixed whitespace. Current stored/generated fixtures are validated for tree structure, numeric bounds and reference feasibility, and all ten retained sources pass their complete fixture suites. Different valid witnesses need not be equal.

## Optimized solutions

The linear tree algorithm based on diameter endpoints and depth-first paths is unchanged. Bounds on vertex, edge, query and distance indices permit unsigned 16-bit storage, while transient arithmetic uses a sufficiently wide type. Remove query fields that are never read again and reuse work arrays. The same path invariant answers the queries; packing changes representation, not the ancestor or distance chosen.

Storage remains O(n+q): adjacency, linked query lists, answer, depth, path and the explicit DFS stack. All vertex IDs≤20000, directed-edge IDs≤39998, query IDs≤50000 and distances≤20000 fit unsigned 16 bits. Zero denotes a missing list link; 65535 is the unvisited-depth sentinel and cannot equal a legal depth. Java uses char and Python array('H'); native intermediate indices/counts have sufficient width. C++/Go/Java compact readers refill fixed 4096-byte buffers, and compact Java also flushes a fixed output buffer. Python compact instead parses lines lazily, with peak input storage proportional to the longest physical line, and joins O(q) output strings; its input/output storage is not a pair of fixed buffers. Whole-input Rust retains I physical input bytes, adding O(I). These payload bounds exclude allocator/runtime overhead. Simple versions remain available; the paired Java/Python compact runs use less memory but are slower, so compact does not mean universally faster.

- `1752_graphs_optimized.cpp`: 0.031 s / 372 KB; base `1752_graphs.cpp`: 0.109 s / 1492 KB; relative change: time -71.6%, memory -75.1%.
- `1752_graphs_optimized.go`: 0.046 s / 1756 KB; base `1752_graphs.go`: 0.062 s / 6500 KB; relative change: time -25.8%, memory -73.0%.
- `1752_graphs_optimized.java`: 0.125 s / 1100 KB; base `1752_graphs.java`: 0.109 s / 3748 KB; relative change: time +14.7%, memory -70.7%.
- `1752_graphs_optimized.py`: 0.296 s / 4832 KB; base `1752_graphs.py`: 0.265 s / 21232 KB; relative change: time +11.7%, memory -77.2%.
- `1752_graphs_optimized.rs`: 0.031 s / 2124 KB; base `1752_graphs.rs`: 0.078 s / 4136 KB; relative change: time -60.3%, memory -48.6%.

## Language notes

Use the shared [criteria](../../RATING_CRITERIA.md): top 10 OR top 15% in required metrics for every family, time alone below 1024 KB, and the sparse-reference override for 1–10 exact-compiler rivals. Exclude foreign times below 0.015 s and take the greater relative/one-tick time limit.

In the current cache C++ has 75 rivals: base time 45/76 fails, compact 372 KB passes time alone at 2/76. Java has 32 rivals: both retained versions pass time and memory at 1/33. CPython has four exact rivals, not all eight current Python/PyPy entries; third #10715555 (0.906 s/15960 KB) gives limits 1.04190 s/18354 KB. Base 0.265 s/21232 KB fails memory despite time rank 1/9; compact 0.296 s/4832 KB passes both.

Go and Rust have no foreign results even after same-language fallback, so neither has a numerical rank. Their compact sources #11308205 and #11308207 have explicit private qualitative approvals against exact Accepted C++ #11308204, individually rechecked for the current contract; this is algorithm/storage validation, not measured first place. Keep the readable bases and all distinct compact alternatives. Accepted IDs and paired times/memory remain unchanged.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1752_graphs.cpp](1752_graphs.cpp) | G++ 13.2 x64 | graphs | O(n + q) | AC | 0.109 s | 1492 KB | 11308923 |
| [1752_graphs.go](1752_graphs.go) | Go 1.14 x64 | graphs | O(n + q) | AC | 0.062 s | 6500 KB | 11298038 |
| [1752_graphs.java](1752_graphs.java) | Java 1.8 | graphs | O(n + q) | AC | 0.109 s | 3748 KB | 11308924 |
| [1752_graphs.py](1752_graphs.py) | Python 3.12 x64 | graphs | O(n + q) | AC | 0.265 s | 21232 KB | 11298042 |
| [1752_graphs.rs](1752_graphs.rs) | Rust 1.75 x64 | graphs | O(n + q) | AC | 0.078 s | 4136 KB | 11308925 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1752_graphs_optimized.cpp](1752_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(N+Q) | AC | 0.031 s | 372 KB | 11308204 |
| [1752_graphs_optimized.go](1752_graphs_optimized.go) | Go 1.14 x64 | graphs | O(N+Q) | AC | 0.046 s | 1756 KB | 11308205 |
| [1752_graphs_optimized.java](1752_graphs_optimized.java) | Java 1.8 | graphs | O(N+Q) | AC | 0.125 s | 1100 KB | 11309392 |
| [1752_graphs_optimized.py](1752_graphs_optimized.py) | Python 3.12 x64 | graphs | O(N+Q) | AC | 0.296 s | 4832 KB | 11308203 |
| [1752_graphs_optimized.rs](1752_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(N+Q) | AC | 0.031 s | 2124 KB | 11308207 |
