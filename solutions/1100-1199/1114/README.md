# 1114. Distributing Balls Among Boxes

[Timus 1114](https://acm.timus.ru/problem.aspx?space=1&num=1114) · difficulty 194 · combinatorics, math

Original problem from the first selection contest for the Bulgarian IOI team.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `N` boxes in a row (`1 ≤ N ≤ 20`), `A` identical red balls and
`B` identical blue balls (`0 ≤ A, B ≤ 15`). Any number of balls, of
either colour, may go into each box, boxes may stay empty and balls may
stay unused. Count the different placements.

Time limit: 0.6 seconds. Memory limit: 64 MB.

## Input

`N A B` on one line.

## Output

The number of placements.

## Checking

Compare one integer token. The cases include no balls, one box, uneven counts and the largest product, which exceeds the signed 64-bit range.

## Examples

### Example 1

Input:

```
3 2 1
```

Output:

```
40
```

## Solution

Treat the colours independently. A placement of at most `A` red
balls in `N` labelled boxes uniquely extends to exactly `A` balls in
`N + 1` boxes: put every unused ball in the extra box. Conversely, discard
that extra box. Stars and bars counts these weak compositions as
`C(N + A, N)`. Multiplying the independent red and blue counts gives
`C(N + A, N) × C(N + B, N)`.

The readable C++, Go, Java and Rust bases build Pascal's triangle with
`TOP = 40`, then make two lookups. Time and space are `O(TOP²)`; the
needed indices are at most 35. Python calls `math.comb` twice without
a table. All bounds are fixed, so these programs are `O(1)` with respect
to the stated input limits. All five original Accepted files remain.

The requested coefficients are at most `C(35,15) = 3247943160 < 2^32`;
this does not mean every entry of the larger Pascal table fits 32 bits.
The maximum answer is `10549134770590785600`, above signed 64 bits but
below `2^64`. C++, Go and Rust use unsigned 64-bit products; Java keeps
the product's low 64 bits and prints them with `Long.toUnsignedString`.
Python integers are unbounded.

## Optimized solutions

For each colour let m be its supply. Java sets k=m and r=N. Go uses symmetry and sets k=min(N,m), r=N+m−k. Start with 1. At step i multiply by r+i and divide by i to obtain C(r+i,i), so the division is exact. After k steps this is C(N+m,m). Before division the product is at most 15·C(35,15), within signed 64 bits. Both implementations need O(A+B+1) arithmetic operations and O(1) working words.

## Language notes

Go reads all I bytes and splits them into fields, using O(I) input space. Java parses three ASCII integers directly from the stream and emits an unsigned decimal string. This avoids Scanner at the cost of manual parsing. Both compact implementations avoid the Pascal table. Go uses less measured memory at the same time. The other three languages meet the target with their basic versions. Java records both lower time and lower memory than its basic version.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1114_combinatorics.cpp](1114_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(TOP^2) | AC | 0.001 s | 124 KB | 11331140 |
| [1114_combinatorics.go](1114_combinatorics.go) | Go 1.14 x64 | combinatorics | O(TOP^2) | AC | 0.031 s | 1108 KB | 11331011 |
| [1114_combinatorics.java](1114_combinatorics.java) | Java 1.8 | combinatorics | O(TOP^2) | AC | 0.125 s | 1624 KB | 11331045 |
| [1114_combinatorics.py](1114_combinatorics.py) | Python 3.12 x64 | combinatorics | O(1) under fixed bounds | AC | 0.078 s | 372 KB | 11279224 |
| [1114_combinatorics.rs](1114_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(TOP^2) | AC | 0.015 s | 216 KB | 11331108 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1114_combinatorics_optimized.go](1114_combinatorics_optimized.go) | Go 1.14 x64 | combinatorics | O(I+A+B) time; O(I) space | AC | 0.031 s | 912 KB | 11341569 |
| [1114_combinatorics_math_optimized.java](1114_combinatorics_math_optimized.java) | Java 1.8 | combinatorics, math | O(A+B) exact coefficient steps; bounded storage | AC | 0.093 s | 368 KB | 11341590 |
