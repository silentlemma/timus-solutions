# 1044. Equal digit sums in two halves

[Timus 1044](https://acm.timus.ru/problem.aspx?space=1&num=1044) · difficulty 123 · bruteforce

Original problem by Stanislav Vasiliev, from the Fifth Ural State University Team Programming Championship, October 2000.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A ticket number has `N` digits (`N` is even, `2 ≤ N ≤ 8`; leading zeros
are allowed). It is balanced when the first half of the digits and the
second half have equal sums. Count the balanced tickets.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

`N`.

## Output

The number of balanced tickets.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
4
```

Output:

```
670
```

### Example 2

Input:

```
2
```

Output:

```
10
```

## Solution

The halves are independent. Count, for every sum `s`, how many numbers
below `10^(N/2)` have digit sum `s`: at most 10000 numbers to look at.
A balanced ticket is a pair of halves with the same sum, so the answer is
the sum of `ways[s]^2` over all `s`. `O(10^(N/2) · N)`.

The enumeration stores one count for each possible half-sum,
`0..9N/2`: `O(N)` counters, without retaining all enumerated halves.
Python's temporary decimal representation also has `O(N)` length.
Optimized C++ reserves the fixed maximum of 37 counters; the DP versions
keep two `O(N)` distributions. Bounds count machine words under `N ≤ 8`.

For `N = 8` the answer is 4816030, which fits in 32 bits, but outside
Python the squares are summed in 64-bit integers anyway.

Pitfalls:

- leading zeros count: `0000` is a ticket;
- the halves have `N / 2` digits each, not `N`.

[Problem 1036](../1036/README.md) asks the same for up to 100 digits and
a fixed total sum; there the counts come from a DP and need big integers.

## Optimized solutions

The optimized C++ solution keeps the counts in a fixed array of
37 entries on the stack instead of a `std::vector`: since `N ≤ 8`, a
half has at most four digits and a digit sum of at most 36. The program
then needs no container library at all.

The optimized Java solution reads `N` byte by byte from `System.in`
instead of creating a `Scanner`, whose regular expressions and locale
data cost more than the count itself; the count is the same.

The fast Go version uses digit-sum DP instead of enumerating all halves. Appending a digit convolves the current counts with ten ones; a sliding sum computes each new count in constant time. After `N/2` steps, summing the squared counts gives the same answer. Time is `O(N²)`, auxiliary memory `O(N)`. The enumeration remains the base implementation.

### Measured gains

Current admission follows the shared [rating criteria](../../RATING_CRITERIA.md).
All optimized measurements here are below 1 MiB, so only time applies.
Go and Rust use exact-compiler small-cohort references; C++, Java and
Python use time ranks in the current cached audit. Percentage changes
below describe paired measurements, not additional admission rules.

- optimized C++ implementation: recorded time 0.015 s → 0.001 s;
  memory reduction +36.73%; base: basic C++ implementation.

For rating comparison both C++ times are floored to 0.015 s. Their raw
recorded values still differ; the coarse timer does not prove a stable
isolated speedup.

- optimized Go implementation: time reduction +32.61%; memory reduction +25.56%; base:
  basic Go implementation.

- optimized Java implementation: time reduction +16.13%; memory
  reduction +79.64%; base: basic Java implementation.

## Language notes

The snapshot of 2026-10-31 below is historical. Rust's base remains a
covering source under the current cached audit, using the exact-compiler
small-cohort reference on time alone at 216 KB. It needs no duplicate file.

- basic Rust implementation.

- The basic implementations enumerate half-tickets; basic Python takes digit sums of `str(x)`. Optimized Python and Go build the digit-sum distribution with the sliding-window DP instead.

Build the digit-sum distribution one digit at a time. A sliding sum combines the ten possible previous sums for each new entry. This retained dynamic-programming alternative changes the counting strategy rather than the definition of a lucky ticket; its Accepted measurements remain in its table row.

The paired Python Accepted records show lower time with higher memory for the DP version. This is a measured tradeoff, not a guarantee of stable speedup from one run; the readable enumeration remains.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1044_bruteforce.cpp](1044_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(10^(N/2) · N) | AC | 0.015 s | 196 KB | 11278614 |
| [1044_bruteforce.go](1044_bruteforce.go) | Go 1.14 x64 | bruteforce | O(10^(N/2) · N) | AC | 0.046 s | 1080 KB | 11278618 |
| [1044_bruteforce.java](1044_bruteforce.java) | Java 1.8 | bruteforce | O(10^(N/2) · N) | AC | 0.093 s | 1552 KB | 11278622 |
| [1044_bruteforce.py](1044_bruteforce.py) | Python 3.12 x64 | bruteforce | O(10^(N/2) · N) | AC | 0.078 s | 288 KB | 11278621 |
| [1044_bruteforce.rs](1044_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(10^(N/2) · N) | AC | 0.015 s | 216 KB | 11278623 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1044_bruteforce_optimized.cpp](1044_bruteforce_optimized.cpp) | G++ 13.2 x64 | bruteforce | O(10^(N/2) · N) | AC | 0.001 s | 124 KB | 11304375 |
| [1044_dp_optimized.go](1044_dp_optimized.go) | Go 1.14 x64 | dp | O(N²) | AC | 0.031 s | 804 KB | 11328261 |
| [1044_bruteforce_optimized.java](1044_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(10^(N/2) · N) | AC | 0.078 s | 316 KB | 11304376 |
| [1044_dp_optimized.py](1044_dp_optimized.py) | Python 3.12 x64 | dp | O(N²) | AC | 0.046 s | 380 KB | 11340279 |
