# 1385. Counting numbers divisible by both halves

[Timus 1385](https://acm.timus.ru/problem.aspx?space=1&num=1385) · difficulty 247 · math

Original problem by Alexander Ipatov, from the Petrozavodsk summer training camp, August 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A number with 2N digits and no leading zero is interesting if it is
divisible both by the number made of its first N digits and by the
number made of its last N digits. Count the interesting numbers with
2N digits, 1 ≤ N ≤ 10 000.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The number N.

## Output

The count.

## Checking

The checker compares the answer tokens in order, ignoring whitespace differences.

## Examples

### Example 1

Input:

```
2
```

Output:

```
155
```

For N = 2, the second block can equal the first block multiplied by 1, 2, 4 or 5. The corresponding ranges of the first block are 10–99, 10–49, 10–24 and 10–19. Their sizes add up to 90 + 40 + 15 + 10 = 155.

## Solution

Write the number as `A*M+B`, where `M=10^N`, `M/10≤A<M` and `0≤B<M`.
The second block can have leading zeroes but must be nonzero to divide the
whole number. Divisibility by A implies `B=k*A`, with `1≤k≤9`. Then
`k*A | A*M+B` is equivalent to `k | M`. For each such k, the possible A
are `M/10..M/k−1`, giving `M/k−M/10` choices. These k values are disjoint,
so add their counts.

The teaching Go, Java and Python directly compute M using their standard
big-integer facilities, test k=1..9 and perform exact divisions. This uses
`O(N)` decimal digits of storage, with a conservative `O(N²)` bound for
arithmetic and decimal conversion. Python disables the default integer-to-
decimal digit limit, which would reject legal large N. No fixed-width
integer holds the result. All earlier formula sources are retained;
C++ and Rust use the proved closed form because their standard libraries
do not supply a corresponding arbitrary-precision integer type.

## Optimized solutions

For N = 1, 2, 3 the sums are 14, 155 and 1575. From N = 3 the divisors below ten are always 1, 2, 4, 5 and 8. Every extra digit multiplies each term by ten. The formula therefore prints 1575 followed by N − 3 zeros for N ≥ 3. The optimized C++, Go, Java and Rust versions compute the prefix at min(N, 3) and emit the suffix through fixed buffers in O(N) time and O(1) extra space. The prefix has min(N, 3) + 1 digits, so Java can fill it backwards.

## Language notes

Go, Java and Python also include a direct calculation with large integers. Python lifts the conversion limit for this calculation. Its short formula builds the output string in O(N) space. Rust has no comparable submissions for this compiler and was reviewed by algorithm.

The recorded Java and Python formula runs match the fastest basic times with less memory. Java reuses the input array for output. C++ and Rust stream instead of allocating the zero suffix and save memory at equal time. Go improves both measurements.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1385_math.cpp](1385_math.cpp) | G++ 13.2 x64 | math | O(N) output time; O(N) string space | AC | 0.015 s | 372 KB | 11285827 |
| [1385_math_number_theory.go](1385_math_number_theory.go) | Go 1.14 x64 | math, number_theory | O(N^2) conservative arithmetic/conversion; O(N) digits | AC | 0.031 s | 1428 KB | 11308776 |
| [1385_math_number_theory.java](1385_math_number_theory.java) | Java 1.8 | math, number_theory | O(N^2) conservative arithmetic/conversion; O(N) digits | AC | 0.078 s | 1388 KB | 11308767 |
| [1385_math_number_theory.py](1385_math_number_theory.py) | Python 3.12 x64 | math, number_theory | O(N^2) conservative arithmetic/conversion; O(N) digits | AC | 0.078 s | 608 KB | 11308764 |
| [1385_math.rs](1385_math.rs) | Rust 1.75 x64 | math | O(N) output time; O(N) string space | AC | 0.015 s | 224 KB | 11285843 |
| [1385_math.go](1385_math.go) | Go 1.14 x64 | math | O(N) output time; O(N) string space | AC | 0.031 s | 1116 KB | 11285831 |
| [1385_math.java](1385_math.java) | Java 1.8 | math | O(N) output time; O(N) string space | AC | 0.109 s | 1648 KB | 11285839 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1385_math_optimized.py](1385_math_optimized.py) | Python 3.12 x64 | math | O(N) output time; O(N) string space | AC | 0.078 s | 392 KB | 11285836 |
| [1385_math_optimized.cpp](1385_math_optimized.cpp) | G++ 13.2 x64 | math | O(N) output time; O(1) auxiliary space | AC | 0.015 s | 120 KB | 11308752 |
| [1385_math_optimized.java](1385_math_optimized.java) | Java 1.8 | math | O(N) output time; O(1) auxiliary space | AC | 0.078 s | 340 KB | 11341963 |
| [1385_math_optimized.go](1385_math_optimized.go) | Go 1.14 x64 | math | O(N) time; O(1) space | AC | 0.015 s | 280 KB | 11328274 |
| [1385_math_optimized.rs](1385_math_optimized.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.015 s | 52 KB | 11342360 |
