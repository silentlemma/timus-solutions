# 1332. Genie Bomber

[Timus 1332](https://acm.timus.ru/problem.aspx?space=1&num=1332) · difficulty 612 · geometry

Original problem by Alexander Bikbaev, from the Tenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

1 ≤ N ≤ 100 cities are discs of the same radius r with different integer
centers, |x|, |y| ≤ 10 000. One bomb destroys everything within distance
R of where it falls, and a city is destroyed only if it lies wholly in
that disc. Find the most cities one bomb can destroy; 1 ≤ R, r ≤ 10 000.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Integer N, 1 ≤ N ≤ 100, then N pairs of integer coordinates with
|x|, |y| ≤ 10000 and no coinciding centers. The last line contains
integer R and r, 1 ≤ R, r ≤ 10000.

## Output

The largest number of destroyed cities.

## Checking

Token comparison (`judging: tokens`): one integer from 0 through N,
the maximum number of wholly destroyed cities. Whitespace is ignored;
no coordinates or floating-point answer are required. Tangency counts.

## Examples

### Example 1

Input:

```
3
0 0
0 4
4 0
3 1
```

Output:

```
2
```

### Example 2

Input:

```
5
0 0
0 1
0 2
0 3
0 4
1 1
```

Output:

```
1
```

## Solution

A city lies wholly in the blast exactly when its center is within
D = R − r of the bomb. If D < 0 no city can be destroyed, and the task
is to cover as many centers as possible with a disc of radius D.

Take a best disc and push it while it keeps all its centers. It can be
moved until a center sits on its edge, and then turned around that
center until a second one reaches the edge too, unless it holds a
single center. So it is enough to try the discs whose center is a
city's center, and the discs of radius D through two centers at most 2D
apart. There are up to two such discs for each pair, with their centers at
distance √(D² − (d/2)²) on either side of the middle of the pair. Each
of at most N + N(N − 1) places is checked against all centers, with a small
tolerance for centers exactly on the edge. `O(N³)`.

Pitfalls:

- the city has to fit wholly, so the reach is R − r, and with R < r
  the answer is 0 (test 03);
- with R = r the reach is 0 and one city is destroyed at a time
  (tests 02 and 04);
- centers exactly on the edge count; with integer points such as (3, 4)
  on a circle of radius 5 the code uses a tolerance (tests 06 and
  gen3).

An independent exact oracle enumerates enclosing circles supported
by one point, a diameter pair or three points, with rational centers
and integer squared-distance comparisons. It does not use fixed-radius
pair centers or angular sweeps. On 300 seeded small cases, exhaustive
subsets and exact pair/triple feasibility independently cross-check
the optimum; both actual Python main functions are exercised. All
full fixed/generated cases are checked with exact witness circles.

## Language notes

The five simple versions retain up to N+N(N−1) candidate centers,
so their auxiliary space is `O(N²+B)`, not just the city list. Python
and Rust additionally retain I input bytes: `O(I+N²+B)`. Here B denotes
bounded I/O storage. The angular sweeps build and sort at most 2(N−1)
events for one anchor at a time: `O(N² log N)` time and `O(N+B)` space
for Go/Java, `O(I+N+B)` for Python/Rust retaining their full input.
Sorting scratch fits within O(N); previous anchors' events do not
accumulate. For distinct centers, D=0 destroys exactly one city;
D<0 destroys none.

- The five simple solutions try the same places and compare squared
  distances.

## Optimized solutions

Fix a city on the boundary of the disc. Every other city within distance 2D determines a closed interval of angles at which the disc covers it. Sorting the endpoints finds the largest overlap. An interval that crosses angle zero contributes to the initial count, and starts count before ends at the same angle.

Python uses this sweep. Submission 11318349 took 0.093 s and used 676 KB.

Go uses this sweep. Submission 11328272 took 0.031 s and used 1004 KB.

Java uses this sweep. Submission 11318354 took 0.125 s and used 456 KB.

Rust uses this sweep. Submission 11318359 took 0.046 s and used 220 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321855 · Go 1.14 x64 №11322297 · Java 1.8 №11322298 · Python 3.12 x64 №11322299 · Rust 1.75 x64 №11322300.

## Solutions

The earlier qualitative approval of `1332_geometry_sorting.go` has been individually revalidated against `1332_geometry.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1332_geometry.cpp](1332_geometry.cpp) | G++ 13.2 x64 | geometry | O(N³) | AC | 0.015 s | 340 KB | 11321855 |
| [1332_geometry.go](1332_geometry.go) | Go 1.14 x64 | geometry | O(N³) | AC | 0.031 s | 1328 KB | 11322297 |
| [1332_geometry.java](1332_geometry.java) | Java 1.8 | geometry | O(N³) | AC | 0.156 s | 1972 KB | 11322298 |
| [1332_geometry.py](1332_geometry.py) | Python 3.12 x64 | geometry | O(N³) | AC | 0.234 s | 1044 KB | 11322299 |
| [1332_geometry.rs](1332_geometry.rs) | Rust 1.75 x64 | geometry | O(N³) | AC | 0.046 s | 384 KB | 11322300 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1332_geometry_sorting.py](1332_geometry_sorting.py) | Python 3.12 x64 | geometry, sorting | O(N² log N) | AC | 0.093 s | 676 KB | 11318349 |
| [1332_geometry_sorting.go](1332_geometry_sorting.go) \* | Go 1.14 x64 | geometry, sorting | O(N² log N) | AC | 0.031 s | 1004 KB | 11328272 |
| [1332_geometry_sorting.java](1332_geometry_sorting.java) | Java 1.8 | geometry, sorting | O(N² log N) | AC | 0.125 s | 456 KB | 11318354 |
| [1332_geometry_sorting.rs](1332_geometry_sorting.rs) | Rust 1.75 x64 | geometry, sorting | O(N² log N) | AC | 0.046 s | 220 KB | 11318359 |

The saved [criteria](../../RATING_CRITERIA.md) admit Java and Python
angular sweeps by their eight exact-version rivals and selected third
references. Their time-only limits are 0.14260 s and 0.14375 s,
respectively, and both pass below 1024 KB. Rust has no current-version
rivals; its recorded same-language fallback has one older-compiler
rival, and both Rust versions pass time-only rank checks. Their targets
are not open. Go has zero eligible rivals even after fallback, so its
numerical comparison is unknown. An earlier model-assisted batch
approval binds the old statement; adding the missing bounds/checking
changes that binding and requires an actual renewed review.

\* Go has no eligible rival reference, so numerical qualification is unknown, not a measured failure. Its statement-bound qualitative review requires renewal after this documentation correction.
