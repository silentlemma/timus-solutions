# 1640. A Covering Disk with a Point on Its Boundary

[Timus 1640](https://acm.timus.ru/problem.aspx?space=1&num=1640) · difficulty 178 · geometry

Original problem by Dmitry Ivankov (prepared by Alexander Ipatov), from the USU Junior Contest, October 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given n distinct lattice points, none at the origin, construct a circle with radius at most 10000 metres. Its centre must differ from every input point, all input points must lie inside or on the circle, and at least one must lie on its boundary. There is no requirement to minimize the radius. Any valid centre and radius are accepted; a solution is guaranteed.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains n, 1≤n≤100. The next n lines each contain integer coordinates x,y in metres, |x|,|y|≤1000. Points are pairwise distinct and (0,0) is excluded.

## Output

The centre and the radius, accurate to 10⁻⁹. Any valid answer is
accepted.

## Checking

The checker accepts any centre distinct from each given point. It parses three finite ASCII decimal numbers and checks the radius limit, coverage and boundary contact with local absolute tolerance 10⁻⁹. It rejects negative radii.

## Examples

### Example 1

Input:

```
5
3 4
-3 4
0 -5
1 1
-2 0
```

Output:

```
0 0 5
```

### Example 2

Input:

```
2
1 1
-1 -1
```

Output:

```
0 0 1.4142135624
```

## Solution

Choose the origin, which is guaranteed not to be an input point. Set the radius to the maximum distance of a point from it. A farthest point is on the boundary and all others are inside or on it. The radius is at most 1000·√2<10000, so the construction is always valid. Scan the n points once in O(n) numerical work; reading arbitrary raw text of length I adds O(I) parsing. The centre of a minimum enclosing circle is not needed and might coincide with an input point.

## Optimized solutions

Java uses a 4096-byte buffer for signed integers and keeps Math.hypot and locale-independent formatting. Rust streams integers via C input and maximizes x²+y² before a single square root. The squared distance is at most 2 000 000, exactly representable even after conversion to binary64. Both alternatives improve time and memory.

## Language notes

Basic C++, Go and Java use constant numerical state plus I/O buffers. Python retains O(I) input and tokens, basic Rust uses O(I+n) for the text and values. The compact versions keep constant state plus library buffers. Printing ten fractional digits keeps the rounding error below the requested tolerance.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1640_geometry.cpp](1640_geometry.cpp) | G++ 13.2 x64 | geometry | O(n) | AC | 0.015 s | 148 KB | 11288466 |
| [1640_geometry.go](1640_geometry.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.015 s | 1112 KB | 11288467 |
| [1640_geometry.java](1640_geometry.java) | Java 1.8 | geometry | O(n) | AC | 0.140 s | 2032 KB | 11288469 |
| [1640_geometry.py](1640_geometry.py) | Python 3.12 x64 | geometry | O(n) | AC | 0.078 s | 488 KB | 11288468 |
| [1640_geometry.rs](1640_geometry.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.062 s | 268 KB | 11304017 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1640_geometry_optimized.java](1640_geometry_optimized.java) | Java 1.8 | geometry | O(n) | AC | 0.093 s | 916 KB | 11307283 |
| [1640_geometry_optimized.rs](1640_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.031 s | 96 KB | 11325103 |
