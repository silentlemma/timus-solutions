# 1024. The order of a permutation

[Timus 1024](https://acm.timus.ru/problem.aspx?space=1&num=1024) · difficulty 323 · math

Original problem by Nikita Shamgunov, from the Second Team Programming Contest for Schoolchildren of the Sverdlovsk Region, October 7, 2000.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A permutation `P` of `1..N` (`1 ≤ N ≤ 1000`) is given by `P(1), ..., P(N)`.
Its powers are `P^1 = P` and `P^k(n) = P(P^(k-1)(n))`. Find the smallest
`k ≥ 1` for which `P^k` is the identity. The answer does not exceed `10^9`.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

`N`, then the `N` numbers `P(1), ..., P(N)`.

## Output

The smallest such `k`.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
5
2 3 1 5 4
```

Output:

```
6
```

### Example 2

Input:

```
1
1
```

Output:

```
1
```

## Solution

Every permutation splits into disjoint **cycles**: start at an element,
apply `P` until you come back. On a cycle of length `c` the permutation is a
rotation, so `P^k` is the identity on it exactly when `c` divides `k`.
`P^k` is the identity everywhere when this holds for every cycle, and the
smallest such `k` is the **least common multiple** of the cycle lengths.

Walk the cycles with a `seen` array (every element is visited once, `O(N)`)
and fold the lengths with `lcm(a, b) = a / gcd(a, b) · b` — dividing first
keeps the intermediate value small.

The teaching sources store the permutation and visited flags in `O(N)`
auxiliary words. Python and Rust also retain input, adding `O(I)` bytes
for input preparation, with `I` the input length. Optimized Go reserves
1001 16-bit entries and fixed 64-byte input/16-byte output buffers,
regardless of the actual `N <= 1000`; it reuses the permutation as visited
state. Optimized Java retains `O(N)` algorithmic storage plus fixed input
buffering.

Pitfalls:

- the product of the cycle lengths is not the answer: lengths 4 and 6 give
  12, not 24;
- computing powers of `P` one by one can take up to `10^9` steps;
- the lcm fits in `10^9` by the statement, but `a · b` before the division
  may not fit in 32 bits — use 64-bit integers.

## Optimized solutions

Go stores permutation entries in a fixed array of 16-bit indices. Each visited entry is replaced with zero, which lies outside the permutation, so a separate visited array is unnecessary. Combine the cycle lengths with lcm by dividing by the gcd before multiplying. Fixed byte buffers are read and written through the standard handles.

Paired Go measurements: both programs record 0.015 s; memory falls from
1100 KB to 288 KB, about 73.8% less. These measurements establish the
memory tradeoff, rather than a demonstrated time improvement.

The cached audit verifies the C++ base by ordinary time ranking and the
Python/Rust bases by exact-compiler small-cohort time comparisons; all
three use less than 1024 KB. The Java and Go bases miss their current
comparisons, and their distinct optimized sources provide coverage. The
shared [rating criteria](../../RATING_CRITERIA.md) apply to all families.
All meaningful teaching files remain; they are not marked as optimization
targets or copied under new names.

`1024_math_optimized.java`. Java retains the algorithm and its data structures described for the simple version. A fixed byte buffer and FastInput replace Scanner and its regular-expression and locale machinery. Integer tokens are parsed directly; strings still use UTF-8 decoding when requested, and decimal tokens retain explicit numeric conversion. Lookahead keeps a token only when needed. The output algorithm is unchanged. This removes general-purpose parsing overhead; the table describes algorithmic work, with input scanning linear in the number of bytes and a bounded input buffer.

Compared with `1024_math.java`: time 0.140 s → 0.093 s; memory 2400 KB → 468 KB.

## Language notes

These notes describe the simple implementations.

The same cycle walk everywhere; C++ (`std::lcm`) and Python (`math.lcm`)
have the lcm in the standard library.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1024_math.cpp](1024_math.cpp) | G++ 13.2 x64 | math | O(N log N) | AC | 0.015 s | 200 KB | 11278283 |
| [1024_math.go](1024_math.go) | Go 1.14 x64 | math | O(N log N) | AC | 0.015 s | 1100 KB | 11278286 |
| [1024_math.java](1024_math.java) | Java 1.8 | math | O(N log N) | AC | 0.140 s | 2400 KB | 11278291 |
| [1024_math.py](1024_math.py) | Python 3.12 x64 | math | O(N log N) | AC | 0.078 s | 524 KB | 11278287 |
| [1024_math.rs](1024_math.rs) | Rust 1.75 x64 | math | O(N log N) | AC | 0.046 s | 224 KB | 11278294 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1024_math_optimized.go](1024_math_optimized.go) | Go 1.14 x64 | math | O(N log N) | AC | 0.015 s | 288 KB | 11311221 |
| [1024_math_optimized.java](1024_math_optimized.java) | Java 1.8 | math | O(N log N) | AC | 0.093 s | 468 KB | 11325004 |
