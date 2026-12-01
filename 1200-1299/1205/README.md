# 1205. The fastest way across town on foot and by subway

[Timus 1205](https://acm.timus.ru/problem.aspx?space=1&num=1205) · difficulty 234 · graphs

Original problem by Alexander Klepinin, from the Ural State University Team Contest, March 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

You can walk anywhere at one speed or ride the subway at a speed at
least as high, between `2 ≤ N ≤ 200` stations joined by up to 400
straight two-way links; trains can be boarded, left and changed only at
stations, at no cost in time. Find the fastest way from point A to point
B and the stations it passes through.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The two real speeds satisfy 0.5 ≤ walking speed ≤ subway speed ≤ 10000. Then comes integer N, 2 ≤ N ≤ 200, and N coordinate pairs for stations numbered 1..N. Each undirected connection is listed once as two station numbers; there are at most 400 connections, ended by 0 0. The final two coordinate pairs are A and B.

## Output

The least time, accurate to `10⁻⁶`, then the number of stations on the
route followed by the stations in the order they are visited.

## Checking

The repository checker reads tokens, validates the route count and station IDs, recomputes its travel time, and compares both the printed time and reference optimum with tolerance 10⁻⁶·max(1, reference time). Linked station pairs use subway speed, other segments walking speed. A different optimal route is allowed; the checker obtains the optimum from the reference output, not from literal route equality.

- `1205_graphs_optimized.java` (Java 1.8): 13 repository cases; 77 additional source-bound comparisons.

- `1205_graphs_optimized.py` (PyPy 3.10 x64): 13 repository cases.

- `1205_graphs_optimized.rs` (Rust 1.75 x64): 13 repository cases; 77 additional source-bound comparisons.

## Examples

### Example 1

Input:

```
2 8
4
0 0
4 0
6 0
14 0
1 2
3 4
0 0
-1 0
15 0
```

Output:

```
3.5000000
4 1 2 3 4
```

## Solution

Make a complete graph on the stations, A and B: between any two points
the cost is the walking time, except between linked stations, where it is
the riding time; riding is never slower over the same straight line.
Dijkstra's algorithm on this dense graph of `N + 2` nodes, picking the
next node by a linear scan, gives the least time, and the predecessors
give the route; the stations on it are the route without A and B.
`O(N²)`.

Pitfalls:

- the route can be empty: with equal speeds, or when no subway trip
  helps, the answer is to walk straight and print `0` stations;
- walking between two stations is allowed and can be part of the best
  route, for example to change to another line nearby;
- the list of links can be empty, with `0 0` right after the stations.

The routes were compared with a separately written solution on 200
random cities and on every test, using the checker in both directions.

## Optimized solutions

Every base stores Boolean subway membership, not a real-valued travel-time matrix, and computes hypot during relaxation. C++ already packs its vector<bool> rows; Go/Java/Rust use Boolean arrays and Python uses lists of Boolean references. Dense Dijkstra takes O(N²) time and adjacency storage; Python/Rust also retain O(I) input for I bytes. Compact alternatives keep the same implicit geometric graph and predecessor route, packing membership into words or integers. Stations with no train edge may be omitted by the triangle inequality. Nonnegative costs justify Dijkstra; equal speeds, no links or coincident endpoints allow direct walking.

Let K count active vertices including A/B. Java allocates and zeroes (N+2)·ceil((N+2)/64) words before its early exits. With W = ceil((N+2)/64), its time is O(N+M+NW+K²), space O(NW+N) words, not merely O(N+M+K²) when few stations are active. Rust reserves C = 202 points and C·ceil(C/64) packed words: O(N+M+C·ceil(C/64)+K²) word work and fixed maximum-capacity state. Python arbitrary-length row shifts/OR operations are not unit cost for growing N: if Wp is the number of limbs per row, time is bounded by O(N+(M+K²)Wp), space O(NWp+N) limbs/words. At N ≤ 200 there are only a few limbs. Numeric-token parsing adds work in input bytes; these bounds describe the stored graph and traversals.

- `1205_graphs_optimized.java`: 0.093 s / 712 KB; base `1205_graphs.java`: 0.125 s / 1416 KB; relative change: time -25.6%, memory -49.7%.
- `1205_graphs_optimized.py`: 0.265 s / 636 KB; base `1205_graphs.py`: 0.062 s / 1012 KB; relative change: time +327.4%, memory -37.2%.
- `1205_graphs_optimized.rs`: 0.015 s / 208 KB; base `1205_graphs.rs`: 0.046 s / 344 KB; relative change: time -67.4%, memory -39.5%.

## Language notes

Apply the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source cached audit. All five bases qualify; optimized Java/Rust also qualify. Python fast coverage is the simple CPython #11283591 at 0.062 s / 1012 KB, not the optimized PyPy #11309737 at 0.265 s / 636 KB. The latter remains a distinct historical memory-saving alternative with a missed time target and a marker. Below 1024 KB only time counts; Go and Java base require both metrics. Go and Rust use their applicable small exact-compiler reference comparisons. No independent first-place, 30%-gain, submission-ID cutoff or empty-sample admission applies. All source files and paired Accepted measurements are preserved.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1205_graphs.cpp](1205_graphs.cpp) | G++ 13.2 x64 | graphs | O(N²) | AC | 0.015 s | 256 KB | 11283587 |
| [1205_graphs.go](1205_graphs.go) | Go 1.14 x64 | graphs | O(N²) | AC | 0.031 s | 1208 KB | 11283588 |
| [1205_graphs.java](1205_graphs.java) | Java 1.8 | graphs | O(N²) | AC | 0.125 s | 1416 KB | 11283593 |
| [1205_graphs.py](1205_graphs.py) | Python 3.12 x64 | graphs | O(N²) | AC | 0.062 s | 1012 KB | 11283591 |
| [1205_graphs.rs](1205_graphs.rs) | Rust 1.75 x64 | graphs | O(N²) | AC | 0.046 s | 344 KB | 11283594 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1205_graphs_optimized.java](1205_graphs_optimized.java) | Java 1.8 | graphs | O(N+M+NW+K²); W=ceil((N+2)/64) | AC | 0.093 s | 712 KB | 11309389 |
| [1205_graphs_optimized.py](1205_graphs_optimized.py) \* | PyPy 3.10 x64 | graphs | O(N+(M+K²)Wp); Wp=bigint limbs per row | AC | 0.265 s | 636 KB | 11309737 |
| [1205_graphs_optimized.rs](1205_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(N+M+C·ceil(C/64)+K²); C=202 | AC | 0.015 s | 208 KB | 11309390 |

\* The PyPy alternative at 0.265 s misses the current time target; the simple CPython source at 0.062 s supplies fast Python coverage.
