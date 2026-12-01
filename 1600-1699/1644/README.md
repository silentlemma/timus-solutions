# 1644. A Whole Lot of Walnuts

[Timus 1644](https://acm.timus.ru/problem.aspx?space=1&num=1644) · difficulty 100 · implementation

Original problem by Alexey Samsonov, from the USU Junior Contest, October 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

An unknown monotone Boolean rule on integer amounts is false at 2 and true at 10. Each observation gives an amount from 3 to 9 and a label: `hungry` means false, `satisfied` means true. Find the smallest amount guaranteed true for every monotone rule consistent with all observations. If none is consistent, report a contradiction. Observations may repeat, and n may be zero.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains integer n,0≤n≤100. Each of the next n lines contains an integer amount from 3 to 9 and exactly one of `hungry` and `satisfied`.

## Output

The least number of walnuts that is sure to satisfy, or
`Inconsistent`.

## Checking

The repository uses `judging: tokens`: one exact decimal integer token or `Inconsistent`, with case significant. Leading/trailing whitespace is ignored; extra/missing tokens, leading-zero integer spellings, numeric-point notation and a different word fail. The output must give the guaranteed bound, not merely one possible threshold. With no observations, all thresholds 3..10 are possible, so the answer is 10.

## Examples

### Example 1

Input:

```
3
4 hungry
8 satisfied
6 hungry
```

Output:

```
8
```

### Example 2

Input:

```
2
7 satisfied
7 hungry
```

Output:

```
Inconsistent
```

## Solution

Take the largest hungry amount, starting from 2, and the smallest
satisfying amount, starting from 10. The records fit a monotone
threshold exactly when the second is larger; then the smallest
satisfying amount is the answer, since anything less has never been
seen to satisfy. Otherwise `Inconsistent`. `O(n)`.

Pitfalls:

- with no records the answer is 10 (test 03), with only hungry ones the
  answer stays 10 (test 04);
- the same amount recorded both ways is a contradiction (test 06).

The answers match an independent accepted implementation on 180 random
record sets.

Equivalently, consider every threshold from 3 to 10 compatible with the records: the largest remaining threshold is the smallest amount guaranteed sufficient in every possible case. In the first example, both 7 and 8 are possible thresholds, so 7 is not guaranteed and the answer is 8.

## Optimized solutions

Java [1644_implementation_optimized.java](1644_implementation_optimized.java) keeps the maximum hungry amount and minimum satisfied amount, initialized to 2 and 10. It reads through fixed 256-byte input, 128-byte output and 20-byte digit arrays, recognizes the two valid words by their first letter and consumes the remaining bytes. Contradiction is permanent once hungry≥full, allowing an immediate answer without reading the rest. #11327467 is 0.109 s / 412 KB; the saved 20 November 2026 cohort recorded time 17/121 and memory 3/121. The version qualifies under the current shared policy and has no asterisk. Earlier #11303630 was 0.125 s / 400 KB, a separate historical pair. The teaching Java pair remains 0.125 s / 1708 KB.

Python [1644_implementation_optimized.py](1644_implementation_optimized.py) consumes exactly n amount/verdict byte pairs through an iterator instead of creating two strided list slices. The split input is still retained, O(I) storage for I raw input bytes; the two numerical extrema alone are O(1). It flushes stdout before os._exit(0). Its current exact-source CPython 3.12 #11327032 is 0.078 s / 736 KB: faster displayed time but more memory than the teaching CPython 0.109 s / 444 KB. Both are below 1024 KB, so current comparison uses time only. This version qualifies and has no asterisk. Saved 20 November 2026 ranks 3/53 time and 50/53 memory describe that old snapshot. The earlier documented PyPy 3.10 #11325477, 0.156 s / 212 KB, is a distinct historical run, not the selected CPython measurement; do not combine its memory with CPython time. The older comparison 0.109→0.156 s and 444→212 KB concerns that PyPy run only.

C++ [1644_implementation_optimized.cpp](1644_implementation_optimized.cpp) uses scanf with a ten-byte char array and `%9s`; satisfied has nine characters, so it fits with its terminator. The first letter distinguishes the two valid words. Its paired 0.015 s / 128 KB compares with the teaching 0.015 s / 388 KB, with no measured time reduction.

Rust [1644_implementation_optimized.rs](1644_implementation_optimized.rs) reads via C getchar, distinguishes the verdict by its first byte, consumes the rest without a token String, and writes through C putchar using a 20-byte digit array. It keeps only the two bounds and uses O(n) numerical work with O(1) explicit state plus C library buffers. #11324867 is 0.031 s / 64 KB, compared with the teaching #11288490 at 0.015 s / 220 KB; the slower displayed time is preserved honestly.

## Language notes

Teaching C++/Go/Java keep two bounds while reading one observation at a time, with bounded live numerical state plus general I/O/string machinery. Teaching Python retains split strings and two strided reference-list slices; teaching Rust retains the input String and `Vec<&str>`, O(I+n) space. Optimized Python removes those slices but still retains split byte input. All variants need O(n) observation work plus fixed setup/output (O(n+1) including n=0), and raw parsing costs O(I).

The current cached audit finds qualifying C++, Go and Rust bases and all four optimized alternatives. Java/Python teaching files remain for clarity without an optimized speed requirement. All use the shared [rating criteria](../../RATING_CRITERIA.md), with time only strictly below 1024 KB, reference/tick handling for small exact-compiler cohorts, and no separate first-place or 30% improvement rule. The 18 November 2026 PyPy ranks 53/53 time, 1/53 memory and then-missing Rust comparator are historical observations, not current admission grounds. Current numerical passes do not invent an old rank. All nine exact source files, meaningful comments and paired table measurements are unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1644_implementation.cpp](1644_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 388 KB | 11303499 |
| [1644_implementation.go](1644_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 1084 KB | 11288487 |
| [1644_implementation.java](1644_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.125 s | 1708 KB | 11288489 |
| [1644_implementation.py](1644_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.109 s | 444 KB | 11288488 |
| [1644_implementation.rs](1644_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 220 KB | 11288490 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1644_implementation_optimized.cpp](1644_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 128 KB | 11303768 |
| [1644_implementation_optimized.java](1644_implementation_optimized.java) | Java 1.8 | implementation | O(N) time; O(1) auxiliary space | AC | 0.109 s | 412 KB | 11327467 |
| [1644_implementation_optimized.rs](1644_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.031 s | 64 KB | 11324867 |
| [1644_implementation_optimized.py](1644_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) time; O(I) space | AC | 0.078 s | 736 KB | 11327032 |
