# 1572. Clearance of flat covers through an opening

[Timus 1572](https://acm.timus.ru/problem.aspx?space=1&num=1572) · difficulty 146 · geometry

Original problem by Alexander Ipatov and Alex Samsonov, from the USU Junior Contest (the Fourteenth Open Team Programming Contest for Schoolchildren of the Sverdlovsk Region), October 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

The opening of a well and up to 100 manhole covers are each a circle
(type 1, size = radius), a square (type 2) or an equilateral triangle
(type 3, size = side), with integer sizes 1 … 100. A flat cover may be
turned and moved in space in any way. Count the covers that can be
dropped into the well.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Line 1 contains the well type and size, separated by a space. Line 2 contains N (1 ≤ N ≤ 100). Each of the next N lines contains one cover type and size, separated by a space. Circle=1, square=2, equilateral triangle=3. Circle size is its radius; square and triangle sizes are their side lengths. Sizes are integers from 1 to 100.

## Output

The number of covers that fit through.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
2 12
4
3 28
1 8
2 17
3 18
```

Output:

```
2
```

### Example 2

Input:

```
1 7
3
2 14
1 8
3 16
```

Output:

```
2
```

## Solution

A cover held upright and pushed straight down meets the plane of the
opening along parallel chords of itself, so it passes when, in some
direction, its longest chord fits into the opening. The cover's best
direction gives a circle's diameter 2 r, a square's side a and a
triangle's height a·√3/2 (the chords parallel to a height). The opening
holds segments up to its longest one: a circle's diameter 2 R, a
square's diagonal A·√2 and a triangle's side A.

Squared and multiplied by 4, all these lengths are integers: 16 r², 4 a²
and 3 a² for the covers, 16 R², 8 A² and 4 A² for the well, so the
comparison is exact and a cover that just touches still passes. `O(N)`.
The answers agree with an independent program for every pair of a well
and a cover of any shape and size.

Pitfalls:

- the size of a circle is its radius, not its diameter;
- a triangle passes by its height, not by its side, so a triangle of
  side 16 still goes into a square well of side 10 (test 06);
- equal sizes pass: a square of side 14 goes through a circle of
  radius 7 (the second example), so floating-point comparisons need care.

The threshold is necessary even for arbitrary continuous motion from above to below the opening plane. When a circular cover centre crosses, the intersection contains a diameter 2r; a square has a central chord of length at least its side a. For a triangle consider when the median of its three vertex heights crosses zero: one other height is nonpositive and the other nonnegative, with equality allowed. The intersection joins the median-height vertex to the opposite edge, possibly at its endpoint, so its length is at least the altitude a√3/2. If two vertices lie in the plane, their whole edge is present and has length a, also at least that altitude. Coincident-plane cases contain the whole cover and satisfy the same bound. The segment must lie inside the opening and cannot exceed its longest segment. Sufficiency follows by holding the cover upright with horizontal extent equal to its threshold, aligning it within a longest opening segment, and translating down: every intersection chord stays inside that segment.

## Optimized solutions

Java uses a 4096-byte integer input buffer instead of Scanner; exact scaled-square geometry is unchanged. Python parses in 4096-byte chunks, compares and discards each cover instead of retaining a list, then flushes before direct exit. Both keep O(N) geometric work and O(1) numeric state, plus token buffers. Current paired observations show lower Java time and memory, and lower Python time with higher memory. The slower duplicate Rust parser is preserved privately; its qualifying readable basic remains.

## Language notes

Let I be the input-byte count. Basic C++, Go and Java consume and compare one cover at a time, retaining O(1) numeric state plus bounded parser buffers for the stated small integer fields. Basic Python retains the full split input and a list of N cover tuples; basic Rust retains its input String and a vector of 2N+3 integers. These two readers use O(I+N) auxiliary storage, which is O(N) for the stated bounded-width fields and ordinary layout. Optimized Python discards each parsed cover and keeps its fixed 4096-byte input chunk plus a bounded token tail; optimized Java also uses a fixed input buffer. Every implementation performs O(N) geometric comparisons.

Qualification follows the shared [rating criteria](../../RATING_CRITERIA.md), using paired measurements from each source and runtime. A candidate strictly below 1024 KB is compared on time only. Basic versions remain for correctness and readability; an already qualifying basic covers its family without a duplicate. Different runtimes and single timer ticks do not establish causal algorithmic speedups.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1572_geometry.cpp](1572_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 128 KB | 11287799 |
| [1572_geometry.go](1572_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.031 s | 1072 KB | 11287801 |
| [1572_geometry.java](1572_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.140 s | 1776 KB | 11287805 |
| [1572_geometry.py](1572_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.093 s | 384 KB | 11287803 |
| [1572_geometry.rs](1572_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.031 s | 228 KB | 11287810 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1572_geometry_optimized.java](1572_geometry_optimized.java) | Java 1.8 | geometry | O(N) | AC | 0.078 s | 340 KB | 11304529 |
| [1572_geometry_optimized.py](1572_geometry_optimized.py) | Python 3.12 x64 | geometry | O(n) time; O(1) state plus bounded token buffers | AC | 0.078 s | 720 KB | 11325457 |
