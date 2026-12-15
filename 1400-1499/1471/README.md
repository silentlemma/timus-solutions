# 1471. Many weighted tree distances using two ancestor methods

[Timus 1471](https://acm.timus.ru/problem.aspx?space=1&num=1471) · difficulty 163 · trees

Original problem by Dmitry Zhukov, from the contest of the Ural State University and Orel State Technical University at the Petrozavodsk Summer Training Camp, August 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A tree has n vertices (1 ≤ n ≤ 50000), numbered from 0 to n − 1, and
n − 1 weighted edges (integer weights from 0 to 1000). For each of m questions
(1 ≤ m ≤ 75000) print the length of the path between two given
vertices.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains integer n. Each of the next n−1 lines contains integer endpoints u,v and integer weight w. The next line contains integer m, followed by m lines of two integer vertex indices. The edges form the stated tree and all indices are in 0..n−1.

## Output

One distance per line.

## Checking

The exact comparator normalizes CRLF/LF through text reading and removes trailing whitespace from the complete output. It preserves leading/internal whitespace and line layout; print one integer distance per query in input order.

## Examples

```
5
0 1 4
1 2 0
1 3 7
3 4 2
5
0 4
2 4
3 2
1 1
4 0
```

```
13
9
7
0
13
```

## Solution

Hang the tree from vertex 0 and store each vertex's distance to the root.
The path between a and b goes up to their lowest common ancestor, so its
length is dist(a) + dist(b) − 2·dist(lca). The ancestor comes from the
Euler tour: a depth-first walk that writes a vertex when it enters it
and again after each child. Between the first entries of a and b the
tour passes through their ancestor and nowhere higher, so the ancestor
is the shallowest vertex on that stretch. A sparse table of minima over
stretches of length 2^k answers that with two overlapping lookups.
`O(n log n)` to build, `O(1)` per question.

Pitfalls:

- a path of 50000 vertices is too deep for recursion in most languages,
  so the walk keeps its own stack (gen3);
- vertex 0 may be a leaf, and edges come in either direction (test 03);
- a single vertex has no edges at all, and a question may name the same
  vertex twice (test 02).

## Optimized solutions

The compact versions use heavy paths instead of Euler-range minima. A breadth-first order supplies parents, depths and root distances without recursion; it still stores an O(n) order/queue. Sum subtree sizes in reverse order and select a maximum-size child as heavy. Each vertex records its chain head. For a query, jump from the deeper chain head to its parent until the heads coincide, then choose the shallower vertex as the ancestor. Crossing a light edge at least doubles subtree size in the upward direction, so there are O(log n) jumps. Preprocessing is O(n), total query work O(m log n), and graph/chain storage O(n).

C++, Go and Java use bounded four-KiB integer readers; Java replaces StreamTokenizer. Rust likewise streams from a bounded reader rather than retaining a complete input String and stores distances in i32. Python reads four-KiB chunks, releases adjacency after preprocessing and writes batches of at most1024 answers. Its retained chain arrays still require O(n) space. Root distances are at most49999000; even the unreduced sum of two such values fits signed32bits. All programs compute data from input, with no pregenerated sequence.

Each family has one retained optimized heavy-path implementation. The extra Go Euler/packed-adjacency adapter is privately archived: readable Euler implementations remain in all five languages, while heavy-path Go is better in both recorded metrics. C++, Go, Java and Python improve both paired metrics relative to their own readable bases. Rust has equal displayed time and lower memory. Exact paired receipts are only in the tables.

## Language notes

Euler sparse tables use O(n log n) graph/RMQ storage and O(1) query work; heavy paths trade O(log n) queries for O(n) preprocessing/storage. Add physical input bytes for read-all readers and output characters for accumulated answers: readable Rust retains both, readable Python collects answers, and compact Python bounds output batches. A breadth-first queue is explicit O(n) storage, even though no recursive or depth-first stack is used.

All five families have source-matched qualifying implementations under the shared [rating criteria](../../RATING_CRITERIA.md). Readable alternatives remain useful without meeting the fast target. Memory is excluded only strictly below1024KB. `tests/test_distances.py` independently follows unique paths by breadth-first search for every stored query, including the own example; complete compiler suites also run all generated maximum-size trees.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1471_trees.cpp](1471_trees.cpp) | G++ 13.2 x64 | trees | O(n log n + m) | AC | 0.218 s | 9772 KB | 11286556 |
| [1471_trees.go](1471_trees.go) | Go 1.14 x64 | trees | O(n log n + m) | AC | 0.250 s | 24328 KB | 11307211 |
| [1471_trees.java](1471_trees.java) | Java 1.8 | trees | O(n log n + m) | AC | 0.187 s | 18492 KB | 11307212 |
| [1471_trees.py](1471_trees.py) | Python 3.12 x64 | trees | O(n log n + m) | AC | 0.937 s | 44300 KB | 11307213 |
| [1471_trees.rs](1471_trees.rs) | Rust 1.75 x64 | trees | O(n log n + m) | AC | 0.046 s | 22180 KB | 11286571 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1471_trees_bfs_optimized.cpp](1471_trees_bfs_optimized.cpp) | G++ 13.2 x64 | trees, bfs | O(n + m log n) | AC | 0.062 s | 4408 KB | 11307214 |
| [1471_trees_bfs_optimized.go](1471_trees_bfs_optimized.go) | Go 1.14 x64 | trees, bfs | O(n + m log n) | AC | 0.078 s | 9388 KB | 11307215 |
| [1471_trees_bfs_optimized.java](1471_trees_bfs_optimized.java) | Java 1.8 | trees, bfs | O(n + m log n) | AC | 0.171 s | 12544 KB | 11307216 |
| [1471_trees_bfs_optimized.py](1471_trees_bfs_optimized.py) | Python 3.12 x64 | trees, bfs | O(n + m log n) | AC | 0.359 s | 25332 KB | 11307218 |
| [1471_trees_bfs_optimized.rs](1471_trees_bfs_optimized.rs) | Rust 1.75 x64 | trees, bfs | O(n + m log n) | AC | 0.046 s | 8436 KB | 11307219 |
