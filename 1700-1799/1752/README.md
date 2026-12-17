# 1752. Tree 2

[Timus 1752](https://acm.timus.ru/problem.aspx?space=1&num=1752) · difficulty 259 · graphs

Original problem by Petr Lezhankin, from the Ufa SATU Contest at the Petrozavodsk summer training camp, August 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

In a tree of n vertices, the distance between two vertices is the
number of edges on the path between them. For each query, a vertex v
and a number d, find a vertex at distance exactly d from v.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

The first line gives n (1 ≤ n ≤ 20000) and q (1 ≤ q ≤ 50000). Each of the next n − 1 lines gives the two endpoints of an edge, numbered from 1 to n. Each of the following q lines contains a query v d (1 ≤ v ≤ n, 0 ≤ d ≤ n).

## Output

Print q lines in query order. Each gives any vertex at distance d from v or 0 if no such vertex exists.

## Checking

The semantic checker requires exactly q integer tokens in 0..n. If the reference token is zero, the contestant must also give zero: the checker trusts reference impossibility instead of proving it independently. Otherwise it checks a nonzero answer by a separately built LCA distance table. Any vertex at the required distance is valid; whitespace and alternative witnesses are allowed, extra tokens fail. Independent local BFS/diameter checks validate reference feasibility separately.

## Examples

### Example 1

Input:

```
7 8
1 2
2 3
3 4
2 5
5 6
5 7
2 0
2 3
4 4
1 2
3 2
6 3
7 1
5 7
```

Output:

```
2
0
6
5
1
1
5
0
```

## Solution

Fix a diameter of the tree, a longest path with endpoints a and b.
For each vertex v, at least one of a and b is farthest from v.
Which endpoint works can depend on v. So if a vertex at
distance d exists, then one of the two ends, a or b, is at distance at
least d, and the path from v towards it passes a vertex at distance
exactly d.

Project any vertex u onto the diameter a–b at y. Its distance from y cannot exceed either distance from y to an endpoint, or a longer path would exist. If v projects at x and y is on the x–b side, going via x and y shows dist(v,u) ≤ dist(v,b). For y on the other side use a. This also covers x = y, even when the branches share edges.

The ends are found the usual way: the deepest vertex seen from vertex
1 is a, and the deepest vertex seen from a is b. Walking the tree from
a root in depth-first order, the current path from the root is kept in
an array by depth. When the walk reaches v at depth h, every query at v
with d ≤ h that is still unanswered is answered by the vertex at depth
h − d on that path. Three walks, from 1, from a and from b, answer every
query that has an answer; the rest get 0. Time and space are `O(n + q)`.

In our example the third query may return 6 or 7: both are four edges from vertex 4. Query (2,0) returns 2; no vertex is three edges from 2 or seven edges from 5, so those answers are zero.

Pitfalls:

- skip all whitespace before each integer, including the leading tab
  in test 06; otherwise a valid query can be read as vertex 0;
- a query with d = 0 is answered by v itself;
- a path of 20000 vertices is too deep for recursion in some languages,
  so the walk uses its own stack;
- the queries are many, so they are grouped by vertex rather than
  answered by a walk each.

## Optimized solutions

C++, Go and Rust store adjacency links, query links and paths in unsigned 16-bit cells. Vertex IDs and distances are at most 20000, directed edge IDs at most 39998 and query IDs at most 50000. Zero terminates a list and 65535 is distinct from every legal depth. The arrays take O(n+q) space. C++ and Go refill bounded input buffers. Rust also retains the input text, adding O(I) for I bytes.

Python keeps adjacency lists for fast iteration and packs query links, distances and answers into unsigned 16-bit arrays. A breadth-first search from 1 finds a diameter endpoint without processing queries. Two iterative depth-first searches then use the path indexed by depth. The first links only unanswered queries back into each vertex list for the second. Each query is visited at most twice. Time and storage are O(n+q) for the tree and queries, plus O(I) for splitting the input.

## Language notes

The optimized C++, Python and Rust versions used less time and memory. Go used less memory at the same recorded time. For Go and Rust, which lack comparable submissions, the assessment uses the C++ algorithm and local tests. Basic Java meets its target. The checker allows different valid vertices.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1752_graphs.cpp](1752_graphs.cpp) | G++ 13.2 x64 | graphs | O(n + q) | AC | 0.109 s | 1500 KB | 11342708 |
| [1752_graphs.go](1752_graphs.go) | Go 1.14 x64 | graphs | O(n + q) | AC | 0.046 s | 6852 KB | 11342709 |
| [1752_graphs.java](1752_graphs.java) | Java 1.8 | graphs | O(n + q) | AC | 0.125 s | 3736 KB | 11342710 |
| [1752_graphs.py](1752_graphs.py) | Python 3.12 x64 | graphs | O(n + q) | AC | 0.328 s | 21336 KB | 11342712 |
| [1752_graphs.rs](1752_graphs.rs) | Rust 1.75 x64 | graphs | O(n + q) | AC | 0.046 s | 4164 KB | 11342713 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1752_graphs_optimized.cpp](1752_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(N+Q) | AC | 0.031 s | 376 KB | 11342597 |
| [1752_graphs_optimized.go](1752_graphs_optimized.go) | Go 1.14 x64 | graphs | O(N+Q) | AC | 0.046 s | 1756 KB | 11308205 |
| [1752_graphs_optimized.py](1752_graphs_optimized.py) | Python 3.12 x64 | graphs | O(N+Q) | AC | 0.203 s | 12128 KB | 11342442 |
| [1752_graphs_optimized.rs](1752_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(N+Q) | AC | 0.031 s | 2124 KB | 11308207 |
