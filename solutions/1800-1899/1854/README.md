# 1854. Negotiations with Parthians

[Timus 1854](https://acm.timus.ru/problem.aspx?space=1&num=1854) · difficulty 424 · number_theory

Original problem by Grigoriy Nazarov, from the Ural SU Team.GOV Contest at the Petrozavodsk summer session, August 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given a positive odd integer n, find its largest odd divisor that has an odd number of positive divisors. Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

An odd integer n (1 ≤ n ≤ 10¹⁸ − 1).

## Output

The largest suitable number of gods.

## Checking

Repository tests compare exactly one whitespace-separated integer token. A different integer, decimal notation, extra tokens or missing output fails; surrounding whitespace may vary. There is no floating-point tolerance for the answer.

## Examples

### Example 1

Input:

```
42525
```

Output:

```
2025
```

## Solution

Divisors of d pair as k and d/k. The divisor count is odd exactly when one pair coincides, so d must be a perfect square. Every divisor of odd n is odd; the answer is the largest square divisor, the product of p^(2 floor(e/2)) over the prime exponents of n.

Let N be the original input and m the shrinking residual. Try odd candidates p while p³≤m, divide out their entire powers, and keep the largest even exponent in the answer. Composite candidates cannot divide m after their smaller prime factors have been removed. When the loop stops, m cannot have three prime factors with multiplicity: its smallest factor would be at most its cube root and would already have been removed. The remaining m is 1, a prime, a product of two distinct primes or a prime square. Only a nontrivial square contributes; an exact square test also safely accepts m=1. This proves completeness without factoring up to sqrt(N).

The C++/Go/Java/Rust teaching loops inspect at most O(N^(1/3)) candidates, using O(1) arithmetic state under N<10¹⁸. Their floating square-root estimate is corrected by integer comparisons. Reading I bytes costs O(I); canonical input has at most 18 digits and a newline, so retained input does not grow with a collection size.

Teaching Python has a separate unconditional cost. With R=10⁶, it builds a bytearray of R+1 sieve flags and marks multiples in O(R log log R) work and O(R) space, even when n=1. It then scans odd candidates and tests divisibility only when the flag says prime; it does not iterate over a prebuilt prime list. Total time is O(R log log R+N^(1/3)), space O(R), plus input bytes. Its exact isqrt avoids floating guesses.

In the own example 42525=3⁵·5²·7, the even exponent parts give 3⁴·5²=2025. A large squared prime can remain after trial division and must still be recognised; integer comparisons prevent a rounded float from treating a nearby nonsquare as square.

## Optimized solutions

Go and Rust test the whole residual for being square initially and after each successfully removed prime factor. A square residual is already its own largest square divisor, so it can be multiplied into the answer and returned immediately. They still scan odd divisors; they do not use Python's wheel. Their exact square roots use integer binary search with high bound 10⁹+1. If t distinct factors are successfully removed, this adds O((t+1) log(N+1)) square-root work to O(N^(1/3)) candidate tests; t≤log₃ N. Arithmetic storage is constant.

Compact Python removes factor 3 first and tests only 6k−1 and 6k+1 candidates. Exact isqrt supplies the same early-square exits. It builds neither the million-entry sieve nor an answer table. There are O(N^(1/3)) candidate tests and constant arithmetic state in the stated at-most-60-bit domain. Keep the readable sieve-based source as a separate implementation.

The next odd cube tested is at most 1000001³, below 2⁶³; square-root products through (10⁹+1)² also fit signed 64 bits. Every accumulated factor is a square divisor of N, so multiplying the final square residual cannot overflow N. Go uses bounded standard-handle I/O; Rust uses a C entry with getchar/putchar and twenty output bytes, enough for eighteen answer digits plus newline.

Selected pairs are Go 0.031 s/1160 KB→0.031 s/280 KB, Rust 0.062 s/224 KB→0.031 s/48 KB, and teaching CPython 3.12 0.171 s/1928 KB→compact PyPy 3.10 0.125 s/1068 KB. The Python pair changes both source and interpreter, so it does not isolate an algorithm-only or runtime-only gain. All simple files remain; C++ and Java already provide qualifying coverage without duplicate compact copies.

## Language notes

Teaching C++/Go/Java/Rust all use integer-corrected floating square-root guesses and odd trial candidates. Python's base always allocates its fixed sieve; the compact Python source uses a 6k±1 wheel and exact isqrt. Compact Go/Rust binary roots take at most about thirty iterations each and occur only initially, after successful factor removal and finally. Their I/O buffers are fixed; simple Rust retains the single input String. Input length, arithmetic width and the fixed sieve parameter are separate from N in the complexity cells.

The common [rating criteria](../../RATING_CRITERIA.md) apply, without a separate first-place goal. C++ has 50 eligible current rivals: teaching time 1/51 at 112 KB passes time alone. Java has 14: teaching time 7/15 at 488 KB passes top ten by time alone, so remove its simple-source marker. Retained simple versions are not optimization targets.

The compact PyPy run has twelve exact PyPy rivals, so ordinary current-family ranking applies: time 2/23 and memory 7/23 both pass top ten. Its 1068 KB requires memory comparison; the unstarred row is correct. Teaching CPython has ten exact rivals, requiring the prescribed third reference 11125224 at 0.156 s/1200 KB: limits 0.17940 s and 1380 KB. Teaching 0.171 s/1928 KB passes time but fails memory; it is still retained for clarity and the PyPy file covers the family.

Neither Go nor Rust has an eligible foreign submission in any compiler version. Their numerical ranks are unknown. Existing compact markers stay historical, with separate individual algorithm reviews against the Accepted C++ source supplying qualitative coverage. This is not a measured rank failure or an invented first place. Every source byte, Accepted ID and time/memory pair remains unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1854_number_theory.cpp](1854_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(N^(1/3)) trials; O(1) arithmetic state | AC | 0.015 s | 112 KB | 11327561 |
| [1854_number_theory.go](1854_number_theory.go) | Go 1.14 x64 | number_theory | O(N^(1/3)) trials; O(1) arithmetic state | AC | 0.031 s | 1160 KB | 11290776 |
| [1854_number_theory.java](1854_number_theory.java) | Java 1.8 | number_theory | O(N^(1/3)) trials; O(1) arithmetic state | AC | 0.125 s | 488 KB | 11327560 |
| [1854_number_theory.py](1854_number_theory.py) | Python 3.12 x64 | number_theory | O(R log log R + N^(1/3)) time; O(R) space | AC | 0.171 s | 1928 KB | 11327562 |
| [1854_number_theory.rs](1854_number_theory.rs) | Rust 1.75 x64 | number_theory | O(N^(1/3)) trials; O(1) arithmetic state | AC | 0.062 s | 224 KB | 11290781 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1854_number_theory_optimized.go](1854_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(N^(1/3)+(t+1) log(N+1)) time; O(1) state | AC | 0.031 s | 280 KB | 11314959 |
| [1854_number_theory_optimized.py](1854_number_theory_optimized.py) | PyPy 3.10 x64 | number_theory | O(N^(1/3)) trials; O(1) arithmetic state | AC | 0.125 s | 1068 KB | 11327061 |
| [1854_number_theory_optimized.rs](1854_number_theory_optimized.rs) \* | Rust 1.75 x64 | number_theory | O(N^(1/3)+(t+1) log(N+1)) time; O(1) state | AC | 0.031 s | 48 KB | 11314970 |

\* Accepted Go/Rust alternatives with unknown numerical ranks because no eligible rivals exist. Historical markers remain; separate source-bound algorithm reviews close qualitative coverage.
