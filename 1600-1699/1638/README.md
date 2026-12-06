# 1638. Distance Between Pages on a Shelf

[Timus 1638](https://acm.timus.ru/problem.aspx?space=1&num=1638) · difficulty 66 · math

Original problem by Alex Samsonov, from the Thirteenth Ural State University Open Team Programming Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

One hundred bound volumes stand tightly packed, numbered from left to right, with their spines facing out. Each has a block of pages of thickness p and two covers, each of thickness c. Find the straight distance, perpendicular to the pages, from the first-page boundary of volume a to the last-page boundary of volume b; a and b may be equal. With this orientation, the first page faces right and the last page faces left. All thicknesses and distances are in millimetres.

Time limit: 1 second. Memory limit: 64 MB.

## Input

One line contains four integers p,c,a,b, each in 1..100: page-block thickness, thickness of each cover, start volume and end volume.

## Output

The length of the path.

## Checking

The repository uses `judging: tokens`: require one decimal integer token with the expected spelling. Leading/trailing whitespace is ignored; extra or missing tokens, decimal-point notation and different integer spellings fail. No floating tolerance or alternative witness applies.

## Examples

### Example 1

Input:

```
7 3 4 6
```

Output:

```
19
```

## Solution

The trick is where the pages lie. A book standing on a shelf with its
spine outwards has its first page on the right and its last page on the
left, so the first page of volume a touches the cover facing volume
a + 1, and the last page of volume b touches the cover facing volume
b − 1. With w = pages + 2 · covers for a whole volume:

- a < b: only the right cover of a, the volumes in between and the left
  cover of b: 2 · cover + (b − a − 1) · w;
- a > b: the reverse path also crosses all pages of both volumes:
  2 · pages + 2 · cover + (a − b − 1) · w;
- a = b: just the pages of that volume.

`O(1)`.

Pitfalls:

- the intuitive answer for volumes 1 and 2 is a whole book or two, but
  the forward path crosses only the two covers;
- the reverse direction is much longer (test 02).

Absolute page coordinates provide an independent way to validate the three cases: with whole=p+2*c, the first boundary of a is (a-1)*whole+c+p and the last boundary of b is (b-1)*whole+c. Their absolute difference is the answer. The bundled runner uses saved answers and the declared basic C++ reference for generated inputs; it does not itself run a separate random comparison.

## Optimized solutions

optimized Java implementation. Java keeps the same three book-orientation cases. With whole=pages+2*cover, forward travel crosses 2*cover+(stop-start-1)*whole; reverse travel crosses 2*pages+2*cover+(start-stop-1)*whole; the same volume contributes pages. A 256-byte input buffer and 128-byte raw output buffer avoid Scanner and general string formatting. The arithmetic remains bounded int; time and auxiliary space O(1).

The shorter Python alternative multiplies the absolute volume-index difference by a whole-volume thickness, then adjusts by one page block according to direction. The same-volume case returns the page-block thickness.

## Language notes

All versions use bounded integer arithmetic; whole-volume thickness is at most 300 and the distance at most 29800, so 32-bit arithmetic is sufficient. O(1) in the table describes the four-value arithmetic. Reading I raw input bytes takes O(I); Python line/all-input splitting and Rust read_to_string retain O(I) bytes. C++ uses scanf, Go fmt.Scan, teaching Java Scanner, and the Java alternative has fixed 256-byte input, 128-byte output and 20-byte digit arrays. Its distance routine keeps the three cases; the short Python alternative uses the index difference and adjusts by one page block.

Current source-matched C++, Go, Rust and basic CPython qualify under the [shared criteria](../../RATING_CRITERIA.md). The Java alternative supplies qualifying Java coverage while its readable Scanner base remains. The distinct compact CPython also qualifies. There is no need to duplicate a base that already serves both roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1638_math.cpp](1638_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11288456 |
| [1638_math.go](1638_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1060 KB | 11288457 |
| [1638_math.java](1638_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1616 KB | 11288459 |
| [1638_math.py](1638_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 364 KB | 11288458 |
| [1638_math.rs](1638_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 240 KB | 11303473 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1638_math_optimized.java](1638_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 372 KB | 11335717 |
| [1638_math_optimized.py](1638_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 392 KB | 11335711 |
