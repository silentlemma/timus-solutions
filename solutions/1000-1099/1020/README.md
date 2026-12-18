# 1020. The length of a thread around round nails

[Timus 1020](https://acm.timus.ru/problem.aspx?space=1&num=1020) · difficulty 100 · geometry

Original problem from the Second Team Programming Contest for Schoolchildren of the Sverdlovsk Region, October 7, 2000. Original authors: Alexander Petrov and Nikita Shamgunov.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`N` round nail heads (`1 ≤ N ≤ 16`) of the same radius `R` stand at the
vertices of a convex polygon, given in order around it (clockwise or
counter-clockwise); the heads do not overlap and the coordinates are at most
100 in absolute value. A thread is pulled tight around all the heads. Find
its length, rounded to two digits after the decimal point.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N` and the real number `R`, then `N` lines with the real coordinates of the
centres, in order around the polygon.

## Output

The length of the thread with two digits after the decimal point.

## Checking

The finite local fixtures require one nonnegative number with exactly two decimal places. Ordinary fixtures require exact equality. The boundary regression allows the known outputs 14.28 or 14.29; the huge-radius regression permits eight binary64 ULPs at its expected magnitude. These two fixture-specific budgets exercise the explicitly accepted limitations; they do not prove full-domain cent accuracy or describe the original judge.

## Examples

### Example 1

Input:

```
3 1
0 0
3 0
0 4
```

Output:

```
18.28
```

### Example 2

Input:

```
1 2.5
1.5 -2.0
```

Output:

```
15.71
```

## Numerical limitation accepted for this archive

The original statement does not give an upper bound for R. With a single
nail, nonoverlap imposes no such bound either. These implementations retain
binary64 arithmetic: at a huge radius such as R = 10^15 they cannot
guarantee correct cents, even though they format two decimal places. For
example, the exact circumference rounds to 6283185307179586.48; its cents
cannot be represented by binary64 at that magnitude. Decimal formatting
of an already rounded binary64 value does not restore the lost precision.
Still larger radii can also overflow binary64; the accepted huge-radius
limitation includes its finite precision and representable range.

The archive owner explicitly accepted this limitation instead of adding
arbitrary-precision arithmetic to every teaching and optimized version.
This is an exception to archive acceptance, not a bound in the original
statement or a claim of full-domain decimal accuracy. The local ULP-budget
checker is not proof of correct cent rounding for huge radii.

## Boundary-rounding limitation accepted for this archive

Ordinary finite coordinates can also lie extremely close to a rounding
boundary. With N=2, R=1 and centres (87,0), (91.000907346410207,0), the exact
length is 14.2850000000000004769... and rounds to 14.29. Binary64 conversion
and arithmetic instead lead these implementations to print 14.28. This is
ordinary floating-point rounding error, not a different geometric formula.

The archive owner explicitly accepts this last-cent boundary limitation
and retains double arithmetic in every language. No guarantee of strictly
correct decimal rounding for every real-valued input is claimed. This
exception also does not strengthen the relatively loose local checker
into a proof of cent-accurate output. Other algorithm and input-range
requirements remain in force.

## Solution

The thread consists of straight segments and arcs. Each straight segment is
tangent to two neighbouring heads on the outer side, so it is the side
between their centres shifted outwards by `R`: its length equals the side of
the polygon. At a nail the thread turns from one side's direction to the
next one's along an arc of radius `R`, by the exterior angle of the polygon
at that vertex. The exterior angles of a convex polygon add up to a full
turn, `2π`, so all the arcs together make one circle of radius `R`.

Answer: the perimeter of the polygon plus `2πR`, `O(N)`.

The `O(N)` bound counts geometric operations on floating-point coordinates.
The teaching versions store `O(N)` coordinate values; optimized C++ and
Java keep only the first/previous points, with `O(1)` geometric state.
Python and Rust retain complete input and add `O(I)` bytes for input
preparation, where `I` is input length. Optimized Java also has a growable
`O(T)` current-token buffer, with `T` the longest token length, plus fixed
I/O buffers. Reading the input costs `O(I)` byte processing; numeric-token
conversion has its own length-dependent cost. Here `N <= 16`.

Pitfalls:

- `N = 1`: the thread is just the circle `2πR`; `N = 2`: the "perimeter"
  is the distance there and back;
- the polygon may be given clockwise — the formula does not care;
- print with exactly two decimals.

## Optimized solutions

C++ walks the polygon as coordinates arrive, retaining only the first and previous point instead of the vertex arrays. Java retains the same streaming perimeter and uses a reusable growable character array for the current number. Double.parseDouble still receives a new String; this is not a custom floating-point parser. The fixed input buffer is 1 KB, and formatting uses BigDecimal.valueOf(length), scale two, HALF_UP and toPlainString. These formatting steps do not undo binary64 precision loss. The accepted numerical limitations above apply to every version.

Keep the readable implementations and use the exact-source receipts in the solution tables under the shared [rating criteria](../../RATING_CRITERIA.md).

## Language notes

The same formula everywhere. The simple Java solution parses and prints
with `Locale.US`, so that the decimal separator is a point.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1020_geometry.cpp](1020_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 224 KB | 11278243 |
| [1020_geometry.go](1020_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.015 s | 1084 KB | 11278244 |
| [1020_geometry.java](1020_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.109 s | 2096 KB | 11278246 |
| [1020_geometry.py](1020_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.062 s | 392 KB | 11278245 |
| [1020_geometry.rs](1020_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.031 s | 264 KB | 11278249 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1020_geometry_optimized.cpp](1020_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 156 KB | 11303701 |
| [1020_geometry_optimized.java](1020_geometry_optimized.java) | Java 1.8 | geometry | O(N) | AC | 0.093 s | 796 KB | 11326599 |
