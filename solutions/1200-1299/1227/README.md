# 1227. A rally route of a given length on one-way roads

[Timus 1227](https://acm.timus.ru/problem.aspx?space=1&num=1227) · difficulty 302 · graphs

Original problem from the Central Russia regional quarterfinal of the ACM ICPC 2002–2003, Rybinsk, October 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `M ≤ 100` cities and `N ≤ 10⁴` two-way roads of given lengths.
For safety every road on the rally route is driven in one direction only,
and the route may start and end anywhere along a road. Decide whether a
route of length exactly `S ≤ 2·10⁶` exists.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line gives integers `1 ≤ M ≤ 100`, `1 ≤ N ≤ 10000` and `1 ≤ S ≤ 2000000`: cities, roads and required route length. Each of the next N lines gives integers P,Q,R with `1 ≤ P,Q ≤ M` and `1 ≤ R ≤ 32000`. The road joins cities P and Q and has length R. Cities are numbered from 1; self-loops and parallel roads are not excluded. A route may start/end inside a road, but each road it uses keeps one chosen direction throughout.

## Output

`YES` or `NO`.

## Checking

Compare a single uppercase YES or NO token. Extra tokens fail.

## Examples

### Example 1

Input:

```
4 3 9
1 2 2
2 3 3
2 4 4
```

Output:

```
NO
```

### Example 2

Input:

```
2 2 15
1 2 3
1 2 5
```

Output:

```
YES
```

## Solution

If the roads contain a cycle, the route can go round it again and again
in the same direction, so any length is possible. A loop from a city to
itself, or a second road between the same two cities, is such a cycle
too. Union–find spots the first road whose ends are already connected.

Otherwise the roads form a forest. Driving a road in one direction only
means the route can never turn back, so it follows a simple path, and
because it may start and stop in the middle of a road, every length up to
the longest path is reachable. The longest path of a tree is its
diameter: from any city go to the farthest one, and from there to the
farthest again. The answer is `YES` exactly when some tree's diameter is
at least `S`. `O(N + M²)`, or `O(N + M log M)` in Python.

The O(N + M log M) bound for basic Python assumes expected amortized constant-time operations on the distance dictionaries and the visited set. Allowing linear probes gives the conservative bound O(N + M²).

Pitfalls:

- a road from a city to itself counts as a cycle;
- two roads between the same pair of cities also allow driving round
  forever;
- the forest may have several trees, and each needs its own diameter;
- a route exactly as long as the diameter is allowed.

The answers were compared with a separately written solution on 200
random maps with and without cycles, with `S` around the diameter.

The solutions retain only accepted forest edges; before the first cycle there are at most M−1, even if N is 10000. Adjacency, union–find arrays, distances, visited flags and traversal stacks therefore use O(M) live graph space, not O(N) stored roads. Simple Python/Rust additionally retain the complete input, O(I) bytes/tokens. Simple C++/Go stream bounded tokens; Java retains its current line of length H plus buffers. The Rust tree DP streams bytes and uses O(M) graph state plus recursion depth at most M. Optimized Python keeps one input line and O(M) parent/depth/order arrays, O(M+H+B) storage with I/O buffer B. Optimized Go actually reserves fixed arrays for 100 cities and 200 directed-edge slots plus recursion and 4096-byte input buffer, independent of a smaller actual M. Distinct tree traversals improve forest processing, while the stated conservative bounds also include union–find and initialization work.

## Optimized solutions

The Go, Rust and Python versions still detect cycles with union–find. In the forest, one traversal per tree finds its diameter. Each child supplies its deepest downward path. Before keeping the larger branch, combine the new branch with the best already seen at the same city. Every path through that city uses two different branches or starts at the city itself, so these sums suffice. Python records a traversal order and processes it backwards to combine child branches before their parents. Go keeps adjacency in a flat array with byte-sized vertex and edge indices. The traversal is linear in the size of the forest.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Go** — less time, less memory.
- **Python** — same time, less memory.

## Language notes

The Rust implementation of tree DP appears beside the two-sweep method as a second basic algorithm. It used less memory but took longer. Go uses compact adjacency arrays and Python processes vertices in reverse traversal order, avoiding recursion.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1227_graphs.cpp](1227_graphs.cpp) | G++ 13.2 x64 | graphs | O(N + M²) | AC | 0.015 s | 204 KB | 11283720 |
| [1227_graphs.go](1227_graphs.go) | Go 1.14 x64 | graphs | O(N + M²) | AC | 0.031 s | 1268 KB | 11283721 |
| [1227_graphs.java](1227_graphs.java) | Java 1.8 | graphs | O(N + M²) | AC | 0.093 s | 800 KB | 11283729 |
| [1227_graphs.py](1227_graphs.py) | Python 3.12 x64 | graphs | O(N + M log M) expected, O(N + M²) worst case | AC | 0.078 s | 2608 KB | 11283726 |
| [1227_graphs.rs](1227_graphs.rs) | Rust 1.75 x64 | graphs | O(N + M²) | AC | 0.015 s | 464 KB | 11283730 |
| [1227_dsu_dp.rs](1227_dsu_dp.rs) | Rust 1.75 x64 | dsu, dp | O(N + M²) | AC | 0.031 s | 212 KB | 11310397 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1227_dsu_dp_optimized.go](1227_dsu_dp_optimized.go) | Go 1.14 x64 | dsu, dp | O(N + M²) | AC | 0.015 s | 792 KB | 11310847 |
| [1227_dsu_dp_optimized.py](1227_dsu_dp_optimized.py) | Python 3.12 x64 | dsu, dp | O(N + M²) | AC | 0.078 s | 720 KB | 11310339 |
