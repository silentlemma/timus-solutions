# 1259. How to become a star

[Timus 1259](https://acm.timus.ru/problem.aspx?space=1&num=1259) · difficulty 398 · math

Original problem by Pavel Egorov, from the Open Team Programming Contest for Schoolchildren of the Sverdlovsk Region, October 11, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Fix an angle α with 0 < α < π. A polyline starts with the segment from
(0, 0) to (1, 0); each next segment is the previous one rotated by α
counterclockwise about its free end. The construction stops as soon as
the polyline closes, and the result is a star whose number of vertices
is the number of segments. How many different stars have exactly N
vertices (3 ≤ N ≤ 100 000)?

Time limit: 1 second. Memory limit: 64 MB.

## Input

N.

## Output

The number of stars with N vertices.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
11
```

Output:

```
5
```

### Example 2

Input:

```
25
```

Output:

```
10
```

## Solution

Rotating a segment about its far end by α makes the next segment point
in the direction of the previous one turned by β = α + π. So the
segments are unit vectors at angles 0, β, 2β, …, and the polyline closes
after k segments exactly when their sum is zero:

```text
1 + e^{iβ} + … + e^{i(k−1)β} = 0  ⇔  e^{ikβ} = 1 and e^{iβ} ≠ 1
```

Closing first after N segments means β = 2πm / N with gcd(m, N) = 1.
Since π < β < 2π, m runs over N/2 < m < N. The numbers coprime to N
come in pairs m and N − m, one on each side of N/2 (for N ≥ 3 neither
equals N/2), so the answer is φ(N) / 2, with Euler's totient φ found by
trial division. `O(√N)`.

Pitfalls:

- only turns between π and 2π are allowed, so the answer is half of
  φ(N), not all of it (a star and its mirror image are different
  polylines, but only one of them turns counterclockwise by α < π);
- a star must close for the first time at N: angles with gcd(m, N) > 1
  close earlier and give stars with fewer vertices.

The formula was compared for every N from 3 to 299 with summing the unit
steps for each candidate angle and noting when the sum first returns
to zero.

The totient factorization keeps only the input value, remaining factor, totient and divisor: O(1) algorithmic machine words, without a sieve or factor list. For N ≤ 100000 all operands and divisor squares fit native integers, so O(√N) counts bounded-word operations. Basic Rust additionally retains I input bytes with read_to_string, and Python retains its input line: their total input storage is O(I). Optimized Go uses fixed 16-byte input and output arrays; optimized Java uses a 1024-byte input buffer. Reading consumed input adds O(I) byte work. No separate optimized Rust implementation is published.

## Optimized solutions

Optimized Go computes the same totient, removes the factor two first and then tests only odd divisors. It stops when the divisor squared exceeds the remaining factor. Small fixed byte buffers avoid general string formatting; standard-handle I/O retries interrupted calls and completes partial writes. Optimized Java retains trial division and replaces Scanner with a fixed-buffer integer reader. Both retain O(√N) bounded-word arithmetic and O(1) algorithmic state. The C++, Python and Rust basic implementations already qualify and are reused directly. The readable Go and Java basics remain for comparison; only the qualifying optimized Java is required for Java performance coverage.

## Language notes

These notes describe the simple implementations.

- All languages compute the totient by trial division.


## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1259_math.cpp](1259_math.cpp) | G++ 13.2 x64 | math | O(√N) | AC | 0.015 s | 128 KB | 11284111 |
| [1259_math.go](1259_math.go) | Go 1.14 x64 | math | O(√N) | AC | 0.031 s | 1076 KB | 11284112 |
| [1259_math.java](1259_math.java) | Java 1.8 | math | O(√N) | AC | 0.125 s | 1580 KB | 11284116 |
| [1259_math.py](1259_math.py) | Python 3.12 x64 | math | O(√N) | AC | 0.062 s | 424 KB | 11284113 |
| [1259_math.rs](1259_math.rs) | Rust 1.75 x64 | math | O(√N) | AC | 0.015 s | 224 KB | 11284119 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1259_math_optimized.go](1259_math_optimized.go) | Go 1.14 x64 | math | O(√N) | AC | 0.015 s | 268 KB | 11311211 |
| [1259_math_optimized.java](1259_math_optimized.java) | Java 1.8 | math | O(√N) | AC | 0.078 s | 424 KB | 11324812 |
