# 1111. Sorting squares by their distance to a point

[Timus 1111](https://acm.timus.ru/problem.aspx?space=1&num=1111) · difficulty 383 · geometry

Original problem on Timus; its author and source are not given.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `n` filled squares (`1 ≤ n ≤ 50`), each given by two opposite
corners with integer coordinates in `(−9999, 9999)`; the squares may be
turned at any angle, and a square may shrink to a single point. The
distance from a point `P` to a square is the length of the shortest
segment from `P` to a point of the square, so it is 0 when `P` lies
inside. Print the square numbers sorted by distance, the smaller number
first on ties.

The original statement says precision 10^-14 is sufficient for
comparing distances. Exact rational comparison avoids rounding and
preserves the required input-index tie break.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

`n`, then `n` lines `x1 y1 x2 y2` with two opposite corners, then the
line `x y` of `P`.

**Query-coordinate interpretation.** The original statement does not explicitly specify the numeric type of P. This archive uses integer coordinates for P, consistent with the accepted implementations and a [historical correction request](https://acm.timus.ru/forum/thread.aspx?id=41688). No magnitude bound is stated for these coordinates. Fractional query coordinates are outside this explicitly accepted interpretation.

## Output

The square numbers (1-based) in sorted order, separated by spaces.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
3
-1 -1 1 1
4 -1 6 1
-6 -1 -4 1
0 0
```

Output:

```
1 2 3
```

## Solution

Handle h=|D|²=0 first: the square is its single corner, with squared
distance |q|²/4, and contains P only when q=(0,0). For h>0 the side
directions are nonzero, so the two projection inequalities characterize
containment, including the boundary. The formula dividing by 8h is
used only in this nondegenerate branch.

Look at each square from its centre `C`, with `D = (x2 − x1, y2 − y1)`
the diagonal. Its sides run along `D` turned by `±45°`, that is along
`D ± D⊥`, where `D⊥` is `D` turned by `90°`. With the doubled offset
`q = 2P − (x1 + x2, y1 + y2)`, all integer, the projections of `q` on the
two side directions are `s1 = |q · (D + D⊥)|` and `s2 = |q · (D − D⊥)|`,
and, for h>0, `P` is inside exactly when both are at most `h = |D|²`. Outside, the
excess `a = max(0, s1 − h)` and `b = max(0, s2 − h)` give the squared
distance `(a² + b²) / (8h)`, and a point square has `|q|² / 4`.

Every squared distance is thus an exact fraction of integers, and two of
them are compared by cross-multiplying, with the input index breaking
ties. Read `P` and compute every expression involving it with arbitrary-
precision integers; only the bounded corner coordinates and denominators
use fixed-width integers. There are `O(n log n)` comparisons. If `L` is
the maximum decimal length of a coordinate of `P` (at least 1), a
schoolbook-arithmetic upper bound is `O(n L² + n log n L)` time and
`O(n L)` working memory. The denominators have bounded size.

Pitfalls:

- ties are common, from symmetric squares and from `P` inside several of
  them, so the comparison must be exact: floating point can order two
  equal distances either way;
- the bounds on square corners do not bound `P`. Test `09` has two
  equal distances, but the square numerator is `2^64`: widening only
  the final comparison is too late. Even 128 bits cannot handle every
  allowed `P`, so parsing, projections, squares and comparisons must
  all support arbitrary precision;
- the given corners are opposite, not adjacent, and either diagonal in
  either direction describes the same square.

The answers were checked against a separate exact computation with
fractions: the four corners are built explicitly, containment is tested
by cross products, and the distance is the least distance to the four
sides as segments. Hundreds of random sets, many with ties, agreed.

## Optimized solutions

optimized Java. Keep exact rational ordering of distances, but subtract the common |P|² from every squared distance before comparing. The reduced numerator magnitudes grow at most linearly with query magnitude, with bounded quadratic corrections: use side projections and bounded corrections instead of squaring large BigInteger values for each square. A collapsed square is handled as a point; an interior point has reduced distance -|P|² and is then bounded by the square coordinates. Corrections use at most two squares below (8·10^8)², safely within long. Compare scaled numerators exactly, and use stable merge sort on primitive indices to retain input-ID order on ties. For L query bits, decimal parsing has a conservative O(L²) bound; the distance construction and bounded-denominator comparisons cost O(nL log(n+1)), with O(nL) stored bits plus O(n) indices. Fixed byte I/O replaces Scanner and the complete output builder.

Optimized C++ and Rust preserve exact squared-distance fractions and sort by cross multiplication, breaking ties by input index. Comparison products reuse backing buffers. Both parse unrestricted query coordinates directly in groups of nine decimal digits, matching their base-10⁹ limbs. Rust parses byte tokens, stores square coordinates and indices in fixed arrays and writes through one fixed byte buffer using the C runtime.

The readable basic implementations remain available. Basic C++, Python and Rust supply qualifying coverage; Java uses its separate optimized implementation. Basic Go supplies source-bound qualitative coverage because no eligible foreign rivals exist, so its numerical rank remains unknown. The archived additional Go implementation is absent from the current tables and has no current target marker.

## Language notes

Basic C++ and Rust use signed multiword integers, Go uses math/big.Int, Java uses BigInteger and Python uses native integers with its decimal conversion limit disabled. They compute exact projection-based squared distances, compare fractions by cross multiplication and break ties by original index. Basic Go uses sort.Slice with an explicit index tie break. It has a source-bound qualitative approval against the Accepted optimized C++ reference because no eligible foreign Go rivals exist; its numerical rank remains unknown. The slower additional Go implementation has no separate applied approval and is preserved in the private archive. This observed paired-time difference is distinct from an unknown numerical rank. Apply the shared [rating criteria](../../../docs/RATING_CRITERIA.md), including sparse cohorts, the time tick and memory exemption strictly below 1024 KB.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1111_geometry.cpp](1111_geometry.cpp) | G++ 13.2 x64 | geometry | O(n L² + n log n L) | AC | 0.015 s | 428 KB | 11325584 |
| [1111_geometry.go](1111_geometry.go) | Go 1.14 x64 | geometry | O(n L² + n log n L) | AC | 0.015 s | 1276 KB | 11325574 |
| [1111_geometry.java](1111_geometry.java) | Java 1.8 | geometry | O(n L² + n log n L) | AC | 0.125 s | 3916 KB | 11325557 |
| [1111_geometry.py](1111_geometry.py) | Python 3.12 x64 | geometry | O(n L² + n log n L) | AC | 0.078 s | 624 KB | 11298025 |
| [1111_geometry.rs](1111_geometry.rs) | Rust 1.75 x64 | geometry | O(n L² + n log n L) | AC | 0.031 s | 228 KB | 11325609 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1111_geometry_optimized.cpp](1111_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(n L² + n log n L) | AC | 0.015 s | 208 KB | 11310910 |
| [1111_geometry_optimized.rs](1111_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(n L² + n log n L) | AC | 0.015 s | 88 KB | 11345758 |
| [1111_geometry_optimized.java](1111_geometry_optimized.java) | Java 1.8 | geometry | O(L²+n·L·log(n+1)) | AC | 0.109 s | 684 KB | 11345773 |
