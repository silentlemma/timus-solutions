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

Line 1 gives the two real speeds, 0.5 ≤ walking speed ≤ subway speed ≤ 10000. Line 2 gives the integer N (2 ≤ N ≤ 200). Each of the next N lines gives one pair of real coordinates for stations 1 through N in order. Up to 400 distinct undirected connections follow as pairs of station numbers, terminated by 0 0. The last two lines contain the real coordinate pairs of A and B, respectively.

## Output

Print the minimum time to accuracy 10⁻⁶ on the first line. On the second line print the station count followed by their numbers in visit order.

## Checking

The repository checker reads tokens, validates the route count and station IDs, recomputes its travel time, and compares both the printed time and reference optimum with tolerance 10⁻⁶·max(1, reference time). Linked station pairs use subway speed, other segments walking speed. A different optimal route is allowed; the checker obtains the optimum from the reference output, not from literal route equality.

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

Stop when B is selected as the closest unfinished vertex. Nonnegative costs make its time final at that point. This also avoids evaluating unnecessary sums between distant stations after reaching B.

## Optimized solutions

Every base stores Boolean subway membership, not a real-valued travel-time matrix, and computes hypot during relaxation. C++ already packs its vector<bool> rows; Go/Java/Rust use Boolean arrays and Python uses lists of Boolean references. Dense Dijkstra takes O(N²) time and adjacency storage; Python/Rust also retain O(I) input for I bytes. Compact alternatives keep the same implicit geometric graph and predecessor route, packing membership into words or integers. Stations with no train edge may be omitted by the triangle inequality. Nonnegative costs justify Dijkstra; equal speeds, no links or coincident endpoints allow direct walking.

For N stations, M links, K active vertices and W = ceil((N+2)/64), Java needs O(N+M+NW+K²) time and O(NW+N) words. For C = 202, Rust takes O(N+M+C·ceil(C/64)+K²) time and O(C·ceil(C/64)+C) words. Add the cost of reading the input.

## Language notes

Java allocates the packed graph before early exits. Rust reserves 202 vertex slots, including the endpoints, even for small networks. Both return the station sequence by following predecessors backwards.

Accepted precision limitation. All seven programs use binary64 coordinates. The statement gives no coordinate bound. At x = 2^53, x and x + 1 round to the same value. A unit subway trip at speed 2 between these points can therefore take a computed time of zero instead of 0.5. We retain double and accept this limitation for very large coordinates. The requested accuracy is not guaranteed over the entire mathematical domain. The local checker subtracts rational coordinates before computing each length. Its tests include the last representable unit step from 2^53 − 1 to 2^53.

Divide the coordinates by eight, keeping speeds unchanged. This divides every travel time by eight, so in exact arithmetic the shortest paths are unchanged. If F is the largest finite binary64 value, even a diagonal between opposite extreme coordinates at speed 0.5 takes at most F√2/2 in these units. Dijkstra therefore has room to accumulate a representable optimum. Before multiplying the answer by eight, cap rounding overshoot at F/8. The checker independently scales exact rational time components before computing the norm and uses the same scale for the route comparison and tolerance.

Java and Rust both matched their respective base times with lower memory usage. The smaller active graph helps most when few stations participate in links.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1205_graphs.cpp](1205_graphs.cpp) | G++ 13.2 x64 | graphs | O(N²) | AC | 0.015 s | 240 KB | 11342340 |
| [1205_graphs.go](1205_graphs.go) | Go 1.14 x64 | graphs | O(N²) | AC | 0.031 s | 1188 KB | 11342343 |
| [1205_graphs.java](1205_graphs.java) | Java 1.8 | graphs | O(N²) | AC | 0.093 s | 1444 KB | 11342349 |
| [1205_graphs.py](1205_graphs.py) | Python 3.12 x64 | graphs | O(N²) | AC | 0.078 s | 1108 KB | 11342341 |
| [1205_graphs.rs](1205_graphs.rs) | Rust 1.75 x64 | graphs | O(N²) | AC | 0.015 s | 332 KB | 11342346 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1205_graphs_optimized.java](1205_graphs_optimized.java) | Java 1.8 | graphs | O(N+M+NW+K²); W=ceil((N+2)/64) | AC | 0.093 s | 744 KB | 11342356 |
| [1205_graphs_optimized.rs](1205_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(N+M+C·ceil(C/64)+K²); C=202 | AC | 0.015 s | 228 KB | 11342333 |
