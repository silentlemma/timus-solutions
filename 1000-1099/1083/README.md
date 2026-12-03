# 1083. A factorial with k exclamation marks

[Timus 1083](https://acm.timus.ru/problem.aspx?space=1&num=1083) · difficulty 68 · math

Original problem by Oleg Kats, from the Third Team Programming Contest for Schoolchildren of the Sverdlovsk Region, March 4, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

With `k` exclamation marks, `n!…!` is the product `n(n − k)(n − 2k)…`
that ends at `n mod k`, or at `k` when `k` divides `n`. For example,
`10!!! = 10 · 7 · 4 · 1`. Given `n` (`1 ≤ n ≤ 10`) and `k`
(`1 ≤ k ≤ 20`) marks, print the value.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`n`, one space, then `k` exclamation marks.

## Output

The value of `n!…!`.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
7 !!
```

Output:

```
105
```

## Solution

Both endings in the definition are the last positive term of
`n, n − k, n − 2k, …`, so multiply the terms while they stay positive.
`O(ceil(n/k))`.

There are exactly ceil(n/k) factors, including one when k>n. Let I
be the input bytes actually scanned: total time is O(I+ceil(n/k)).
For the prescribed format and n<=10 this is O(k+ceil(n/k)), not just
O(n/k). Arithmetic needs O(1) bounded words. Token/full-input versions
retain O(I) input storage; streaming counters use bounded buffers.

Pitfalls:

- `k` is not a number in the input but the length of the string of marks;
- when `k ≥ n` there is only one factor, `n` itself;
- `10! = 3 628 800` is the largest value, which fits 32-bit integers.

The answers were checked against a direct reading of the definition with
both endings.

## Optimized solutions

The optimized C++ solution reads `n` with `scanf` and then counts the `!`
characters one by one with `getchar` up to the end of the input, instead
of reading the marks as a string with `iostream`: 128 KB instead of
396 KB, with the same time.

The optimized Java solution reads the input in 1 KB blocks, parses `n`
by hand and counts the exclamation marks byte by byte instead of using
`Scanner`: 0.093 s instead of 0.125 s and 360 KB instead of 1544 KB.


`1083_math_parsing_optimized.go`. Read the number and factorial marks with a compact streaming state machine. Keep the descending multifactorial product, format its bounded answer in a stack buffer, complete all output writes and then exit. No input token string or generic numeric formatter is needed.

This exact source has its own Accepted and meets the shared [rating criteria](../../RATING_CRITERIA.md). Time and memory below come from the same run; repeated runs can differ because of judge timing. Existing simple and distinct optimized implementations are preserved.

Accepted #11329519 (Go 1.14 x64): **0.015 s / 280 KB**.

The current 1083_math_parsing_optimized.go revision only names the
unchanged 256-byte input and 24-byte output capacities. Accepted
#11329519 (0.015 s / 280 KB) belongs to the preceding revision. This
constant-only revision awaits its own exact-source Accepted. The
multifactorial algorithm, meaningful simple sources and comments remain.

## Language notes

- The simple C++, Go, Java and Rust solutions read the marks as one token
  and take its length; Python counts the `!` characters after the space.

Parse the starting number and the exclamation marks as bytes, then multiply the factors in a descending range. Accepted submission 11302102 took 0.078 s and used 328 KB. The simple version took 0.093 s and used 340 KB.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1083_math.cpp](1083_math.cpp) | G++ 13.2 x64 | math | O(k + ceil(n/k)) | AC | 0.015 s | 396 KB | 11279022 |
| [1083_math.go](1083_math.go) | Go 1.14 x64 | math | O(k + ceil(n/k)) | AC | 0.031 s | 1076 KB | 11279024 |
| [1083_math.java](1083_math.java) | Java 1.8 | math | O(k + ceil(n/k)) | AC | 0.125 s | 1544 KB | 11279029 |
| [1083_math.py](1083_math.py) | Python 3.12 x64 | math | O(k + ceil(n/k)) | AC | 0.093 s | 340 KB | 11279027 |
| [1083_math.rs](1083_math.rs) | Rust 1.75 x64 | math | O(k + ceil(n/k)) | AC | 0.015 s | 232 KB | 11279031 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1083_math_optimized.cpp](1083_math_optimized.cpp) | G++ 13.2 x64 | math | O(k + ceil(n/k)) | AC | 0.015 s | 128 KB | 11303546 |
| [1083_math_optimized.java](1083_math_optimized.java) | Java 1.8 | math | O(k + ceil(n/k)) | AC | 0.093 s | 360 KB | 11303706 |
| [1083_math_optimized.py](1083_math_optimized.py) | Python 3.12 x64 | math | O(k + ceil(n/k)) | AC | 0.078 s | 328 KB | 11302102 |
| [1083_math_parsing_optimized.go](1083_math_parsing_optimized.go) | Go 1.14 x64 | math, parsing | O(k + ceil(n/k)) time; O(1) space | AC | 0.031 s | 316 KB | 11330990 |
