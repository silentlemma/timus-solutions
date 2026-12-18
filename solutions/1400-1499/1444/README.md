# 1444. A simple polygonal chain through the most points

[Timus 1444](https://acm.timus.ru/problem.aspx?space=1&num=1444) · difficulty 262 · geometry

Original problem by Ekaterina Vasilyeva (idea and text) and Alexander Mironenko, Alexey Lakhtin and Den Raskovalov (programming), from the Tenth Ural Collegiate Team Programming Championship, March 24–25, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given N distinct integer points (3 ≤ N ≤ 30000) with both coordinates between −1000 and 1000 inclusive, choose an ordered sequence of K distinct indices beginning with 1. The points are not all collinear. Join successive points by straight segments. Nonadjacent segments must be disjoint, and adjacent ones may meet only at their common endpoint. Maximize K.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The first line contains N. Each of the next N lines gives the integer coordinates x y of one point, in index order.

## Output

Print the maximum K on the first line, then the K indices in traversal order, one per line. Any optimal chain is accepted.

## Checking

The walk must visit all N points exactly once, starting at point 1. Any such order is accepted if the path never touches or intersects itself.

## Examples

### Example 1

Input:

```
5
0 0
3 5
4 0
0 3
5 2
```

Output:

```
5
1
3
5
2
4
```

## Solution

All N points can be visited. Group points 2 through N by direction from point 1 and order the rays by angle, using half-planes and integer cross products. On a single ray visit points from nearest to farthest. This avoids backtracking and leaves the first segment free of other vertices.

If a gap between consecutive rays spans at least half a turn, start immediately after it. Two such gaps would force collinearity. Otherwise start at any boundary between ray groups. Every connecting segment between different rays now lies, except for its endpoints, inside a distinct open wedge of angle below half a turn. These wedges are disjoint, and no connector can meet another ray or pass through point 1. The resulting chain is simple and attains K = N in O(N log N) time.

The simple versions use O(N) auxiliary storage for point/direction records, sorted indices and any accumulated output, including sorting workspace. Whole-input readers additionally retain I input bytes; no pairwise intersection matrix is constructed.

Keep every ray group intact even with small gaps (test 06). Check collinear groups in 03, 06 and gen2, a half-turn gap in 03 and 09, and a corner pivot in 04, gen3 and gen4.

## Optimized solutions

Replace repeated cross-product comparisons during sorting with exact packed integer direction keys. A rational parameter based on Manhattan length is monotone around the origin. The coordinate bound gives a minimum separation between distinct fractions, so scaling and taking the floor cannot merge distinct directions. Pack the direction rank, Manhattan distance |dx|+|dy| and original index; same-ray points still appear nearest first. The angular gap identifies the same cyclic cut as the simple proof. No floating-point angle is used.

Write d = |x|+|y| for a displacement from the first point. Traversing the upper half from the positive x-axis, use 1−x/d. On the lower half starting at the negative x-axis use 3+x/d. The parameter increases from 0 to 4 around the circle and opposite rays differ by 2 modulo 4. Each denominator is at most 4000, so distinct values differ by at least 1/4000². Multiplying by 4000² and rounding down preserves strict order and shifts opposite ranks by exactly 2·4000². The distance fits in 12 bits and the index in 15. The full key fits in 53 bits. The keys occupy O(N) space. Sorting takes O(N log N) time, with one qualification for Java 8. Its primitive long-array sort takes O(N log N) on average but can take O(N²) in the worst case.

## Language notes

C++ and Rust use fixed input and output buffers for the packed keys. Python constructs its keys in a function so loop variables are local. In the recorded comparisons the compact versions used less memory and no more time than the basic versions.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1444_geometry.cpp](1444_geometry.cpp) | G++ 13.2 x64 | geometry | O(N log N) | AC | 0.062 s | 444 KB | 11286284 |
| [1444_geometry.go](1444_geometry.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.078 s | 2336 KB | 11286286 |
| [1444_geometry.java](1444_geometry.java) | Java 1.8 | geometry | O(N log N) | AC | 0.187 s | 6232 KB | 11286290 |
| [1444_geometry.py](1444_geometry.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.453 s | 11600 KB | 11286289 |
| [1444_geometry.rs](1444_geometry.rs) | Rust 1.75 x64 | geometry | O(N log N) | AC | 0.031 s | 2104 KB | 11286291 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1444_geometry_optimized.cpp](1444_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(N log N) | AC | 0.015 s | 324 KB | 11342482 |
| [1444_geometry_optimized.go](1444_geometry_optimized.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.031 s | 1188 KB | 11342484 |
| [1444_geometry_optimized.java](1444_geometry_optimized.java) | Java 1.8 | geometry | O(N log N) avg, O(N²) worst | AC | 0.14 s | 740 KB | 11342489 |
| [1444_geometry_optimized.py](1444_geometry_optimized.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.125 s | 4068 KB | 11342492 |
| [1444_geometry_optimized.rs](1444_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(N log N) | AC | 0.015 s | 312 KB | 11342598 |
