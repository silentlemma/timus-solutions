# 1407. One-two, One-two

[Timus 1407](https://acm.timus.ru/problem.aspx?space=1&num=1407) · difficulty 388 · constructive

Original problem by Sergey Pupyrev, from the Twelfth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 15, 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

For 1 ≤ N ≤ 100, print a number of at most 10 000 digits, all 1 or 2, that
is divisible by 2ᴺ, or "No solution" if there is none.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The number N.

## Output

Such a number; any one is accepted.

## Checking

The checker accepts any number of 1 to 10000 digits, all 1 or 2, whose remainder modulo `2^N` is zero. Extra output is rejected.

## Examples

### Example 1

Input:

```
6
```

Output:

```
122112
```

## Solution

There is always one with exactly N digits, built from the right. Let aₖ
have k digits 1 and 2 and be divisible by 2ᵏ; put the digit d in front:
d·10ᵏ + aₖ = 2ᵏ·(d·5ᵏ + aₖ / 2ᵏ). As 5ᵏ is odd, exactly one of d = 1 and
d = 2 makes the bracket even, which gives aₖ₊₁ divisible by 2ᵏ⁺¹. Start
from nothing and repeat N times. `O(N²)` in Go/Java, `O(N³)` in Python.

Only the lowest N + 1 bits decide the choice, so C++ and Rust keep the
number in 128 bits and let the sums wrap around; Go and Java use big
integers and look at the lowest set bit.

Pitfalls:

- the answer is never "No solution";
- 2¹⁰⁰ is far past 64 bits (tests 07 to 09).

Historically every N from 1 to 100 was checked for an N-digit divisible construction. Current tests use the semantic checker in Checking: any 1..10000-digit answer of ones/twos divisible by 2^N is valid, including shorter answers such as 112 for N=4. Exact equality with the unique N-digit construction is not required.

## Optimized solutions

Optimized Java and Rust retain the right-to-left construction, keeping the partial value and the next power of ten modulo 2¹²⁸. After k positions, the lowest k bits are zero, so bit k chooses the next digit. Since N ≤ 100, every queried bit is retained. Java uses two 64-bit words with explicit carry and multiplication; Rust uses wrapping u128 operations. Digits go directly into the answer buffer. For the bounded domain this takes O(N) time, O(N) answer storage and O(1) arithmetic state. This is not a constant-width claim for unbounded N. The readable C++, Go and Python implementations already qualify and supply their families without duplicate optimized files.

## Language notes

Apply the shared [rating criteria](../../../docs/RATING_CRITERIA.md) to the current source-matched rows. Basic Go uses arbitrary-precision integers and basic Python tests the two possible digits with arbitrary-precision remainders. These teaching algorithms are retained. The modular Java and Rust implementations provide faster alternatives within the bounded exponent range.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1407_constructive.cpp](1407_constructive.cpp) | G++ 13.2 x64 | constructive | O(N) | AC | 0.015 s | 188 KB | 11286054 |
| [1407_constructive.go](1407_constructive.go) | Go 1.14 x64 | constructive | O(N^2) | AC | 0.015 s | 1140 KB | 11286055 |
| [1407_constructive.java](1407_constructive.java) | Java 1.8 | constructive | O(N^2) | AC | 0.109 s | 1668 KB | 11286057 |
| [1407_constructive.py](1407_constructive.py) | Python 3.12 x64 | constructive | O(N^3) | AC | 0.078 s | 416 KB | 11286056 |
| [1407_constructive.rs](1407_constructive.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.046 s | 216 KB | 11286058 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1407_constructive_optimized.rs](1407_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.015 s | 188 KB | 11310807 |
| [1407_constructive_optimized.java](1407_constructive_optimized.java) | Java 1.8 | constructive | O(N) time; O(N) answer space | AC | 0.078 s | 324 KB | 11331218 |
