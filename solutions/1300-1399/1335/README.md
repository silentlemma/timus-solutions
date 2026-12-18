# 1335. A Divisor Between Consecutive Squares

[Timus 1335](https://acm.timus.ru/problem.aspx?space=1&num=1335) · difficulty 182 · math

Original problem by Den Raskovalov, from the Tenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given N, 2 ≤ N ≤ 30 000, find three different whole numbers A, B and C
between N² and (N + 1)² inclusive such that A² + B² is divisible by C,
or print `No solution` if there are none. Any such triple is accepted.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

One integer N (2 ≤ N ≤ 30000).

## Output

A, B and C, or `No solution`.

## Checking

The checker accepts any three different numbers in the range with
A² + B² divisible by C. A triple always exists, so `No solution` is
never accepted.

## Examples

### Example 1

Input:

```
5
```

Output:

```
25 31 26
```

### Example 2

Input:

```
2026
```

Output:

```
4104676 4106703 4104677
```

## Solution

Set C = N²+1, A = N² and B = C+N. Then A ≡ −1 and B ≡ N modulo C. Hence A²+B² ≡ 1+N² ≡ 0. Since N² = A < C < B < (N+1)², the triple is valid for every input. The largest output is 900030001. Only the checker needs squared sums, which can exceed 32 bits but fit in signed 64 bits. The regression test evaluates the identity for every N in the range.

## Optimized solutions

Go parses the input bytes directly and appends decimal digits to a reusable output buffer. Java uses fixed byte buffers and converts the three integers directly. Rust uses C byte I/O and a small digit array. Each reduces both time and memory.

## Language notes

All versions use O(1) bounded arithmetic and numerical state. Reading I bytes costs O(I), and implementations retaining the full input also use O(I) input storage. C++ and Python need only the basic formula.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1335_math.cpp](1335_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11285027 |
| [1335_math.go](1335_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1064 KB | 11285028 |
| [1335_math.java](1335_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1612 KB | 11285030 |
| [1335_math.py](1335_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 392 KB | 11285029 |
| [1335_math.rs](1335_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 244 KB | 11285032 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1335_math_optimized.java](1335_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 356 KB | 11327452 |
| [1335_math_optimized.rs](1335_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 56 KB | 11325094 |
| [1335_math_parsing_optimized.go](1335_math_parsing_optimized.go) | Go 1.14 x64 | math, parsing | O(1) | AC | 0.015 s | 908 KB | 11328885 |
