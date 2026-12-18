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

Any valid set of tours is accepted. The checker verifies that `T` is the
largest possible, that every tour is a cycle of more than two different
cities joined by roads, and that every tour has a road used by no other
tour.

## Examples

### Example 1

Input:

```
5 7
1 2
1 3
1 4
2 4
2 3
3 4
5 4
```

Output:

```
3
3 2 1 4
3 2 1 3
3 3 1 4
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
- with all 19 900 roads among 200 cities there are 19 701 tours, so the
  output is built in one buffer.

The checker computes `M − N + C` with a disjoint-set union and checks
every tour independently of the solutions.

## Optimized solutions

Go and Rust store roads in a byte matrix, marking forest edges during breadth-first search. Each remaining road closes one fundamental cycle with its tree path. Two reusable arrays collect the endpoints' paths to their common ancestor, and each cycle is written immediately through buffered output. Matrix scans take O(N²) time, plus the output size.

The accepted Go 1.14 x64 run takes 0.031 s versus 0.015 s for the base and uses 984 KB versus 2400 KB.

The cached audit confirms all retained bases under the shared
[rating criteria](../../RATING_CRITERIA.md): C++/Rust below 1 MiB compare
time only, Go/Java pass both ordinary ranks, and Python passes both
exact-compiler small-cohort reference metrics. The distinct optimized
Go/Rust sources below 1 MiB qualify by time. Reuse qualifying bases
without duplicate files and keep teaching rows unstarred.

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
| [1077_bfs_optimized.go](1077_bfs_optimized.go) | Go 1.14 x64 | bfs | O(N² + output) | AC | 0.031 s | 984 KB | 11310535 |
| [1077_bfs_optimized.rs](1077_bfs_optimized.rs) | Rust 1.75 x64 | bfs | O(N² + output) | AC | 0.015 s | 228 KB | 11310559 |
