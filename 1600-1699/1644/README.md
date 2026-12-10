# 1644. The smallest guaranteed monotone threshold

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

Java keeps the maximum hungry amount and minimum satisfied amount, initialized to 2 and 10. It uses fixed input, output and digit arrays, recognizes valid verdicts by their first letter, and consumes the remaining bytes. Once hungry≥full, the contradiction is permanent and it can answer immediately.

Python consumes exactly n amount/verdict byte pairs through an iterator instead of creating two strided slices. The split input is still retained: O(I) storage for I input bytes; the extrema themselves use O(1). It flushes stdout before os._exit(0). The readable source remains.

C++ optimized C++ implementation uses scanf with a ten-byte char array and `%9s`; satisfied has nine characters, so it fits with its terminator. The first letter distinguishes the two valid words.

## Language notes

Basic C++/Go/Java retain only the two bounds as observations arrive, plus general I/O machinery. Basic Python retains split strings and two strided reference-list slices; Rust retains the input String and Vec<&str>, O(I+n) storage. The Python alternative removes slices but still retains split byte input. Observation work is O(n+1), including n=0; raw parsing additionally costs O(I).

The readable basic implementations already provide source-verified qualifying coverage for Rust; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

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
| [1644_implementation_optimized.java](1644_implementation_optimized.java) | Java 1.8 | implementation | O(N) time; O(1) auxiliary space | AC | 0.109 s | 368 KB | 11336009 |
| [1644_implementation_optimized.py](1644_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) time; O(I) space | AC | 0.078 s | 736 KB | 11327032 |
