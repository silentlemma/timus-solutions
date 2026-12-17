# 1108. Unit fractions that leave the smallest positive remainder

[Timus 1108](https://acm.timus.ru/problem.aspx?space=1&num=1108) · difficulty 252 · math

Original problem by Pavlin Peev.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Choose positive integers `a_1 ≤ a_2 ≤ … ≤ a_N` (`1 ≤ N ≤ 18`) so that
`1 − (1/a_1 + … + 1/a_N)` is positive and as small as possible. Print
them in that order, one per line.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

`N`.

## Output

`a_1`, …, `a_N`, each on its own line.

## Checking

Compare the exact answer tokens; whitespace formatting is immaterial.

## Examples

### Example 1

Input:

```
6
```

Output:

```
2
3
7
43
1807
3263443
```

## Solution

Take every fraction greedily: the largest unit fraction that still leaves
something. This gives Sylvester's sequence `a_1 = 2`,
`a_{k+1} = a_k (a_k − 1) + 1`, and by induction the remainder after `k`
terms is exactly `1 / (a_{k+1} − 1)`, so the next largest admissible
fraction is `1/a_{k+1}`. That the greedy choice is also the best one for
every `N` is a classical result on Egyptian fractions (Curtiss, 1922).

The terms square at every step: `a_18` has about 26 700 digits and the
whole output about 53 000 characters, so big integers are needed. One
multiplication per term, `O(D²)` with the schoolbook method for `D`
digits, is fast enough.

Pitfalls:

- 64-bit integers overflow already at `a_8`;
- Python refuses by default to convert integers longer than 4300 digits
  to text, which `a_16` already exceeds;
- the denominators must be printed in full, without scientific notation
  or rounding.

## Optimized solutions

Keep all five readable Sylvester-recurrence sources. Fast variants compute the same a[1]=2,a[k+1]=a[k]^2-a[k]+1 and avoid forming an unused term after the final output. Java uses base-10000 integer digits, symmetric schoolbook squaring into long accumulators, then subtracts the old value and adds one with exact carries. For N <= 18, a[18]<2^131072<10^40960, so 11000 chunks suffice; even the largest convolution coefficient fits long. Stream four-digit chunks instead of constructing a large decimal string.

Python uses Decimal with precision 40960. Since aₖ₊₁ ≤ aₖ², even the last required product has fewer than 40960 decimal digits. The integer-valued operations and output are exact without any binary-to-decimal integer conversion.

The conservative bounds are O(D²) time and O(D) working digits.

Keep Sylvester’s recurrence a_next=a²-a+1, using base-10^4 u32 limbs. Squaring computes diagonal products once and doubles only off-diagonal products; normalize a reusable u64 scratch array, subtract a, then add one. Reuse the next/scratch vectors and stream padded four-digit limbs. Most importantly, do not compute the unused next term after the last printed term; the basic source did. With D limbs in the largest required term, total schoolbook limb work is O(D²) and storage O(D), including scratch. N<=18 keeps convolution coefficients within u64. Preserve the basic base-10^9 implementation.

## Language notes

In the recorded runs the optimized versions compared with their basic counterparts as follows.

- Java, Python — lower time and memory.
- Rust — lower memory at the same time.

The compact Python time is below the comparison floor. The table keeps the judge reading. Applying the floor still places it ahead of basic Python.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1108_math.cpp](1108_math.cpp) | G++ 13.2 x64 | math | O(D²) per term | AC | 0.015 s | 232 KB | 11279192 |
| [1108_math.go](1108_math.go) | Go 1.14 x64 | math | O(D²) per term | AC | 0.015 s | 1920 KB | 11279193 |
| [1108_math.java](1108_math.java) | Java 1.8 | math | O(D²) per term | AC | 0.187 s | 6508 KB | 11279195 |
| [1108_math.py](1108_math.py) | Python 3.12 x64 | math | O(D²) per term | AC | 0.031 s | 1144 KB | 11279194 |
| [1108_math.rs](1108_math.rs) | Rust 1.75 x64 | math | O(D²) per term | AC | 0.015 s | 356 KB | 11279196 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1108_math_optimized.java](1108_math_optimized.java) | Java 1.8 | math | O(D²) arithmetic/output bound; O(D) working digits | AC | 0.109 s | 464 KB | 11342474 |
| [1108_math_optimized.py](1108_math_optimized.py) | Python 3.12 x64 | math | O(D²) arithmetic/output bound; O(D) working digits | AC | 0.001 s | 896 KB | 11342572 |
| [1108_math_optimized.rs](1108_math_optimized.rs) | Rust 1.75 x64 | math | O(D²) limb work; O(D) space | AC | 0.015 s | 108 KB | 11342576 |
