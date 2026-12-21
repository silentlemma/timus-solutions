# 1255. Packing 1 × K rectangles into a square

[Timus 1255](https://acm.timus.ru/problem.aspx?space=1&num=1255) · difficulty 282 · math

Original problem by Stanislav Vasilyev and Alexey Lakhtin, from the Ural State University Open Team Contest, March 15, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

How many 1 × K rectangles fit, without overlapping and parallel
to the sides, into an N × N square (1 < N, K < 10 000)?

Time limit: 1 second. Memory limit: 64 MB.

## Input

Two integers N and K.

## Output

The largest number of rectangles.

## Checking

Compare the single integer answer as a token. Surrounding whitespace is ignored.

## Examples

### Example 1

Input:

```
11 4
```

Output:

```
30
```

## Solution

If K > N nothing fits. Otherwise write N = qK + r with 0 ≤ r < K and let
s = min(r, K − r). The answer is

```text
(N² − s²) / K
```

and it is always a whole number, since N ≡ r and so N² ≡ r² ≡ (K − r)²
modulo K.

That many fit:

- for r ≤ K/2, rectangles lying along the rows fill the first qK columns of
  every row, and rectangles standing along the columns fill the last r
  columns in all but r rows, leaving an r × r corner empty;
- For r > K/2, tile (q−1) strips of width K along the top and then (q−1) more along the left of the remaining board. In the remaining square of side K+r place an r × K block in its top left corner and rotate it by 90°, 180° and 270° about the centre to get the other three blocks. These disjoint blocks leave a central square of side K−r.

Even for fractional placements, round both coordinates of every lower left corner down. The board and rectangle dimensions are integers, so containment is preserved. Any separating inequality x + width ≤ x′ still holds after flooring both coordinates, and likewise on the other axis. Hence no overlap is introduced and we can count whole cells.

Colour a cell by (row + column) mod K, using zero-based indices. Each rectangle uses each colour once. The qK full rows and the first qK columns of the remaining r rows give qN + qr cells per colour. In the final r × r corner a colour c occurs as many times as the overlap of the residues 0,…,r−1 and c minus those residues modulo K. Two such intervals share at least max(0, 2r−K) positions, attained for c = K−1. The smallest class thus contains qN + qr + max(0, 2r−K) = (N²−s²)/K cells, proving the upper bound.

Pitfalls:

- the leftover square has side min(r, K − r), not r: for N = 7, K = 4,
  r = 3 but only a 1 × 1 hole is left, and 12 rectangles fit (test 08);
- N² is at most 99,980,001 (N = 9999, test 03), which still fits in 32 bits.

The formula was compared with an exhaustive search for all N and K from
2 to 7.

## Optimized solutions

Java computes zero for N<K. Otherwise it takes r=N mod K and s=min(r,K−r) and returns (N²−s²)/K. Once both numbers are read, the same byte buffer can hold the digits of the answer.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Java** — less time, less memory.

## Language notes

All five languages evaluate the formula with integer arithmetic. The Java optimization changes only I/O and storage. The calculation takes constant time and space under the stated bounds. For an input of I bytes, reading adds O(I) time and retaining it in Python and Rust adds O(I) space.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1255_math.cpp](1255_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 112 KB | 11343988 |
| [1255_math.go](1255_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1056 KB | 11343985 |
| [1255_math.java](1255_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1560 KB | 11343990 |
| [1255_math.py](1255_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 304 KB | 11344011 |
| [1255_math.rs](1255_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 216 KB | 11343989 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1255_math_optimized.java](1255_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 348 KB | 11331206 |
