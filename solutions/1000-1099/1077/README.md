# 1077. The most tours that each own a road

[Timus 1077](https://acm.timus.ru/problem.aspx?space=1&num=1077) · difficulty 396 · bfs, graphs

Original problem by Nguyen Xuan My (converted by Dinh Quang Hiep and Tran Nam Trung), from the third contest at the Department of Mathematics and Informatics, College of Natural Sciences, Vietnam National University, Hanoi.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`N` cities (`1 ≤ N ≤ 200`) are joined by `M` two-way roads, at most one
between two cities. A tour visits `K > 2` different cities in a cycle.
Make as many tours as possible such that each tour has a road that no
other tour uses. Print their number `T` and the tours.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N` and `M`, then `M` lines with the two cities of a road. City labels are the integers 1 through N.

## Output

`T`, then `T` lines, each with `K` and the `K` cities of a tour in order.

## Checking

Output integers use ASCII decimal digits with an optional sign. The checker rejects underscores and non-ASCII digits before conversion; `python tests/test_checker.py` exercises these cases and accepts the stored valid answer. Line breaks are checked after newline normalization. A leading blank line or a record separator in place of a newline is rejected. Trailing whitespace is ignored.

Any valid set of tours is accepted. The checker verifies that `T` is the
largest possible, that every tour is a cycle of more than two different
cities joined by roads, and that every tour has a road used by no other
tour.

## Examples

### Example 1

Input:

```
6 7
1 2
2 3
3 1
3 4
4 5
5 6
6 3
```

Output:

```
2
3 1 2 3
4 3 4 5 6
```

## Solution

Think of the tours as vectors over `GF(2)` with one coordinate per road.
A tour that owns a road is the only one with a 1 in that coordinate, so
no combination of the others can give it: the tours are linearly
independent. Cycles live in the cycle space of the graph, whose dimension
is `M − N + C` for `C` connected components, so `T ≤ M − N + C`.

That bound is reached by the fundamental cycles of a spanning forest.
Each road outside the forest, together with the forest path between its
ends, forms a cycle, and that road belongs to no other such cycle. There
are exactly `M − (N − C)` such roads. A breadth-first forest keeps the
paths short. To list a cycle, lift the deeper end to the depth of the
other, then lift both until they meet. `O(N + M + total output)`.

The bases store O(N+M) graph/forest words. If Q vertex entries are
printed across all tours, retained Go tour arrays add O(Q) words;
C++/Java/Python/Rust accumulate output of P bytes and add O(P) storage.
Temporary paths and BFS queues use O(N). Retained input text adds I
bytes where read in full. Matrix alternatives use O(N^2+N) algorithmic
space and stream tours through bounded writers, without retaining all
tours. Their fixed-capacity arrays reserve for the allowed maximum N.

Pitfalls:

- the graph may be disconnected or have isolated cities, so the forest is
  grown from every city not yet reached;
- a tree or an empty graph gives `T = 0` and no further lines;
- with all 19 900 roads among 200 cities there are 19 701 tours; their
  large output requires accounting for retained answers or streaming buffers.

The checker computes `M − N + C` with a disjoint-set union and checks
every tour independently of the solutions.

## Optimized solutions

Optimized Rust stores the roads in a byte matrix and marks forest edges during breadth-first search. Every remaining road forms a fundamental cycle with its tree path. Two reusable arrays hold the paths to the common ancestor, and a buffered writer emits each cycle immediately. Matrix scans cost O(N²), plus the output size, and algorithmic storage is O(N²+N). The readable Go implementation already qualifies and remains the only Go variant. Other qualifying basics also remain without copies.

## Language notes

These notes describe the simple implementations.

- Python reads all numbers at once and pairs them with slices;
  `zip(rest[0::2], rest[1::2])` gives the roads.
- Java reads with `StreamTokenizer` and collects the output in a
  `StringBuilder`.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1077_bfs.cpp](1077_bfs.cpp) | G++ 13.2 x64 | bfs | O(N + M + output) | AC | 0.015 s | 304 KB | 11278981 |
| [1077_bfs.go](1077_bfs.go) | Go 1.14 x64 | bfs | O(N + M + output) | AC | 0.015 s | 2400 KB | 11278982 |
| [1077_bfs.java](1077_bfs.java) | Java 1.8 | bfs | O(N + M + output) | AC | 0.140 s | 2716 KB | 11278984 |
| [1077_bfs.py](1077_bfs.py) | Python 3.12 x64 | bfs | O(N + M + output) | AC | 0.109 s | 2524 KB | 11278983 |
| [1077_bfs.rs](1077_bfs.rs) | Rust 1.75 x64 | bfs | O(N + M + output) | AC | 0.031 s | 804 KB | 11278986 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1077_bfs_optimized.rs](1077_bfs_optimized.rs) | Rust 1.75 x64 | bfs | O(N² + output) | AC | 0.015 s | 228 KB | 11310559 |
