# 1106. Splitting a graph so that every vertex has a neighbour on the other side

[Timus 1106](https://acm.timus.ru/problem.aspx?space=1&num=1106) · difficulty 74 · bfs

Original problem by Dmitry Filimonenkov, from the Tetrahedron Team Contest, May 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

An undirected graph has `N ≤ 100` vertices, and every vertex has at
least one neighbour. Split the vertices into two groups so that every
vertex has a neighbour in the other group. Print `0` if this is
impossible.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`, then `N` lines: line `i` lists the neighbours of vertex `i` and ends
with `0`. The lists are symmetric.

Vertices are numbered from 1 to N; 0 is only the list terminator.

## Output

The size of the first group, then its vertices on the second line,
separated by single spaces.

## Checking

The local checker requires a count line followed by a team line with single spaces between IDs; it ignores whitespace at line ends and blank trailing lines. It verifies distinct IDs, the stated size, and an opposite-team neighbor for every vertex.

## Examples

### Example 1

Input:

```
8
2 3 0
1 3 0
1 2 4 0
3 0
6 8 0
5 7 0
6 8 0
5 7 0
```

Output:

```
4
1 4 5 7
```

## Solution

A split always exists, so `0` is never printed. Run a BFS from every
vertex not yet reached and put each vertex in the group given by the
parity of its depth in the BFS tree. A non-root vertex is on the other
side from its parent; a root has at least one neighbour, and that
neighbour is its child in the tree, at depth 1. Only tree edges matter,
so odd cycles do no harm. `O(N + M)` for `M` friendships.

All versions store O(N+M) adjacency entries, sides and queue cells;
byte-sized entries reduce constants without changing this bound.
Simple Rust retains its I-byte input String. Simple Python retains the
split tokens during BFS; the original I-byte read result overlaps those
tokens only during splitting and is then released. Optimized Python retains only the current input
line and its split tokens. Stored group IDs use O(N) words; collected
output strings add P bytes, at most O(N log(N+1)) for vertex labels.
Fixed streaming I/O buffers are additional constant storage.

Pitfalls:

- this is not a bipartite check: a triangle cannot be 2-coloured
  properly, yet it splits fine as one vertex against two;
- the graph can have several components, and each needs its own BFS
  root.

The manifest includes stored graphs and four generated shapes: random friendships, pairs with a triple, stars and a path. Its custom checker validates the actual partition on each case, including an opposite-side neighbor for every vertex; it does not demand one particular BFS partition.

## Optimized solutions

The Go and Java alternatives parse input manually from bounded buffers and store neighbors as bytes, since there are at most 100 vertices. BFS uses an array as the queue. A side value of 1 or 2, with 0 for an unseen vertex, combines visitation and group assignment. Java first collects a vertex's neighbors into n bytes, then copies the used prefix: each of the other n-1 vertices occurs at most once in a list.

The Python alternative parses one input line at a time, stores adjacency and side marks in bytearrays, and traverses a plain list as its BFS queue. The readable implementation remains separate.

## Language notes

- Rust takes each list with `take_while` on a shared token iterator.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1106_bfs.cpp](1106_bfs.cpp) | G++ 13.2 x64 | bfs | O(N + M) | AC | 0.015 s | 272 KB | 11279182 |
| [1106_bfs.go](1106_bfs.go) | Go 1.14 x64 | bfs | O(N + M) | AC | 0.031 s | 1480 KB | 11279183 |
| [1106_bfs.java](1106_bfs.java) | Java 1.8 | bfs | O(N + M) | AC | 0.125 s | 748 KB | 11279185 |
| [1106_bfs.py](1106_bfs.py) | Python 3.12 x64 | bfs | O(N + M) | AC | 0.093 s | 964 KB | 11279184 |
| [1106_bfs.rs](1106_bfs.rs) | Rust 1.75 x64 | bfs | O(N + M) | AC | 0.031 s | 296 KB | 11279186 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1106_bfs_optimized.go](1106_bfs_optimized.go) | Go 1.14 x64 | bfs | O(N + M) | AC | 0.031 s | 948 KB | 11303554 |
| [1106_bfs_optimized.java](1106_bfs_optimized.java) | Java 1.8 | bfs | O(N + M) | AC | 0.093 s | 420 KB | 11303555 |
| [1106_bfs_optimized.py](1106_bfs_optimized.py) | Python 3.12 x64 | bfs | O(N + M) | AC | 0.078 s | 548 KB | 11303707 |
