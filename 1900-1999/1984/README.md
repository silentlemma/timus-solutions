# 1984. An enclosing circle touched by every unit disk

[Timus 1984](https://acm.timus.ru/problem.aspx?space=1&num=1984) · difficulty 214 · geometry

Folklore problem, from the Open Ural FU Championship 2013.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Place `n` disks of radius 1 inside a circle, with disjoint interiors, so
that every disk touches the enclosing boundary internally. Find the
smallest possible enclosing radius. The input is an integer with
`1≤n≤10`. Time limit: 0.5 seconds; memory limit: 64 MB.

## Input

One integer `n`.

## Output

The minimum radius, as a real number.

## Checking

The local float:1e-6 checker expects one finite number. It accepts an absolute difference up to 10⁻⁶ times the larger of 1 and the absolute reference value.

## Examples

Input:

```
6
```

Output:

```
3
```

## Solution

With one disk the answer is 1. For `n≥2`, write the outer radius as `R`
and let `r=R−1>0`. Internal tangency forces every disk center to lie on
the circle of radius `r` around the enclosing center. Distinct disk
centers must be at least distance 2 apart.

Sort the centers by polar angle. The `n` cyclic angular gaps sum to
`2π`, so one gap `α` is at most `2π/n≤π`. That pair has distance `2r
sin(α/2)≤2r sin(π/n)`. Non-overlap requires this distance to be at least
2; therefore `R≥1+1/sin(π/n)`.

This lower bound is attainable: put the centers at the vertices of a
regular `n`-gon on the circle with radius `1/sin(π/n)`. Adjacent centers
are exactly distance 2 apart, and every other pair is at least that far
apart. Each unit disk reaches outer radius `R=r+1`, so all required
internal tangencies hold. Thus the minimum is `1+1/sin(π/n)` for `n≥2`.

For n = 6 the centers form a regular hexagon of side 2. Its circumradius equals the side length, so adding one disk radius gives the minimum enclosing radius 3.

The formula uses a constant number of operations: `O(1)` time and `O(1)`
memory. Double precision and ten digits after the decimal point are
sufficient for the required tolerance over this input range.

Pitfalls:

- Every disk must touch the outer boundary; unrestricted disk packing is
  a different optimization problem.
- The centers lie at radius `R−1`, not at radius `R`.
- Handle one disk geometrically before evaluating the formula, which
  would divide by `sin(π)`.
- The angle is `π/n` in radians.
- Interior overlap is forbidden, but tangency between small disks is allowed.

## Optimized solutions

Both variants use the same constant-time formula and constant space. C++ reads and prints with stdio. Java reads the integer directly and prints the double with its locale-independent representation. With 2 ≤ n ≤ 10 the sine is at least sin(π/10) > 0.30, so the reciprocal is well conditioned. Rounding to ten decimal places adds at most 5·10⁻¹¹.

## Language notes

C++ used less memory at equal time. Java reduced both time and memory.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1984_geometry.cpp](1984_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 444 KB | 11292346 |
| [1984_geometry.go](1984_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.015 s | 1100 KB | 11292347 |
| [1984_geometry.java](1984_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.125 s | 1796 KB | 11309215 |
| [1984_geometry.py](1984_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.078 s | 396 KB | 11292348 |
| [1984_geometry.rs](1984_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.015 s | 256 KB | 11292350 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1984_geometry_optimized.cpp](1984_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 120 KB | 11308253 |
| [1984_geometry_optimized.java](1984_geometry_optimized.java) | Java 1.8 | geometry | O(1) | AC | 0.078 s | 460 KB | 11326960 |
