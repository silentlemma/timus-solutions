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

The factorization keeps only n, rest, phi and a divisor: O(1) machine words of algorithmic auxiliary space, with no factor list or sieve. For N≤100000 these operands and divisor squares fit native integer types; O(√N) counts constant-cost bounded-word arithmetic. Rust base additionally retains I input bytes, O(I) total input storage; Python retains its input line while parsing. Fast Go has fixed 16-byte input/output arrays; fast Rust 64-byte input, 32-byte output and 20-digit scratch arrays; Java FastInput has a fixed 1024-byte buffer. Thus buffers add bounded storage rather than O(N); reading the consumed input adds linear byte work.

## Optimized solutions

Both versions compute half of Euler's totient by removing prime factors from the remaining value and updating the totient once per distinct factor. Go removes two first and then checks odd divisors. Rust removes two and three first and checks only divisors congruent to one or five modulo six. Both stop when the divisor squared exceeds the remaining value. Both read and write the single integer through small fixed byte buffers, without `Scanner` or string formatting. Go accesses standard handles directly, retrying interrupted calls and completing partial writes. Rust reads and writes through the C runtime.

The accepted Rust 1.75 x64 run takes 0.046 s versus 0.015 s for the base and uses 48 KB versus 224 KB.

The source-bound saved audit and shared [rating criteria](../../RATING_CRITERIA.md) qualify the reused C++ base by ordinary time, Python and Rust bases by their sparse exact-compiler time references. Base Go 1076 KB qualifies both ordinary metrics; fast Go 268 KB needs only time. Simple Java 0.125 s / 1580 KB fails its required metrics and remains a teaching source; fast Java 0.078 s / 424 KB qualifies by time. Fast Rust 0.046 s / 48 KB misses its sparse time reference despite lower memory; the existing fast Rust asterisk remains. Below 1024 KB memory is not compared. Meaningful simple rows carry no optimization asterisk, and no identical fast files are created.

`1259_math_optimized.java`. Java retains the algorithm and its data structures described for the simple version. A fixed byte buffer and FastInput replace Scanner and its regular-expression and locale machinery. Integer tokens are parsed directly; strings still use UTF-8 decoding when requested, and decimal tokens retain explicit numeric conversion. Lookahead keeps a token only when needed. The output algorithm is unchanged. This removes general-purpose parsing overhead; the table describes algorithmic work, with input scanning linear in the number of bytes and a bounded input buffer.

Compared with `1259_math.java`: time 0.125 s → 0.078 s; memory 1580 KB → 424 KB.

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
| [1259_math_optimized.rs](1259_math_optimized.rs) \* | Rust 1.75 x64 | math | O(√N) | AC | 0.046 s | 48 KB | 11311236 |
| [1259_math_optimized.java](1259_math_optimized.java) | Java 1.8 | math | O(√N) | AC | 0.078 s | 424 KB | 11324812 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
