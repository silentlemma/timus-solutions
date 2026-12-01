# 1358. Cables

[Timus 1358](https://acm.timus.ru/problem.aspx?space=1&num=1358) · difficulty 540 · graphs

Original problem by Den Raskovalov (statement by Aleksandr Bikbaev), from the School Championship, March 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

N ≤ 1000 computers are joined by N − 1 cables into a connected network,
that is, a tree. Place the computers as points in the plane, with
coordinates of absolute value at most 1000, so that the cables, drawn as
straight segments, do not cross, and every two computers are farther
apart than 1.

Time limit: 0.25 seconds. Memory limit: 64 MB.

## Input

1 ≤ N ≤ 1000, followed by N−1 edges with endpoints 1 ≤ a,b ≤ N. The input network is a connected tree.

## Output

N lines with the coordinates of computers 1 to N. Any valid placement
is accepted.

## Checking

Custom checker (`judging: checker`): exactly 2N coordinate tokens in vertex order. Finite decimal/scientific coordinates are parsed as exact rationals, with integers kept as integers; no epsilon or binary-float rounding changes the strict distance >1 or inclusive coordinate bounds ±1000. Segments may meet only at their common vertex; crossing, touching elsewhere and shared-end overlap are rejected. Other valid placements are accepted.

## Examples

### Example 1

Input:

```
4
2 1
2 3
2 4
```

Output:

```
0 0
3 2
6 0
3 5
```

## Solution

Root the tree at computer 1 and walk it depth-first. Put each computer
in the column given by its place in that walk, x = 2 · index − 999, and
in the row given by its depth, y = depth. Every computer gets its own
column, two units from the next one, so all distances are at least 2,
and all coordinates stay within [−999, 999].

The cables never cross. Every cable joins a computer in some row to a
child in the next row, so two cables can only cross if they lie in the
same strip between two rows. A depth-first walk visits each subtree as
one block of consecutive columns, and the computers of one row have
disjoint subtrees; so the cables leaving two different computers of a
row stay inside two disjoint column ranges, and the cables leaving the
same computer only share that end. `O(N)`.

Pitfalls:

- a path of 1000 computers rooted at an end reaches depth 999, which
  still fits in the bounds (generated test 8);
- N = 1 has no cables at all (test 02);
- the walk must be iterative or have enough stack for depth 999.

The tests are judged by a checker that tests the bounds, every pair of
points and every pair of cables, including cables that share an end and
overlap.

The teaching C++ version assigns a point when the recursive DFS enters a vertex. Its column starts at −999 and advances by two on each entry. The row is the depth passed to the call. It recurses on each neighbor except the parent. Since the input is a tree, this visits each vertex once and assigns all columns of one subtree consecutively. The time and storage are O(N), with at most N recursive calls on the stack.

## Optimized solutions

Go and Rust keep x=2·preorder−999 and y=depth. Each vertex has a distinct column spaced by 2, so every pair is farther than 1. N ≤ 1000 gives x in [−999,999] and y in [0,999]. An edge stays in the strip between consecutive depths and within its parent’s subtree columns. Different parents on the same row have disjoint column intervals. Edges from one parent have distinct endpoints on the next row and meet only at that parent. The new versions use flat 16-bit arrays for adjacency heads, destinations, next edges, preorder, depth and the stack. Edge indices are at most 1998, vertex IDs at most 1000, and stored depth plus one at most 1000. Zero depth means undiscovered, so a separate seen or parent array is unnecessary. Prepending input edges and pushing their chain onto LIFO retains the original child order. Both use fixed arrays for the 1000-vertex limit. Go reads and writes fixed 256-byte buffers through standard handles. Rust uses C-runtime character I/O and a C entry point. Time and space are O(N) under the fixed maximum. All simple files remain; C++/Python reuse admitted bases; Java uses its distinct byte-parsing source.

The fast set reuses C++ and Python bases and uses the distinct optimized Java. Shared [criteria](../../RATING_CRITERIA.md) exclude memory only strictly below 1024 KB; exactly 1024 KB requires both metrics. Rival times below 0.015 s are excluded and only our time is floored. Java has ten exact-compiler rivals: the third reference gives a 0.12535 s limit. Optimized #11328639, 0.109 s / 532 KB, passes; base #11285343, 0.140 s / 624 KB, fails. Python has eight exact CPython rivals: the third reference gives a 0.093 s limit, passed by base 0.093 s / 820 KB and fast 0.078 s / 964 KB. C++ time 1/39 passes. Go passes its older-compiler same-language fallback; Rust fast 0.015 s passes its one exact rival's 0.031 s limit, while the 0.046 s teaching base does not. Meaningful simple sources and paired Accepted metrics remain; no identical copies or separate improvement rule.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1358_graphs_optimized.java`. Retain the archived graph construction, replacing StreamTokenizer over BufferedReader with buffered byte parsing. Both Java files already assemble output with StringBuilder; this is not a Formatter replacement. EOF is handled without a final newline; the simple source remains.

Accepted #11328639 (Java 1.8): **0.109 s / 532 KB**. Archived comparison: `1358_graphs.java` (Java 1.8) — 0.14 s / 624 KB (#11285343).

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1358_graphs_parsing_optimized.py`. Store adjacency, preorder and depth in unsigned 16-bit arrays and keep only vertex IDs in the DFS stack. Prepending each edge and pushing its chain preserves the archived preorder. Vertex IDs, edge indices and depth-plus-one fit within 2000; coordinates and noncrossing proof are unchanged. The standalone program flushes both output streams before os._exit(0), avoiding interpreter teardown after the complete answer has been written. This changes process shutdown, not the mathematical algorithm; the simple version remains available.

Accepted #11329233 (Python 3.12 x64): **0.078 s / 964 KB**. Archived comparison: `1358_graphs.py` (Python 3.12 x64) — 0.093 s / 820 KB (#11285322).

## Language notes

These notes describe the simple implementations.

- All languages visit children in input order and produce the same
  placement; a checker accepts other valid answers too.
- Java keeps the adjacency lists in flat arrays to stay within the
  short time limit.

Only lint-required constants in `1358_graphs_parsing_optimized.py` were given names; their values, algorithm and comments are unchanged. Accepted #11329233 describes the preceding exact bytes and paired metrics. The constant-only revision awaits its own Accepted in the next large batch.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1358_graphs.cpp](1358_graphs.cpp) | G++ 13.2 x64 | graphs | O(N) | AC | 0.015 s | 260 KB | 11285300 |
| [1358_graphs.go](1358_graphs.go) | Go 1.14 x64 | graphs | O(N) | AC | 0.031 s | 1208 KB | 11285313 |
| [1358_graphs.java](1358_graphs.java) | Java 1.8 | graphs | O(N) | AC | 0.140 s | 624 KB | 11285343 |
| [1358_graphs.py](1358_graphs.py) | Python 3.12 x64 | graphs | O(N) | AC | 0.093 s | 820 KB | 11285322 |
| [1358_graphs.rs](1358_graphs.rs) | Rust 1.75 x64 | graphs | O(N) | AC | 0.046 s | 308 KB | 11285353 |
| [1358_dfs.cpp](1358_dfs.cpp) | G++ 13.2 x64 | dfs | O(N) | AC | 0.015 s | 564 KB | 11315912 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1358_graphs_optimized.rs](1358_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(N) | AC | 0.015 s | 56 KB | 11315908 |
| [1358_graphs_optimized.go](1358_graphs_optimized.go) | Go 1.14 x64 | graphs | O(N) | AC | 0.015 s | 324 KB | 11315964 |
| [1358_graphs_optimized.java](1358_graphs_optimized.java) | Java 1.8 | graphs | O(N) | AC | 0.109 s | 532 KB | 11328639 |
| [1358_graphs_parsing_optimized.py](1358_graphs_parsing_optimized.py) | Python 3.12 x64 | graphs, parsing | O(N) | AC | 0.062 s | 960 KB | 11331089 |
