# 1553. Caves and Tunnels

[Timus 1553](https://acm.timus.ru/problem.aspx?space=1&num=1553) · difficulty 282 · trees

Original problem from the Novosibirsk SU Contest at the Petrozavodsk Training Camp, September 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

N ≤ 100000 caves form a tree. Each cave has a radiation level, 0 at
first. Answer Q ≤ 100000 queries: "I U V" raises the level of cave U by
V ≤ 10000, and "G U V" asks for the highest level on the path from U to
V.

Time limit: 3 seconds. Memory limit: 64 MB.

## Input

The first line has 1 ≤ N ≤ 100000. The next N−1 lines contain tunnel endpoints a,b in 1…N and form a tree. Next comes the number Q of queries, at most 100000, followed by Q lines. I U V adds 0 ≤ V ≤ 10000 to vertex 1 ≤ U ≤ N. G U V asks the maximum over the inclusive path between vertices 1 ≤ U,V ≤ N. All levels initially equal zero; queries are processed in order. No G queries means empty output.

## Output

The answer to every G query, one per line.

## Checking

Repository tests compare the complete output after stripping trailing whitespace only. Print the required integer answer(s) in order, each on its own line. Leading whitespace, internal spacing changes and extra tokens remain significant.

## Examples

### Example 1

Input:

```
5
1 2
1 3
3 4
3 5
9
G 2 4
I 3 9
G 2 4
I 2 12
G 4 5
G 2 5
I 3 0
G 3 3
G 1 1
```

Output:

```
0
9
9
12
9
0
```

## Solution

Heavy-light decomposition: root the tree at cave 1 and let every cave
continue its chain into the child with the largest subtree. Any path
from a cave up to the root crosses at most ⌊log₂ N⌋ + 1 chains, because each
light edge at least halves the subtree size when going down. Lay the chains out one
after another, so that every chain occupies consecutive places, and keep
a segment tree of maxima over the places.

An increase changes one leaf and the maxima above it. A path query
climbs from the end whose chain head is deeper, taking the maximum over
that chain's stretch, until both ends share a chain, and finishes with
the stretch between them. The tree is built without recursion, from a
breadth-first order, as a path of 100000 caves would overflow a
recursive search. `O((N + Q) log² N)`.

Pitfalls:

- a query from a cave to itself is that cave's level (tests 01, 02, 03);
- increases by 0 are allowed (test 04);
- a level is at most 10⁹ (10⁵ increases of 10⁴), within signed 32 bits;
  the native teaching sources retain 64-bit values, while the compact
  variants use 32-bit storage (the teaching Python uses Python integers);
- a path can split into two chains when cave 1 is internal: gen2 has
  chains of 52487 and 47513 caves, not one chain of 100000 caves.

## Optimized solutions

`1553_trees_optimized.go`. Keep the same heavy-light decomposition and iterative segment tree. Replace per-vertex adjacency slices by flat first/to/next arrays, and store links, traversal order, parents, depths, subtree sizes, chain heads, positions and maxima as int32. All indices fit because N<=100000; at most 100000 increments of 10000 bound any level by 10^9, so narrowing the old int64 maximum tree is safe. Build the rooted order and heavy chains iteratively, retaining no recursion stack. Preparation O(N), point update O(log N), path maximum O(log² N), storage O(N); byte parsing replaces Scanner.Text and strconv per token. Portable os.Stdin.Read/os.Stdout.Write and direct integer conversion use fixed 4096-byte input and output buffers. Partial writes are handled before reusing the output buffer. The original simple Accepted source is preserved.

Compared with `1553_trees.go`: time 0.203 s → 0.062 s; memory 19108 KB → 6132 KB.

Keep the iterative heavy-light decomposition and path maximum queries. Compact C++/Python versions use flat graph/DP arrays, 32-bit segment maxima and bounded input/output. With at most 100000 increases of at most 10000, a value is at most 10^9 and fits signed 32 bits. Nonnegative increases permit stopping propagation once an ancestor maximum does not change.

Java additionally reuses storage after the old meaning is dead: adjacency heads become heavy-child indices after traversal; subtree sizes become vertex positions; traversal order becomes chain heads. Chain roots are then enumerated by vertex number, never by the overwritten traversal order. After chain numbering, the edge-destination array has 2N cells and becomes the cleared segment tree. Parent and depth arrays remain intact for queries. This eliminates three N-cell allocations and a separate 2N-cell tree without overlapping live meanings. Preparation stays `O(N)`, updates `O(log N)`, path queries `O(log² N)` and storage `O(N)`. All clear HLD bases are preserved.

- `1553_trees_optimized.cpp`: 0.046 s / 5200 KB; base `1553_trees.cpp`: 0.390 s / 9584 KB; relative change: time -88.2%, memory -45.7%.
- `1553_trees_optimized.java`: 0.187 s / 6968 KB; base `1553_trees.java`: 0.203 s / 10684 KB; relative change: time -7.9%, memory -34.8%.
- `1553_trees_optimized.py`: 1.703 s / 5432 KB; base `1553_trees.py`: 2.140 s / 60768 KB; relative change: time -20.4%, memory -91.1%.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

All implementations use iterative heavy-light decomposition and a segment tree. Per-source bounds in the table are O(N) preparation, O(log N) point update and O(log² N) path query, with O(N) numeric/tree storage; whole-input readers and retained output additionally use their input/answer bytes. Compact sources use safe 32-bit levels because Q·10000 ≤ 10^9. Separate teaching versions are retained. Go has no eligible numerical rival and is covered by an individually revalidated source-bound qualitative approval of its optimized file; this does not establish a numerical rank, so its existing unresolved marker is retained. Other families have qualifying exact-source coverage, with an explicit same-language fallback for Rust.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1553_trees.cpp](1553_trees.cpp) | G++ 13.2 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.390 s | 9584 KB | 11287607 |
| [1553_trees.go](1553_trees.go) | Go 1.14 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.203 s | 19108 KB | 11287610 |
| [1553_trees.java](1553_trees.java) | Java 1.8 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.203 s | 10684 KB | 11287615 |
| [1553_trees.py](1553_trees.py) | Python 3.12 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 2.140 s | 60768 KB | 11287612 |
| [1553_trees.rs](1553_trees.rs) | Rust 1.75 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.140 s | 19664 KB | 11287616 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1553_trees_optimized.cpp](1553_trees_optimized.cpp) | G++ 13.2 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.046 s | 5200 KB | 11309316 |
| [1553_trees_optimized.java](1553_trees_optimized.java) | Java 1.8 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.187 s | 6968 KB | 11309559 |
| [1553_trees_optimized.py](1553_trees_optimized.py) | Python 3.12 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 1.703 s | 5432 KB | 11309314 |
| [1553_trees_optimized.go](1553_trees_optimized.go) \* | Go 1.14 x64 | trees | O(N) prep; O(log N) update; O(log² N) query | AC | 0.062 s | 6132 KB | 11328277 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
