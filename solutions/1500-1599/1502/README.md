# 1502. Summing Values Across All Tiles

[Timus 1502](https://acm.timus.ru/problem.aspx?space=1&num=1502) · difficulty 74 · math

Original problem: folklore, prepared by Stanislav Vasiliev, from the Yekaterinburg quarterfinal of the 31st ACM ICPC, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A domino set has one tile for every unordered pair of numbers of dots
from 0 to N (1 ≤ N ≤ 10000), doubles included. Find the total number of
dots in the set.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

N.

## Output

The total number of dots.

## Checking

The exact-text runner normalizes CRLF and CR to LF when reading expected and actual output, removes trailing whitespace from each whole text, then compares the remainder literally. Leading whitespace, internal spacing and extra tokens remain significant.

## Examples

### Example 1

Input:

```
4
```

Output:

```
60
```

## Solution

Count how often each end value appears. A value v sits on one end of
each tile v–w with w ≠ v, which is N tiles, and on both ends of the
double v–v: N + 2 ends in all. So the dots add up to
(N + 2)·(0 + 1 + … + N) = (N + 2)·N·(N + 1)/2. `O(1)`.

Pitfalls:

- the double counts its value twice (test 02);
- for N = 10⁴ the answer is about 5·10¹¹ and needs 64 bits (test 04).

## Optimized solutions

optimized Python implementation. Keep the exact formula N(N+1)(N+2)/2, dividing the even product N(N+1) before the last multiplication. Read/write binary file descriptors directly at module scope, without imports or an explicit early interpreter exit. No answer table or floating point. For N≤10000, constant arithmetic work and bounded-size integer state; the readable formula version remains.

The Java alternative keeps the same formula and parses digits directly from System.in instead of using Scanner. Its wide integer arithmetic covers the full input range.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Go implementation. Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a reused output buffer. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

optimized Rust implementation evaluates the same closed formula N(N+1)(N+2)/2 with bounded 64-bit arithmetic. It reads the input bytes, parses the integer and writes the single decimal result into a fixed output buffer. Time and arithmetic state are O(1) under N<=10000; retained input bytes are additional storage. The simple Rust formula implementation remains available.

## Language notes

All implementations use the same formula. Native teaching versions use 64-bit arithmetic; Python uses bounded-size integers for this input range. Java byte parsing, Go specialized I/O and Rust decimal output affect constant overhead, not the mathematics. The optimized Python file performs the formula at module scope with binary descriptors.

After applying the shared 0.015-second floor, both Rust receipts have equal comparison time. The optimized receipt records lower memory, supporting its role; the raw sub-tick time alone does not demonstrate a speedup.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1502_math.cpp](1502_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 112 KB | 11333860 |
| [1502_math.go](1502_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1060 KB | 11333024 |
| [1502_math.java](1502_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1564 KB | 11333864 |
| [1502_math.py](1502_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 448 KB | 11333859 |
| [1502_math.rs](1502_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 228 KB | 11333940 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1502_math_optimized.java](1502_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 308 KB | 11333863 |
| [1502_math_optimized.py](1502_math_optimized.py) | Python 3.12 x64 | math | O(1) bounded arithmetic | AC | 0.062 s | 284 KB | 11327845 |
| [1502_math_optimized.go](1502_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 940 KB | 11333858 |
| [1502_math_optimized.rs](1502_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.001 s | 200 KB | 11335730 |
