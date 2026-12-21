# 1320. Graph Decomposition

[Timus 1320](https://acm.timus.ru/problem.aspx?space=1&num=1320) · difficulty 283 · dsu

Original problem: idea by Alexander Petrov, prepared by Alexander Petrov and Leonid Volkov, from the Eighth Ural Team Student Programming Championship, Yekaterinburg, March 11–16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A simple graph has an even number of edges, from 2 to 1050, on vertices
numbered from 1 to 1000. Decide whether its edges can be split into
pairs of adjacent edges, that is, edges with a common vertex.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The edges, each as a pair of vertex numbers, until the end of input.
There are no loops and no repeated edges.

## Output

1 if such a split exists, otherwise 0.

## Checking

Compare the single integer answer as a token. Surrounding whitespace is ignored.

## Examples

### Example 1

Input:

```
10 12
12 14
14 16
16 18
18 20
20 10
```

Output:

```
1
```

### Example 2

Input:

```
10 12
12 14
14 10
16 18
18 20
20 16
```

Output:

```
0
```

## Solution

Two adjacent edges always lie in the same connected component, so every
component needs an even number of edges. That is also enough: a
connected graph with an even number of edges can always be split. Take
a depth-first search tree and handle the vertices from the deepest up.
At a vertex v, pair the still free edges at v other than the one to its
parent; if one is left over, pair it with the edge to the parent,
otherwise the parent edge stays free for the parent. Every vertex but
the root leaves no free edges below it, and at the root the free edges
are paired among themselves, which works because the total is even.

So the answer only needs the number of edges in each component. A
disjoint set union over the vertices keeps it at each root: joining two
components adds their counts, and every edge adds one.
Finally, check that every root has an even count. Here V is the vertex
range and M is the number of edges. Roots are linked without rank or
size balancing, so path halving gives a safe total bound of
`O(V + M log V)`, including initialization and the final root scan.

Pitfalls:

- An even total need not mean even components: two separate triangles give 0 (tests 02 and 06), as does a triangle and a separate edge (test 10);
- the number of edges is not given, the input simply ends;
- two triangles sharing a vertex form one component of six edges and
  can be split (test 07).

An independent spanning-forest construction pairs adjacent edges in every component with an even number of edges or identifies a component with an odd number of edges. It agrees with exhaustive pairing search on all 31 nonempty subgraphs of K4 with an even number of edges and 456 seeded small simple graphs. Both the basic Python main function and the optimized decomposable function were checked on all 487 graphs. The full optimized program, including direct I/O and immediate exit, also passed the repository tests on Python 3.12.

## Optimized solutions

Store only the parity of the number of edges at each component root. An internal edge toggles one bit. A joining edge combines the two old bits with XOR and then toggles the result. The test passes exactly when no odd component remains.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Java** — less time, less memory.
- **Python** — less time, more memory.
- **Go** — same time, less memory.
- **Rust** — same time, less memory.

## Language notes

Go and Rust use narrow parent indices. Java encodes parity in the root entry. Python combines size and parity in a negative root value, uses path splitting (redirect each visited vertex to its grandparent and advance to its old parent) and union by size and counts odd components. With V vertices, M edges and I input bytes, Python uses O(V+I) storage and O(I+(V+M)α(V)) amortized time, including tokenization.

Optimized Python writes the two answer bytes directly to file descriptor 1 without buffering them in a text stream. Calling `_exit(0)` then avoids normal interpreter cleanup and skips exit handlers. The measured time includes both the DSU and I/O changes.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1320_dsu.cpp](1320_dsu.cpp) | G++ 13.2 x64 | dsu | O(V + M log V) | AC | 0.015 s | 184 KB | 11284943 |
| [1320_dsu.go](1320_dsu.go) | Go 1.14 x64 | dsu | O(V + M log V) | AC | 0.015 s | 1112 KB | 11284944 |
| [1320_dsu.java](1320_dsu.java) | Java 1.8 | dsu | O(V + M log V) | AC | 0.109 s | 420 KB | 11284946 |
| [1320_dsu.py](1320_dsu.py) | Python 3.12 x64 | dsu | O(V + M log V) | AC | 0.093 s | 656 KB | 11284945 |
| [1320_dsu.rs](1320_dsu.rs) | Rust 1.75 x64 | dsu | O(V + M log V) | AC | 0.015 s | 264 KB | 11284947 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1320_dsu_optimized.java](1320_dsu_optimized.java) | Java 1.8 | dsu | O((V+M) log V) amortized; O(V) storage | AC | 0.093 s | 408 KB | 11310097 |
| [1320_dsu_optimized.py](1320_dsu_optimized.py) | Python 3.12 x64 | dsu | O((V+E) alpha(V)) amortized; O(V+I) storage | AC | 0.078 s | 816 KB | 11344052 |
| [1320_dsu_optimized.go](1320_dsu_optimized.go) | Go 1.14 x64 | dsu | O(EV+V) time; O(V) space | AC | 0.015 s | 336 KB | 11325655 |
| [1320_dsu_optimized.rs](1320_dsu_optimized.rs) | Rust 1.75 x64 | dsu | O(EV+V) time; O(V) space | AC | 0.015 s | 68 KB | 11325501 |
