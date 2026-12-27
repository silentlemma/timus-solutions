# 1416. Confidential

[Timus 1416](https://acm.timus.ru/problem.aspx?space=1&num=1416) · difficulty 385 · graphs

Original problem by Den Raskovalov, from the Ural State University Championship, October 29, 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A connected graph has n vertices (2 ≤ n ≤ 500) and m edges with costs
from 0 to 1000, at most one edge between any two vertices. Print the
cost of a minimum spanning tree and the cost of the next spanning tree
in order of cost (which may be equal to the first), or −1 if there is
no other spanning tree.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

The first line contains integers n and m, the counts of vertices and undirected edges, 2≤n≤500 and 1≤m≤n(n−1)/2. Each of the next m lines contains integer endpoints a,b in 1..n and integer cost w in 0..1000. There are no loops or parallel edges, and the graph is connected.

## Output

"Cost: " and the first cost, then "Cost: " and the second.

## Checking

The repository compares the complete output exactly after normalizing CRLF/LF line endings and removing trailing whitespace: two lines, Cost: followed by the first and second tree costs. Capitalization, the colon, the following space and the interior newline matter. The second cost may equal the first; use -1 only when no distinct second spanning tree exists.

## Examples

### Example 1

Input:

```
5 7
1 2 3
2 3 3
3 4 3
4 5 3
5 1 3
1 3 1
3 5 1
```

Output:

```
Cost: 8
Cost: 8
```

### Example 2

Input:

```
4 3
1 4 0
2 4 5
3 2 2
```

Output:

```
Cost: 7
Cost: -1
```

## Solution

Fix the minimum spanning tree T chosen by Prim. Adding any edge e outside T creates a cycle; remove a heaviest edge h on the tree path between its endpoints. This gives a distinct tree of cost `weight(T) + w(e) - w(h)`. Minimize this value over all outside edges. If there are none, the graph itself is a tree and the second cost is -1.

Why is this sufficient for this particular T? Let U be a cheapest spanning tree different from T and choose an edge e in U but outside T. Removing e cuts U into two parts. The path in T between its endpoints crosses that cut through some edge f, so `U - e + f` is a spanning tree. Minimality of T gives `weight(T) + w(e) - w(f) <= weight(U)`. Since h is heaviest on the path, replacing f by h makes the candidate no larger. Every candidate is a tree different from T, so its minimum is exactly the cost of U. This includes zero-increase exchanges when several minimum trees tie.

With up to 500 vertices, Prim's algorithm on the cost matrix takes
O(n²). The heaviest edge on every tree path comes for free: when vertex
v joins through parent p with edge cost c, for each vertex u already in
the tree heaviest(u, v) = max(heaviest(u, p), c). `O(n² + m)`.

Pitfalls:

- the second tree may cost the same as the first (test 01);
- a graph that is itself a tree has no second tree (tests 02, 03, gen2);
- costs can be 0 (tests 04, 06).

## Optimized solutions

Compact C++ and Rust keep the same Prim and maximum-tree-edge recurrence in two flat 16-bit matrices. The absent-edge sentinel is greater than every legal weight. When a chosen edge joins the tree, both endpoints are settled; marking that edge absent cannot change later Prim relaxations. The final matrix scan therefore sees exactly non-tree edges. A zero extra cost is optimal and permits an early exit. This removes the separate edge list and tree-membership matrix. Both spanning-tree totals and candidate costs fit signed 32-bit integers under n <= 500 and weights <= 1000.

C++ refills a 16384-byte input buffer. Rust reads all input bytes and parses decimal tokens directly, retaining O(I) input storage for I input bytes. Their algorithmic state is O(n²); total Rust storage is O(n² + I). Time, including input, is O(n² + m + I). Rust uses the ordinary main entry point and standard output.

Optimized Go keeps the readable graph structures but uses an 8192-byte refillable input buffer and specialized integer conversion/output. It retains O(n² + m) algorithmic storage with bounded normal-token input workspace.

The selected C++ and Go receipts improve both recorded metrics relative to their basics. Rust ties the basic time after the shared timer floor and uses less memory, satisfying the applicable limit. These paired measurements include judge noise and do not isolate the effect of one code change. Readable Java and Python already qualify; basic Go and Rust remain for teaching but miss the relevant memory checks. The retained C++ base provides the readable exchange algorithm. No identical fast copies are needed.

## Language notes

The basic implementations retain weight, heaviest-path and tree-membership matrices, an edge list and O(n) Prim state, using O(n² + m) algorithmic storage. Whole-input readers also retain input text or tokens; accumulated output is only two bounded integers. Compact C++ uses bounded input buffering, while compact Rust additionally retains I input bytes. All versions compute answers from the current graph rather than from offline tables.

Apply the shared [rating criteria](../../../docs/RATING_CRITERIA.md) to the exact source and compiler. Current Accepted identifiers and paired time/memory measurements appear only in the tables.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1416_graphs.cpp](1416_graphs.cpp) | G++ 13.2 x64 | graphs | O(n^2 + m) | AC | 0.187 s | 3448 KB | 11286111 |
| [1416_graphs.go](1416_graphs.go) | Go 1.14 x64 | graphs | O(n^2 + m) | AC | 0.203 s | 10568 KB | 11286112 |
| [1416_graphs.java](1416_graphs.java) | Java 1.8 | graphs | O(n^2 + m) | AC | 0.109 s | 8164 KB | 11286114 |
| [1416_graphs.py](1416_graphs.py) | Python 3.12 x64 | graphs | O(n^2 + m) | AC | 0.39 s | 44108 KB | 11328275 |
| [1416_graphs.rs](1416_graphs.rs) | Rust 1.75 x64 | graphs | O(n^2 + m) | AC | 0.015 s | 9656 KB | 11286115 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1416_graphs_optimized.cpp](1416_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(n^2 + m) | AC | 0.015 s | 1132 KB | 11310409 |
| [1416_graphs_parsing_implementation_optimized.go](1416_graphs_parsing_implementation_optimized.go) | Go 1.14 x64 | graphs, parsing, implementation | O(n^2 + m) | AC | 0.046 s | 8900 KB | 11331024 |
| [1416_graphs_implementation_optimized.rs](1416_graphs_implementation_optimized.rs) | Rust 1.75 x64 | graphs, implementation | O(n^2 + m) | AC | 0.015 s | 3156 KB | 11345900 |
