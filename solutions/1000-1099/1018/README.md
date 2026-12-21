# 1018. Keeping the most valuable connected branches of a binary tree

[Timus 1018](https://acm.timus.ru/problem.aspx?space=1&num=1018) · difficulty 281 · dp, graphs, trees

Original problem from the Ural State University Internal Contest '99 #2.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A tree has `N` vertices (`2 ≤ N ≤ 100`) numbered `1..N` with the root `1`;
every vertex has zero or two children. Each of the `N - 1` edges (branches)
carries between 0 and 30 000 apples. Keep exactly `Q` branches
(`1 ≤ Q ≤ N - 1`) so that they stay connected to the root, i.e. a removed
branch takes everything above it away, and the number of apples on the kept
branches is as large as possible. Print that number.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N` and `Q`, then `N - 1` lines `a b c`: a branch between the vertices `a`
and `b` (in any order) with `c` apples.

## Output

The largest number of apples.

## Checking

Compare the single integer answer as a token. Surrounding whitespace is ignored.

## Examples

### Example 1

Input:

```
7 3
1 2 1
1 3 5
2 4 9
2 5 9
3 6 2
3 7 3
```

Output:

```
19
```

### Example 2

Input:

```
3 1
2 1 30000
1 3 0
```

Output:

```
30000
```

## Solution

The kept branches form a subtree that contains the root. Root the tree at 1
(the input gives the edges in arbitrary direction) and compute, for every
vertex `v`, the table `best_v[k]`: the most apples on `k` branches kept in
the subtree of `v`, connected to `v`.

**Tree knapsack.** Start with `best = [0]` (nothing kept). For each child
`c` of `v` with `w` apples on the edge `v–c`: keeping `j ≥ 1` branches on
that side means keeping the edge itself and `j - 1` branches below `c`,
worth `w + best_c[j - 1]`. Merge it into the current table like a knapsack:

`new[i + j] = max(new[i + j], best[i] + (j = 0 ? 0 : w + best_c[j - 1]))`.

The answer is `best_1[Q]`. Cutting every table at `Q + 1` entries, the merges
cost `O(N · Q^2)` in total — at most about `10^6` steps; with the tables
limited to the subtree sizes it is even `O(N^2)`.

A conservative auxiliary-space bound is `O(N*(Q + 1))` words for live
recursive DP/merge vectors, including `O(N)` adjacency and call-stack
storage. Python and Rust read the complete input, adding `O(I)` bytes for
input preparation, where `I` is the input length. The DP bound counts
reachable working data rather than a table of every merge ever allocated.

Why connectivity is kept: a branch below `c` is counted only together with
the edge `v–c` (the case `j ≥ 1`), so no kept branch hangs in the air.

Pitfalls:

- the input tree must have zero or two children per vertex, so the smallest
  valid input has three vertices; keeping just one branch is allowed (test 02);
- an edge may be given as "child parent": build an undirected adjacency list
  and root it by a DFS from 1;
- a greedy choice of the heaviest available branch fails: a light branch
  may lead to heavy ones.

## Optimized solutions

Preorder places a whole subtree in one interval. Keeping an edge advances one position, while cutting it skips that interval. Track the smaller of Q kept and N−1−Q removed edges. The latter formulation minimizes lost weight. Time and space are O(N(1+min(Q,N−1−Q))). Java also handles zero total weight, keeping zero, one, two or all edges and removing one leaf directly.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Java** — less time, less memory.
- **Rust** — same time, less memory.
- **Go** — less time, less memory.

## Language notes

The Python table includes both tree knapsack on CPython and preorder skipping on PyPy with JIT disabled. The latter used less memory but took longer. Both versions of Go and Rust restrict the knapsack merge ranges. Optimized Go parses the input as a byte buffer and batches output. Optimized Rust uses a flat edge array and merges in place in descending order of the edge count, so a child cannot be used twice. Basic Java recursively merges child tables using tree knapsack. Optimized Java skips whole subtrees in preorder and handles keeping one or two edges and removing one edge directly.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1018_dp_trees.cpp](1018_dp_trees.cpp) | G++ 13.2 x64 | dp, trees | O(N · Q^2) | AC | 0.015 s | 200 KB | 11344051 |
| [1018_dp_trees.go](1018_dp_trees.go) | Go 1.14 x64 | dp, trees | O(N · Q^2) | AC | 0.031 s | 1152 KB | 11278201 |
| [1018_dp_trees.java](1018_dp_trees.java) | Java 1.8 | dp, trees | O(N · Q^2) | AC | 0.140 s | 1912 KB | 11278206 |
| [1018_dp_trees.py](1018_dp_trees.py) | Python 3.12 x64 | dp, trees | O(N · Q^2) | AC | 0.078 s | 596 KB | 11278203 |
| [1018_dp_graphs.py](1018_dp_graphs.py) | PyPy 3.10 x64 | dp, graphs | O(N(1+min(Q,N-1-Q))) time and space | AC | 0.125 s | 408 KB | 11309731 |
| [1018_dp_trees.rs](1018_dp_trees.rs) | Rust 1.75 x64 | dp, trees | O(N · Q^2) | AC | 0.015 s | 260 KB | 11278211 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1018_dp_graphs_optimized.java](1018_dp_graphs_optimized.java) | Java 1.8 | dp, graphs | O(N(1+min(Q,N-1-Q))) time and space | AC | 0.078 s | 432 KB | 11327749 |
| [1018_dp_trees_optimized.rs](1018_dp_trees_optimized.rs) | Rust 1.75 x64 | dp, trees | O(NQ²) time; O(NQ+N) space | AC | 0.015 s | 76 KB | 11325538 |
| [1018_dp_trees_parsing_optimized.go](1018_dp_trees_parsing_optimized.go) | Go 1.14 x64 | dp, trees, parsing | O(N · Q^2) | AC | 0.015 s | 996 KB | 11328891 |
