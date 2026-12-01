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

Compare the exact answer tokens; whitespace formatting is immaterial.

- `1018_dp_graphs.java` (Java 1.8): 12 repository cases; 514 additional source-bound comparisons.

- `1018_dp_graphs.py` (PyPy 3.10 x64): 12 repository cases.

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

`1018_dp_graphs_optimized.java`. Keep the preorder subtree-skip DP, choosing the smaller kept/removed-edge dimension. Add exact shortcuts: zero retained edges or zero total weight give zero; all edges give total; one edge is a root edge; two edges are two root children or a root-child-grandchild chain; removing one edge must remove a nonroot leaf. Nonnegative weights justify these cases. Other inputs use the unchanged DP. Worst-case O(N(1+min(Q,N−1−Q))) time and storage; input/adjacency still O(N) even for a shortcut. Keep the prior DP variant as a readable alternative.

Exact-source Java 1.8 Accepted #11327749: 0.078 s / 432 KB. Saved 2026-11-20 compiler-cohort ranks, time then memory: 1/74; 1/74. Strict admission uses time only below 1024 KB: top ten or top 15%, ties share rank and percentage cutoff rounds up. Both metrics rank first; no asterisk. The preserved previous variant has its own paired receipt #11309309 (Java 1.8): 0.125 s / 368 KB; do not mix measurements or runtimes. All teaching sources remain unchanged.

- `1018_dp_graphs_optimized.java`: 0.078 s / 432 KB; retained teaching base `1018_dp_trees.java` (Java 1.8): 0.14 s / 1912 KB.

`1018_dp_trees_optimized.rs`. Keep tree knapsack for exactly Q connected root branches. Merge each child into the current vector in descending total order, so lower source states survive without allocating a second merge vector. Flat forward-star edges replace nested adjacency vectors; u8 vertices, i16 links and i32 apple totals are safe for N≤100 and at most 99·30000 apples. Conservative O(NQ²) time and O(NQ+N) live storage, including recursive DP vectors.

Compared with `1018_dp_trees.rs`: time 0.015 s → 0.015 s; memory 260 KB → 76 KB.

Keep the tree-knapsack teaching sources. Flatten the rooted tree in preorder; a nonroot vertex and its descendants form one interval [pos,end), whose incoming edges have exactly that interval's weights. In maximum-kept mode, keep the current edge and advance one position, or skip its entire subtree. In minimum-removed mode, keep it for zero removals, or remove the complete interval and its prefix-sum weight. A skipped ancestor jumps over all descendants, so every reached position already has its ancestors kept; no additional ancestor state is needed. Use K=min(Q,N-1-Q), maximize Q kept edges or minimize the complementary removed weight, then subtract that loss from the total. Each cell has two transitions: O(N(1+K)) time/space including graph/index preparation. Keeping all edges returns the input weight sum directly. Python uses native integer-list storage under the recorded PyPy runtime.

- `1018_dp_graphs.java`: 0.125 s / 368 KB; base `1018_dp_trees.java`: 0.140 s / 1912 KB; relative change: time -10.7%, memory -80.8%.
- `1018_dp_graphs.py`: 0.125 s / 408 KB; base `1018_dp_trees.py`: 0.078 s / 596 KB; relative change: time +60.3%, memory -31.5%.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1018_dp_trees_parsing_optimized.go`. Specialize token conversion and numeric output to the types actually used, removing unused generic branches while retaining the algorithm and comments.

Accepted #11328891 (Go 1.14 x64): **0.015 s / 996 KB**. Archived comparison: `1018_dp_trees.go` (Go 1.14 x64) — 0.031 s / 1152 KB (#11278201).

## Language notes

The comparison notes retain historical snapshots from 1–2 November 2026.
Current admission follows the shared [rating criteria](../../RATING_CRITERIA.md)
for every family: top ten or top 15%, replaced by the exact-compiler
comparison for 1–10 rivals; below 1024 KB only time is compared. There is no
separate first-place target. An empty sample proves no numerical rank and
needs a recorded algorithm review rather than automatic coverage.

The historical bullets identify then-selected sources, not current
qualification. In the current cached audit Java coverage comes from
`1018_dp_graphs_optimized.java`; the older `1018_dp_graphs.java` does not
meet the current time target. C++, Go, Python and Rust already have qualifying
teaching bases. Keep those sources and all distinct accepted alternatives.

Historical filters for those snapshots included a fixed submission-ID
cutoff of 10770000 outside C++ and a first-1000-row C++ memory comparison.
Those are not current admission rules or precise calendar filters. The
current audit uses its recorded compiler cohort and same-language fallback,
excludes our submissions and rival times below 0.015 s, and floors only our
own time for comparison. All paired historical measurements remain intact.

- C++: preferred teaching base `1018_dp_trees.cpp`; covering source `1018_dp_trees.cpp`; time/memory places 1/1, other-author entries 126/126.

- Go: preferred teaching base `1018_dp_trees.go`; covering source `1018_dp_trees.go`; no numerical place in the empty historical sample, other-author entries 0/0.

- Java: preferred teaching base `1018_dp_trees.java`; covering source `1018_dp_graphs.java`; time/memory places 4/1, other-author entries 4/4.

- Python/PyPy: preferred teaching base `1018_dp_trees.py`; covering source `1018_dp_graphs.py`; time/memory places 11/1, other-author entries 13/13.

- Rust: preferred teaching base `1018_dp_trees.rs`; covering source `1018_dp_trees.rs`; no numerical place in the empty historical sample, other-author entries 0/0.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1018_dp_trees.cpp](1018_dp_trees.cpp) | G++ 13.2 x64 | dp, trees | O(N · Q^2) | AC | 0.015 s | 212 KB | 11278199 |
| [1018_dp_trees.go](1018_dp_trees.go) | Go 1.14 x64 | dp, trees | O(N · Q^2) | AC | 0.031 s | 1152 KB | 11278201 |
| [1018_dp_trees.java](1018_dp_trees.java) | Java 1.8 | dp, trees | O(N · Q^2) | AC | 0.140 s | 1912 KB | 11278206 |
| [1018_dp_trees.py](1018_dp_trees.py) | Python 3.12 x64 | dp, trees | O(N · Q^2) | AC | 0.078 s | 596 KB | 11278203 |
| [1018_dp_trees.rs](1018_dp_trees.rs) | Rust 1.75 x64 | dp, trees | O(N · Q^2) | AC | 0.015 s | 260 KB | 11278211 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1018_dp_graphs.java](1018_dp_graphs.java) \* | Java 1.8 | dp, graphs | O(N(1+min(Q,N-1-Q))) time and space | AC | 0.125 s | 368 KB | 11309309 |
| [1018_dp_graphs_optimized.java](1018_dp_graphs_optimized.java) | Java 1.8 | dp, graphs | O(N(1+min(Q,N-1-Q))) time and space | AC | 0.078 s | 432 KB | 11327749 |
| [1018_dp_graphs.py](1018_dp_graphs.py) | PyPy 3.10 x64 | dp, graphs | O(N(1+min(Q,N-1-Q))) time and space | AC | 0.125 s | 408 KB | 11309731 |
| [1018_dp_trees_optimized.rs](1018_dp_trees_optimized.rs) | Rust 1.75 x64 | dp, trees | O(NQ²) time; O(NQ+N) space | AC | 0.015 s | 76 KB | 11325538 |
| [1018_dp_trees_parsing_optimized.go](1018_dp_trees_parsing_optimized.go) | Go 1.14 x64 | dp, trees, parsing | O(N · Q^2) | AC | 0.015 s | 996 KB | 11328891 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
