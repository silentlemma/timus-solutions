# 1490. Counting tiles that intersect the open disk

[Timus 1490](https://acm.timus.ru/problem.aspx?space=1&num=1490) · difficulty 196 · math

Original problem by Alexander Ipatov, from the Thirteenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 14, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A closed disk of integer radius R (1 ≤ R ≤ 10⁵) is centred at the common corner of four unit floor tiles. A tile is damaged if at least two of its points belong to the disk. Count the damaged tiles. Time limit 1 second, memory limit 64 MB.

## Input

R.

## Output

The number of spoiled tiles.

## Checking

The local checker normalizes line endings and ignores trailing whitespace. Leading spaces and extra tokens matter.

## Examples

### Example 1

Input:

```
6
```

Output:

```
132
```

### Example 2

Input:

```
13
```

Output:

```
568
```

## Solution

The examples show that the whole disc counts, not only its rim. A tile
meets the disc in more than one point exactly when its corner nearest
to the centre lies strictly inside the disc; a tile whose nearest corner
lies on the circle touches it in that single point.

By symmetry count one quarter and multiply by 4. There the tile with
lower-left corner (i, j) counts when i² + j² < R², so column i holds
⌊√(R² − i² − 1)⌋ + 1 tiles, for i from 0 to R − 1. An integer square
root keeps this exact. The answer reaches about π·10¹⁰ and needs 64
bits. `O(R)`.

## Optimized solutions

Java and Rust keep a column height y, initially R. While x² + (y−1)² ≥ R², decrease y. The height never increases, so at most R decrements suffice in total. Rust updates the squares by adding or subtracting successive odd numbers. Go retains the corrected square root and uses specialized I/O. All three measured times are lower, although a single tick does not prove a stable gain.

Java parses buffered bytes and writes decimal digits manually, adding conversion code. Rust uses a C entry point with scanf and printf. Its unsafe calls require matching argument types, terminated format strings and valid pointers.

## Language notes

For the basic versions Python uses isqrt and the other languages correct a floating estimate with integer comparisons. All scans take O(R) time and O(1) working words. The bound 4R² ≤ 4·10¹⁰ fits in 64 bits. Python uses arbitrary precision.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1490_math.cpp](1490_math.cpp) | G++ 13.2 x64 | math | O(R) | AC | 0.015 s | 128 KB | 11287181 |
| [1490_math.go](1490_math.go) | Go 1.14 x64 | math | O(R) | AC | 0.031 s | 1088 KB | 11287183 |
| [1490_math.java](1490_math.java) | Java 1.8 | math | O(R) | AC | 0.109 s | 1612 KB | 11287185 |
| [1490_math.py](1490_math.py) | Python 3.12 x64 | math | O(R) | AC | 0.078 s | 472 KB | 11287184 |
| [1490_math.rs](1490_math.rs) | Rust 1.75 x64 | math | O(R) | AC | 0.031 s | 232 KB | 11287186 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1490_two_pointers_optimized.java](1490_two_pointers_optimized.java) | Java 1.8 | two_pointers | O(R) time; O(1) working state | AC | 0.078 s | 352 KB | 11327524 |
| [1490_math_optimized.go](1490_math_optimized.go) | Go 1.14 x64 | math | O(R) | AC | 0.015 s | 936 KB | 11333036 |
| [1490_two_pointers_optimized.rs](1490_two_pointers_optimized.rs) | Rust 1.75 x64 | two_pointers | O(r) time; O(1) space | AC | 0.015 s | 76 KB | 11328689 |
