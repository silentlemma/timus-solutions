# 1327. Counting Odd Days

[Timus 1327](https://acm.timus.ru/problem.aspx?space=1&num=1327) · difficulty 47 · math

Original problem by Den Raskovalov, from the Tenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A computer loses a fuse on every odd working day: on day 1, then on day
3, on day 5 and so on. Count the fuses lost from day A to day B
inclusive, 1 ≤ A ≤ B ≤ 10 000.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Integers A on the first line and B on the second, 1 ≤ A ≤ B ≤ 10000.

## Output

The number of fuses.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
3
9
```

Output:

```
4
```

### Example 2

Input:

```
20
30
```

Output:

```
5
```

## Solution

Days 1 to x hold ⌊(x + 1) / 2⌋ odd days. The odd days from A to B are
those up to B minus those up to A − 1, which gives
⌊(B + 1) / 2⌋ − ⌊A / 2⌋. `O(1)`.

Pitfalls:

- a range of a single day gives 1 for an odd day and 0 for an even one
  (tests 03 and 04);
- both ends count when they are odd (tests 01 and 07).

## Optimized solutions

The optimized Java solution parses the two numbers byte by byte from `System.in` instead of using `Scanner`. The prefix-count formula is unchanged.

The Python alternative keeps the odd-day prefix formula, (B+1)//2-A//2. It converts two byte tokens from the complete input, flushes stdout and calls `os._exit(0)`. Arithmetic on the bounded endpoints is O(1); reading and splitting I input bytes takes O(I) time and storage. Skipping normal interpreter finalization does not change the algorithm and gives no portable speed or memory guarantee. The readable basic version remains.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Go implementation. Use direct typed conversion over a 256-byte refill buffer and compact output with complete writes. Signed integer conversion accumulates negative values directly, including the signed minimum; no reflection-based input or generic output dispatch is needed. Specialize token conversion and numeric output to the types actually used, removing unused generic branches while retaining the algorithm and comments.

## Language notes

The cached 18 November 2026 comparison is historical evidence, not a
live leaderboard. Current admission follows the shared
[rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for
all required metrics. Below 1024 KB only time counts; otherwise time
and memory both count. There is no separate first-place requirement
or 30% improvement alternative. Eligible rivals below 0.015 s are
excluded, not raised to that floor; equal results share a rank.

With 1–10 exact-version rivals, use reference position min(3, count)
instead of rank, with the larger of 15% time tolerance and one
displayed timer tick; required memory has a 15% tolerance. Here Go
has two rivals and Rust one, and their effective time limit is
0.031 s. Go's simple 1060 KB version also passes its 1108.60 KB
limit; optimized Go and Rust use time only.

The separate Python alternative runs on PyPy and remains Accepted, but misses the current time target and retains its asterisk. The simple CPython implementation already provides qualifying coverage; optimized Java also qualifies. These interpreter-specific observations do not establish a portable benefit from skipping interpreter finalization.

Optimized Go uses the named size integerScratchBytes=24 for both decimal scratch buffers. Sharing this constant documents the common storage bound; this naming choice is not a requirement of the structural linter.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1327_math.cpp](1327_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11284981 |
| [1327_math.go](1327_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1060 KB | 11284982 |
| [1327_math.java](1327_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1624 KB | 11284984 |
| [1327_math.py](1327_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 404 KB | 11284983 |
| [1327_math.rs](1327_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 236 KB | 11284985 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1327_math_optimized.java](1327_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 304 KB | 11303741 |
| [1327_math_optimized.py](1327_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 208 KB | 11324836 |
| [1327_parsing_optimized.go](1327_parsing_optimized.go) | Go 1.14 x64 | parsing | O(1) | AC | 0.031 s | 784 KB | 11330988 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
