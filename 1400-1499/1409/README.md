# 1409. Counts with One Shared Item

[Timus 1409](https://acm.timus.ru/problem.aspx?space=1&num=1409) · difficulty 15 · math

Original problem by Den Raskovalov, from the Twelfth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 15, 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A row contains between 1 and 10 items. Two participants process it from opposite
ends; every item belongs to exactly one participant except a single shared item,
which both count. Given their counts, find how many items the first participant
did not process, followed by the corresponding count for the second.

Time limit: 1 second. Memory limit: 64 MB.

## Input

One line contains two positive integers H and L, the first and second counts.
The shared-item condition guarantees 1 ≤ H + L − 1 ≤ 10.

## Output

Two integers: the number of items missed by the first participant, then by the second.

## Checking

Compare exactly two tokens in order, ignoring whitespace: L − 1, then H − 1.
Extra or different tokens fail.

## Examples

### Example 1

Input:

```
3 6
```

Output:

```
5 2
```

## Solution

The shared item occurs in both counts, so the row length is H + L − 1.
Subtract H to obtain L − 1 items missed by the first participant; subtract L
to obtain H − 1 missed by the second. Arithmetic time and state are `O(1)`.

The output order reverses the input counts (test 03). With one shared item and
no other items both answers are zero (test 02).

## Optimized solutions

C++ replaces iostream with scanf/printf. Java parses the two integers byte by byte from `System.in` instead of using `Scanner`.

The optimized Go version reads both counts through a 64-byte buffer and appends the two results directly to reusable output bytes, without fmt.

Both Python versions perform the same two subtractions and use input()/print(). The separate version runs at module scope instead of through main() and is measured under PyPy, while the simple version uses CPython. This changes neither the mathematical algorithm nor its asymptotic complexity.

## Language notes

Arithmetic work and state are O(1). Optimized Go uses a 64-byte reader and reusable output bytes without fmt; Java uses direct byte parsing instead of Scanner. Whole-line/full-stream readers can additionally retain I input bytes (notably Python/Rust), without changing the constant arithmetic bound.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1409_math.cpp](1409_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 400 KB | 11286064 |
| [1409_math.go](1409_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1080 KB | 11286066 |
| [1409_math.java](1409_math.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 1560 KB | 11286070 |
| [1409_math.py](1409_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.046 s | 360 KB | 11286068 |
| [1409_math.rs](1409_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 212 KB | 11286072 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1409_math_optimized.cpp](1409_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.001 s | 124 KB | 11303605 |
| [1409_math_optimized.java](1409_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 336 KB | 11303746 |
| [1409_math_optimized.go](1409_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 912 KB | 11303745 |
| [1409_math_optimized.py](1409_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.093 s | 248 KB | 11324298 |

\* Accepted; the marked versions have not yet met the performance target in [RATING_CRITERIA.md](../../RATING_CRITERIA.md) and may be optimized further.
