# 1080. Colouring a map with two colours

[Timus 1080](https://acm.timus.ru/problem.aspx?space=1&num=1080) · difficulty 186 · bfs, graphs, dsu

Original problem by Emil Kelevedzhiev, from the Informatics Tournament of the Winter Mathematical Festival, Varna 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A map has `N` countries (`0 < N < 99`); every country can be reached
from every other one by crossing borders. Colour the countries red (0)
and blue (1) so that neighbours always differ, with country 1 red. Print
the colours as one string of digits, or `-1` if it cannot be done.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`, then `N` lines: line `i` lists the neighbours of country `i` with
larger numbers and ends with 0.

## Output

Print one line of N digits without separators. Digit i gives the colour of country i. If impossible, print `-1`.

## Checking

The checker compares tokens. Connectivity and the fixed first colour make a valid answer unique. Cases include a single country, odd and even cycles, a path through 98 countries and a complete bipartite graph.

## Examples

### Example 1

Input:

```
4
3 0
3 4 0
0
0
```

Output:

```
0011
```

## Solution

Store each of the E borders in both directions. Run BFS from country 1 with colour 0, assigning each new neighbour the opposite colour. Every assignment is forced along the path from 1. An edge between equal colours therefore proves impossibility. Otherwise all edges are satisfied and connectivity ensures that every country receives a colour. Time and space are O(N + E).

## Optimized solutions

C++, Go and Java can process borders as they arrive. A disjoint-set forest stores the XOR of each colour with its parent's colour. Path compression accumulates these bits, so after a lookup the bit is relative to the root. Endpoints in one set must have different bits. For different sets link the smaller root under the larger with parity `p[u] XOR p[v] XOR 1`. Finally XOR every root-relative bit with that of country 1. With union by size and path compression, total time is O((N+E) α(N)) amortized and space is O(N).

The second Rust BFS uses buffered native I/O with the same O(N + E) bounds.

## Language notes

With the 0.015 s timing floor, C++ and Go use less memory at equal time. Java and Rust record lower time and memory, though a one-tick difference alone is inconclusive. The Python BFS already meets the target.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1080_bfs.cpp](1080_bfs.cpp) | G++ 13.2 x64 | bfs | O(N + E) | AC | 0.001 s | 284 KB | 11279001 |
| [1080_bfs.go](1080_bfs.go) | Go 1.14 x64 | bfs | O(N + E) | AC | 0.031 s | 1364 KB | 11279002 |
| [1080_bfs.java](1080_bfs.java) | Java 1.8 | bfs | O(N + E) | AC | 0.125 s | 5556 KB | 11279004 |
| [1080_bfs.py](1080_bfs.py) | Python 3.12 x64 | bfs | O(N + E) | AC | 0.078 s | 816 KB | 11279003 |
| [1080_bfs.rs](1080_bfs.rs) | Rust 1.75 x64 | bfs | O(N + E) | AC | 0.031 s | 296 KB | 11279005 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1080_dsu_optimized.cpp](1080_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O((N+E) α(N)) | AC | 0.015 s | 104 KB | 11308353 |
| [1080_dsu_optimized.java](1080_dsu_optimized.java) | Java 1.8 | dsu | O((N+E) α(N)) | AC | 0.078 s | 348 KB | 11308358 |
| [1080_dsu_optimized.go](1080_dsu_optimized.go) | Go 1.14 x64 | dsu | O((N+E) α(N)) | AC | 0.031 s | 780 KB | 11309360 |
| [1080_implementation_parsing_optimized.rs](1080_implementation_parsing_optimized.rs) | Rust 1.75 x64 | bfs, parsing | O(N + E) | AC | 0.015 s | 176 KB | 11331107 |
