# 1084. The part of a square garden a tethered goat can reach

[Timus 1084](https://acm.timus.ru/problem.aspx?space=1&num=1084) · difficulty 151 · geometry

Original problem by Irina Danilina, from the Third Team Programming Contest for Schoolchildren of the Sverdlovsk Region, March 4, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A goat is tied with a rope of length `r` to a peg in the centre of a
square garden with side `a` (both integers from 1 to 100). It eats
everything it can reach without leaving the garden. Find the eaten area
with three digits after the decimal point.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`a` and `r`.

## Output

The eaten area.

## Checking

The repository float:0.0011 mode requires finite numbers and checks
abs(actual-expected) <= 0.0011 * max(1, abs(expected)). This includes
both an absolute floor and relative tolerance; it is not a guarantee
that only the last printed digit may differ. The task still asks for
three digits after the decimal point.

## Examples

### Example 1

Input:

```
10 6
```

Output:

```
95.091
```

## Solution

The eaten part is the intersection of the square with a circle of radius
`r` around its centre. Let `h = a/2`.

- `r ≤ h`: the circle fits inside, and the area is `πr²`.
- `r² ≥ 2h²`: the rope reaches the corners, and the whole square `a²` is
  eaten.
- Otherwise each side cuts a circular cap off the circle. A cap at
  distance `h` from the centre has area `r²·arccos(h/r) − h·√(r² − h²)`,
  and the four caps do not overlap because the circle does not reach the
  corners. The area is `πr² − 4·cap`.

`O(1)`.

Pitfalls:

- the middle case needs both bounds: with `r` at least the half-diagonal
  the caps would overlap and the formula would subtract too much;
- the test `r² ≥ 2h²` compares squares and avoids a square root of 2.

The answers were checked against a numeric integration of the eaten
height `min(a, 2√(r² − x²))` over `x` with Simpson's rule, split where
the formula changes.

## Optimized solutions

The optimized Java solution parses the two integers by hand from a 4 KB
buffer filled from `System.in` instead of creating a `Scanner`, so the
JVM does not load the scanner and its regular expressions; the formula
and the output with `String.format` are the same:
{1084_geometry_optimized.java}.

### Measured gains

Each optimized version has Accepted and reduces time or memory by at
least 30% against the base version in the same language. The base
sources are retained. Negative reduction means increased cost. The
asterisk concerns the rating target only.

- `1084_geometry_optimized.java`: time reduction +25.60%; memory
  reduction +49.11%; base: `1084_geometry.java`.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1084_geometry_parsing_optimized.rs`. Replace the simple Rust full-input
read_to_string, token splitting and f64 parsing with bounded integer
byte input. Keep the same circle-area formula; format the result through
printf rather than Rust formatting. The base never used scanf.

Accepted #11328987 (Rust 1.75 x64): **0.015 s / 88 KB**. Archived comparison: `1084_geometry.rs` (Rust 1.75 x64) — 0.031 s / 268 KB (#11279037).

## Language notes

In the rating snapshot of 2026-10-31, the following base implementations
already meet the time and memory targets. Their existing files are kept
as the base solutions; the rating target needs no additional
implementation for these languages.

- [1084_geometry.cpp](1084_geometry.cpp).
- [1084_geometry.go](1084_geometry.go).
- [1084_geometry.rs](1084_geometry.rs).

- C++ takes `π` as `acos(-1)`, since `M_PI` is not part of standard C++.
- Java formats the answer with `Locale.US` to get a decimal point.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1084_geometry.cpp](1084_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 148 KB | 11279033 |
| [1084_geometry.go](1084_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.031 s | 1088 KB | 11279034 |
| [1084_geometry.java](1084_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.125 s | 1792 KB | 11279036 |
| [1084_geometry.py](1084_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.062 s | 376 KB | 11279035 |
| [1084_geometry.rs](1084_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.031 s | 268 KB | 11279037 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1084_geometry_optimized.java](1084_geometry_optimized.java) | Java 1.8 | geometry | O(1) | AC | 0.093 s | 912 KB | 11304545 |
| [1084_geometry_parsing_optimized.rs](1084_geometry_parsing_optimized.rs) | Rust 1.75 x64 | geometry, parsing | O(1) | AC | 0.015 s | 88 KB | 11328987 |
