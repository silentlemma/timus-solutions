# 1333. Area covered by disks inside a unit square

[Timus 1333](https://acm.timus.ru/problem.aspx?space=1&num=1333) · difficulty 219 · geometry

Original problem by Den Raskovalov, from the Tenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Up to 10 bombs fall on the unit square 0 ≤ x, y ≤ 1. Each one hits a
disc with center (x, y) and radius r, all of them between 0 and 1.
Print the share of the square that is hit by at least one bomb, in
percent, with an error of at most one percent.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains the number N of discs (0 ≤ N ≤ 10). Each of the next N lines gives three real numbers x, y and r in [0, 1].

## Output

The percentage of the square that is hit.

## Checking

Output a percentage. We interpret the requested accuracy as one percentage point. Separately, the local float:0.01 checker compares one finite value with tolerance 0.01·max(1, |expected|) in percentage units. The integration bound below does not guarantee this different tolerance for every possible input.

## Examples

### Example 1

Input:

```
1
0.4 0.6 0.25
```

Output:

```
19.634954
```

### Example 2

Input:

```
2
0.5 0 0.3
0.5 0.4 0.3
```

Output:

```
36.216537
```

## Solution

At a fixed x, a disc with center `(cx,cy)` and radius r gives the
vertical interval `cy±sqrt(r²−(x−cx)²)` when `|x−cx|<r`. Clip it to `[0,1]`.
Sort intervals by their lower ends and sweep their union, adding only
the part beyond the largest covered upper endpoint. This counts overlap,
duplicates and nested discs once; zero-radius discs contribute no area.
Let f(x) be that union length. The required percentage is `100∫₀¹ f(x)dx`.

The five simple sources use S=20000 equal strips and sample each midpoint:
`area≈Σ f((k+1/2)/S)/S`. Sorting at most N intervals gives
`O(SN log N)` time, `O(N)` auxiliary storage apart from input/output.
All five Accepted source files remain byte-exact.

A deterministic error bound replaces an empirical accuracy guess.
For one disc, its clipped interval expands by inclusion until the center
and contracts afterwards. The sum of its changes in symmetric-difference
length is at most 4r. Clipping cannot increase this quantity. Changes of
a union lie within the union of the individual changes, hence f has total
variation at most `4Σr`. On a strip of width h, the integral of the
absolute difference from its midpoint value is at most h/2 times the
variation on that strip: each left/right variation affects at most half
the strip. Summing yields `|area−midpoint|≤2Σr/S`. Since N≤10,r≤1, the
simple S=20000 version has at most 0.1 percentage point quadrature error
in real arithmetic, within the problem's one-point requirement.

## Optimized solutions

C++, Go, Java and Python use S = 4096 strips. Even with ten unit radii the midpoint bound is 2000/4096 < 0.489 percentage points before rounding. C++, Go and Java use insertion sort on small arrays. Rust also does this but keeps 20000 strips. Sorting costs O(N²) per strip in those four variants. Python uses O(N log(N+1)) sorting. Add constant work per strip even for N = 0 and O(I) for I input bytes.

## Language notes

All five variants ran faster. Python used slightly more memory, the others less. Each sweep stores O(N) intervals, apart from input buffers. The Rust submission has no eligible peer. Its algorithm and exact source were checked against C++ without assigning a numerical rank.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1333_geometry.cpp](1333_geometry.cpp) | G++ 13.2 x64 | geometry | O(S(1+N log(N+1))), S=20000 | AC | 0.031 s | 224 KB | 11285016 |
| [1333_geometry.go](1333_geometry.go) | Go 1.14 x64 | geometry | O(S(1+N log(N+1))), S=20000 | AC | 0.046 s | 5944 KB | 11285017 |
| [1333_geometry.java](1333_geometry.java) | Java 1.8 | geometry | O(S(1+N log(N+1))), S=20000 | AC | 0.187 s | 6560 KB | 11285019 |
| [1333_geometry.py](1333_geometry.py) | Python 3.12 x64 | geometry | O(S(1+N log(N+1))), S=20000 | AC | 0.156 s | 504 KB | 11285018 |
| [1333_geometry.rs](1333_geometry.rs) | Rust 1.75 x64 | geometry | O(S(1+N log(N+1))), S=20000 | AC | 0.046 s | 268 KB | 11285021 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1333_geometry_optimized.cpp](1333_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(S(1+N²)), S=4096 | AC | 0.015 s | 136 KB | 11308499 |
| [1333_geometry_optimized.go](1333_geometry_optimized.go) | Go 1.14 x64 | geometry | O(S(1+N²)), S=4096 | AC | 0.015 s | 1116 KB | 11308504 |
| [1333_geometry_optimized.java](1333_geometry_optimized.java) | Java 1.8 | geometry | O(S(1+N²)), S=4096 | AC | 0.093 s | 600 KB | 11308510 |
| [1333_geometry_optimized.py](1333_geometry_optimized.py) | Python 3.12 x64 | geometry | O(S(1+N log(N+1))), S=4096 | AC | 0.109 s | 564 KB | 11308516 |
| [1333_geometry_optimized.rs](1333_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(S(1+N²)+I), S=20000 | AC | 0.031 s | 132 KB | 11325547 |
