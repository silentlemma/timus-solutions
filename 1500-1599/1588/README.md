# 1588. Jamaica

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

n, then the coordinates of each city.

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

## Optimized solutions

Sort the cities lexicographically and count each road only from its first city. At a city, group both senses of a reduced direction under one key. If that group contains an earlier city, skip it. Otherwise the farthest city gives the road length. Go reuses a hash table for these groups, and Rust reuses a sortable vector. Both use compensated summation before rounding the total.

Current exact-source coverage reuses simple C++, Java, Python and Rust, plus distinct optimized Go. C++/Python/Rust and optimized Go use less than 1024 KB and are assessed by time alone; Java uses 1344 KB and passes both metrics. Python passes the sparse exact-compiler reference rule rather than a claimed full-cohort ranking route. Identical optimized copies are unnecessary. The obsolete Java/Python stars are removed; all qualifying simple and distinct optimized files remain available.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

Go changes the per-anchor allocation/hash bookkeeping and counts each road once with compensated summation: #11310418 records 0.046 s / 1020 KB versus simple #11287972 at 0.046 s / 6288 KB (5268 KB less, equal observed time). Rust replaces the per-anchor hash map with a reusable sorted direction vector and compensated summation: #11310417 is 0.015 s / 236 KB versus #11287980 at 0.031 s / 452 KB (216 KB less and one displayed tick lower). These are separate observed source/run pairs, not guaranteed speed ratios; the base programs remain.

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
| [1588_geometry_optimized.go](1588_geometry_optimized.go) | Go 1.14 x64 | geometry | O(n²) expected; O(n³) worst | AC | 0.046 s | 1020 KB | 11310418 |
| [1588_geometry_optimized.rs](1588_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(n² log n) | AC | 0.015 s | 236 KB | 11310417 |
