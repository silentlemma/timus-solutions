# 1222. The highest product of numbers with a given sum

[Timus 1222](https://acm.timus.ru/problem.aspx?space=1&num=1222) · difficulty 144 · math

Original problem: folklore, proposed by Leonid Volkov, from the Seventh Ural State University Collegiate Programming Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

For `1 ≤ N ≤ 3000`, split N into one or more positive integers so that their product is as large as possible. Output that product exactly.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`.

## Output

The largest product.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
7
```

Output:

```
12
```

## Solution

For N≤3 a single summand is optimal. For larger N, a part k>4 can be replaced by 2 and k−2, increasing the product since 2(k−2)>k; a 4 may be replaced by two 2s without change. If a partition has a 1 and another positive part k, merging them preserves the sum and strictly raises their product contribution: 1·k = k < k+1. Thus an optimal partition with another part cannot contain a 1. Thus use 2s and 3s; three 2s are inferior to two 3s because 8<9, leaving at most two 2s. Use all 3s for remainder zero, one 2 for remainder two, or replace a 3 and the leftover 1 by 4 for remainder one.

At N=3000 the result has at most 478 decimal digits, far beyond 64 bits. Repeated multiplication by a small integer uses conservative O(N²) digit work and O(N) live result/output storage, plus arithmetic library workspace. Built-in power may use larger multiplications rather than literally repeating N operations. The C++ compact variant reserves a fixed 1000-digit array.

Pitfalls: N=1 gives 1; N=4 gives 4; never keep a remainder 1 as a factor. The local checker compares exact decimal output text, normalizing line endings and ignoring trailing whitespace. Stored and generated cases exercise small boundaries and the largest input.

## Optimized solutions

Java computes the same optimal decomposition using base-10^9 limbs and online multipliers up to 3^18, avoiding BigInteger. Each long intermediate stays below 10^9·3^18<2^63; lower limbs print padded to nine digits. Rust also uses nine decimal digits per u32 limb, repeatedly multiplying by the small integer three: 3·(10^9−1)+2<2^32. It emits padded groups directly without a full decimal String. Both retain conservative O(N²) limb work and O(N) result storage. C++ replaces the growing decimal vector by a fixed global 1000-digit array. These are storage and constant-factor changes to the same proved decomposition.

The paired table receipts show equal C++ time with less memory, less Java time and memory, and equal Rust time with less memory. The slower duplicate PyPy power/exit variant has been preserved privately with its comments. The current source-matched tables are authoritative; no old pending-receipt or superseded byte revision is presented as current.

## Language notes

The cached numerical audit qualifies both C++ versions, basic Go and CPython, compact Java and both Rust versions. Readable Java remains even though its basic receipt misses the memory target. Apply the shared [rating criteria](../../RATING_CRITERIA.md), using only time for candidate memory strictly below 1024 KB. Every listed receipt verifies its own exact current source; meaningful basics and comments are preserved.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1222_math.cpp](1222_math.cpp) | G++ 13.2 x64 | math | O(N²) | AC | 0.015 s | 176 KB | 11331135 |
| [1222_math.go](1222_math.go) | Go 1.14 x64 | math | O(N²) | AC | 0.015 s | 1216 KB | 11331004 |
| [1222_math.java](1222_math.java) | Java 1.8 | math | O(N²) | AC | 0.109 s | 1688 KB | 11331043 |
| [1222_math.py](1222_math.py) | Python 3.12 x64 | math | O(N²) | AC | 0.093 s | 420 KB | 11331062 |
| [1222_math.rs](1222_math.rs) | Rust 1.75 x64 | math | O(N²) | AC | 0.015 s | 204 KB | 11331100 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1222_math_optimized.cpp](1222_math_optimized.cpp) | G++ 13.2 x64 | math | O(N²) | AC | 0.015 s | 112 KB | 11331136 |
| [1222_math_optimized.java](1222_math_optimized.java) | Java 1.8 | math | O(N²) time; O(N) space | AC | 0.093 s | 348 KB | 11327402 |
| [1222_math_optimized.rs](1222_math_optimized.rs) | Rust 1.75 x64 | math | O(n²) limb work; O(n) digits | AC | 0.015 s | 64 KB | 11325523 |

