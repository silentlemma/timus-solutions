# 1754. Explosion in a Pyramid

[Timus 1754](https://acm.timus.ru/problem.aspx?space=1&num=1754) · difficulty 644 · geometry

Original problem by Alexander Ipatov, from the XI USU Open Personal Contest, March 13, 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A tetrahedron has base vertices (x₁,y₁,0), (x₂,y₂,0), (x₃,y₃,0) and apex (x₄,y₄,H). The point P=(x₀,y₀,h) is strictly inside. A total budget m must first pay h; each unit left buys one unit of sphere radius around P. Decide whether that sphere can reach any face, including the base.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

m, h and H (1 ≤ m, h, H ≤ 1000), then the five points xᵢ, yᵢ
(−1000 ≤ xᵢ, yᵢ ≤ 1000). The point (x₀, y₀, h) lies strictly inside
the pyramid.

All 13 input values are integers.

## Output

`YES` or `NO`.

## Checking

Token comparison requires exactly one uppercase YES or NO. Whitespace/newlines are ignored, but case and extra/missing tokens matter. There is no floating tolerance or alternative geometric witness.

## Examples

### Example 1

Input:

```
13 8 40
5 5
0 0
0 40
40 0
0 0
```

Output:

```
YES
```

### Example 2

Input:

```
12 8 40
5 5
0 0
0 40
40 0
0 0
```

Output:

```
NO
```

## Solution

After the rise m − h mana is left, and the field must reach the
nearest point of the pyramid's surface. From a point inside a convex
solid that is the distance to the nearest of its face planes: h to the
floor, and |n·(P − A)| / |n| to a wall through corners A, B and the
apex, where n is the cross product of B − A and apex − A. The answer is
`YES` when m − h ≥ 0 and one of these distances is at most m − h.

A distance can be exactly m − h, as with an upright wall, so it is
compared without rounding: |n·(P − A)| ≤ k·|n| becomes
(n·(P − A))² ≤ k²·|n|², with k = m − h. The left side reaches about
1.6·10¹⁹, past signed 64 bits, so the products are taken in 128 bits, or with
big numbers where a language has nothing else. `O(1)`.

In our examples P=(5,5,8), with distances 8 to the base, 5 to each upright wall and 22/√3 to the sloped wall x+y+z=40. Thus the minimum total cost is 8+5=13: budget 13 makes exact contact, while 12 leaves radius 4 and fails.

Pitfalls:

- with m < h the initial height cost is unaffordable;
- floating point with a tolerance can misjudge a distance that only
  just exceeds m − h;
- the base corners may come in either order around the triangle.

An independent rational oracle obtains the four face inequalities by inverting the vertex-coordinate matrix, then compares exact squared plane distances. It validates strict interior membership, current fixtures and reordered-base tests, separately from the sources’ cross-product formulas. Every retained source passes the full fixture suite; no new external Accepted comparison is claimed.

## Optimized solutions

The base and compact versions use the same exact geometric test. For a convex tetrahedron, the ball stays in every supporting halfspace until its first face-plane contact; the nearest plane therefore determines the nearest boundary. Every variant already compares squared products, without sqrt/division or an epsilon. Compact Go/Java/Python/Rust first return NO for k=m−h≤0 (the point is strictly interior), YES for k≥h (the base is reached), and otherwise stop at the first reachable side. C++ already serves as both the readable and fast source; no duplicate is needed.

Python's base builds 3D tuples, difference lists and normal tuples. Its compact source uses 13 scalar arguments and direct coordinate formulas for three edges, with fewer temporary geometry objects; both still read/split the whole input and use exact Python integers. Compact #11318516 is 0.109 s/508 KB versus base #11321956 0.078 s/592 KB: less measured memory, more measured time, not an assured speedup.

Go's base already uses math/bits.Mul64 for the two full 128-bit products. The compact version keeps that exact arithmetic, replacing fmt scanning/printing with a refillable 256-byte syscall buffer and a short raw output write loop; geometry fits fixed three-point storage. Java's base uses Scanner and BigInteger products on each side. Compact Java uses BufferedInputStream and a checked long fast path: both numerator square and radius²·norm² must fit; otherwise it retains BigInteger fallback. The positive-radius early exit makes division by radius² in the overflow guard safe. Rust's base already uses i128 comparisons; compact Rust keeps i128, replacing whole String/Vec parsing and formatted output with a C main, a refillable 128-byte parser for 13 signed integers and static YES/NO bytes.

There are four faces and 13 bounded integers, so arithmetic time/state are O(1). Coordinate differences≤2000 give |nx|,|ny|≤2000000, |nz|≤8000000, |reach|≤16000000000 and norm²≤72000000000000: all pre-square intermediates fit signed 64 bits. Final products may exceed 64 bits, so widening/Mul64/BigInteger must occur before multiplication. These conservative bounds fit 128 bits. Whole-input Python and simple Rust additionally use O(I) peak storage for I physical bytes; native fixed buffers and bounded BigInteger objects do not predict judge RSS. The paired measurements in the tables remain unchanged.

## Language notes

The shared [criteria](../../RATING_CRITERIA.md) apply to all families: top 10 OR top 15%, time only below 1024 KB, and sparse-reference comparison for 1–10 exact-compiler rivals. Exclude foreign times below 0.015 s; use the greater relative/one-tick limit. A qualifying base covers its language without a duplicate.

Current cache: C++ has 31 rivals and its 108 KB base passes time 1/32. Go falls back from no current rivals to one Go 1.3 result: base time 1/2 and memory 2/2 pass; compact 276 KB passes time alone at 1/2. Java has nine exact rivals: third #6581151 (0.109 s/412 KB) gives limits 0.12535 s/473.80 KB. Base 0.14 s/1664 KB fails both; compact 0.125 s/376 KB passes time alone. CPython has six exact rivals, not all 11 Python/PyPy: third #10935936 (0.078 s/960 KB) gives time limit 0.093 s. Base 0.078 s/592 KB passes and covers Python; compact 0.109 s/508 KB fails time, so its existing star remains as a known numerical gap. Rust falls back to one Rust 1.45 result: base 224 KB passes time 1/2 and compact 48 KB passes time 2/2. No peerless qualitative approval is used here; all readable and distinct versions remain.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1754_geometry.cpp](1754_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 108 KB | 11321958 |
| [1754_geometry.go](1754_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.015 s | 1092 KB | 11322211 |
| [1754_geometry.java](1754_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.14 s | 1664 KB | 11321955 |
| [1754_geometry.py](1754_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.078 s | 592 KB | 11321956 |
| [1754_geometry.rs](1754_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.031 s | 224 KB | 11321957 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1754_geometry_optimized.py](1754_geometry_optimized.py) \* | Python 3.12 x64 | geometry | O(1) | AC | 0.109 s | 508 KB | 11318516 |
| [1754_geometry_optimized.go](1754_geometry_optimized.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.015 s | 276 KB | 11322932 |
| [1754_geometry_optimized.java](1754_geometry_optimized.java) | Java 1.8 | geometry | O(1) | AC | 0.125 s | 376 KB | 11321993 |
| [1754_geometry_optimized.rs](1754_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.046 s | 48 KB | 11323317 |

\* The marked versions have room to improve in the ratings.
