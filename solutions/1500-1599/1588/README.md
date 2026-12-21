# 1588. Total length of roads through collinear cities

[Timus 1588](https://acm.timus.ru/problem.aspx?space=1&num=1588) · difficulty 327 · geometry

Original problem by Andrey Demidov, from the ACM ICPC 2007–2008 NEERC Eastern Subregional Contest, Yekaterinburg, October 27, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are n distinct cities (1 ≤ n ≤ 300) at integer points with
coordinates from 0 to 10000. Every two cities are joined by a straight
road, and one road serves all the cities on its line. Find the total
length of the roads, rounded to a whole number of miles.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains the integer n (1 ≤ n ≤ 300). Each of the next n lines gives two space-separated integers xᵢ and yᵢ (0 ≤ xᵢ, yᵢ ≤ 10000). All coordinate pairs are distinct.

## Output

The total length, rounded.

## Checking

Repository tests compare the complete output after stripping trailing whitespace only. Print one decimal integer, the nearest whole total road length. Leading whitespace, altered internal text and extra tokens remain significant. Sum whole roads before rounding; cities sharing one line define one road between the extreme cities.

## Examples

### Example 1

Input:

```
4
0 0
3 0
6 0
3 4
```

Output:

```
20
```

## Solution

Each line through two or more cities carries one road, from its first
city to its last. Seen from city i, every other city lies in some
reduced direction (dx/g, dy/g) with g = gcd(dx, dy), g steps away. City
i is an end of the road in a direction exactly when no city lies in the
opposite direction, and then the road is g·|(dx/g, dy/g)| long for the
farthest city in that direction. Adding this over all cities finds every
road twice, once from each end, so the sum is halved. With the
directions kept in a hash map the expected work is `O(n²)`; C++ uses an ordered map with `O(n² log n)` work; Java sorts the direction keys at each anchor, with the qualifications below.

The results were checked against grouping the cities on the line of
every pair explicitly.

Pitfalls:

- a line with three or more cities is one road, not one per pair: in example 1 the horizontal cities (0,0), (3,0), (6,0) form one length-6 road;
- directions must be reduced by the gcd, or cities on one line in
  different steps look like different roads;
- the sum is halved before rounding.
- cities on several lines through one point also create roads between
  those lines; count these too (generator test `gen3`).

At one anchor there are at most n−1 direction entries; they are discarded or reused for the next anchor, so auxiliary direction/point storage is O(n), not O(n²). Python and both Rust files also retain O(I) full input, for O(n+I) total auxiliary storage; other versions stream bounded tokens. For fixed coordinate bound V=10000, gcd cost is bounded; exposing V adds O(n² log V). Simple Go/Python/Rust and optimized Go use hash maps: expected O(n²), with conservative O(n³) collision worst case. Ordered-map C++ has O(n² log n) work; optimized Rust sorts each direction vector in O(n² log n). Java sorts primitive long keys per anchor: usual O(n² log n), conservative O(n³) worst upper bound for Java 8 quicksort. The [Java 8 Arrays documentation](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-long:A-int-int-) describes dual-pivot quicksort rather than a universal worst-case n log n promise. The table makes these qualifications explicit.

**Rounding limit.** All seven versions use binary64. Even compensated summation can lose the distinction between an exact total just below a half mile boundary and the boundary itself. For example, take (0, 1) and the thirteen cities (d, 0) for d in D = {6, 200, 1, 9621, 9465, 9469, 9623, 9471, 9617, 9466, 9619, 9467, 9622}. The horizontal road and the thirteen slanted roads have total length 9622 + Σ√(d² + 1) ≈ 105269.499999999999577 miles. The nearest integer is 105269, but a floating-point implementation can print 105270. The solutions retain this precision limit. The checker still requires the correct integer.

## Optimized solutions

Sort the cities lexicographically and count each road only from its first city. At a city, group both senses of a reduced direction under one key. If that group contains an earlier city, skip it. Otherwise the farthest city gives the road length. Go reuses a hash table for these groups, and Rust reuses a sortable vector. Both use compensated summation before rounding the total.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Go** — less time, less memory.
- **Rust** — same time, less memory.

## Language notes

Go groups directions by hashing, with expected constant time per lookup. Rust sorts the directions for each anchor in O(n log n) time. Both need O(n) working space.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1588_geometry.cpp](1588_geometry.cpp) | G++ 13.2 x64 | geometry | O(n² log n) | AC | 0.031 s | 240 KB | 11287971 |
| [1588_geometry.go](1588_geometry.go) | Go 1.14 x64 | geometry | O(n²) expected; O(n³) worst | AC | 0.046 s | 6288 KB | 11287972 |
| [1588_geometry.java](1588_geometry.java) | Java 1.8 | geometry | O(n² log n) usual; O(n³) worst | AC | 0.171 s | 1344 KB | 11287979 |
| [1588_geometry.py](1588_geometry.py) | Python 3.12 x64 | geometry | O(n²) expected; O(n³) worst | AC | 0.187 s | 572 KB | 11287976 |
| [1588_geometry.rs](1588_geometry.rs) | Rust 1.75 x64 | geometry | O(n²) expected; O(n³) worst | AC | 0.031 s | 452 KB | 11287980 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1588_geometry_optimized.go](1588_geometry_optimized.go) | Go 1.14 x64 | geometry | O(n²) expected; O(n³) worst | AC | 0.031 s | 1016 KB | 11344295 |
| [1588_geometry_optimized.rs](1588_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(n² log n) | AC | 0.031 s | 232 KB | 11344296 |
