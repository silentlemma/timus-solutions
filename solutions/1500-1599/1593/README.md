# 1593. Square Country. Version 2

[Timus 1593](https://acm.timus.ru/problem.aspx?space=1&num=1593) · difficulty 725 · math

Original problem prepared by Fedor Menshikov, with special thanks to Svyatoslav Demidov.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Land is sold in square plots with positive integer sides, a plot of side a costing
a². Spend exactly N ≤ 10¹⁵ on as few plots as possible and print how
many plots that takes. This is
[problem 1073](../../1000-1099/1073/README.md) with a much larger N.

Time limit: 1 second. Memory limit: 64 MB.

## Input

A positive integer N, 1 ≤ N ≤ 10¹⁵.

## Output

The least number of squares that add up to N.

## Checking

Repository tests compare the complete output after stripping trailing whitespace only. Print one decimal integer from 1 to 4, the minimum number of positive integer squares. Leading whitespace, changed internal text and extra tokens remain significant.

## Examples

### Example 1

Input:

```
28
```

Output:

```
4
```

## Solution

By Lagrange's theorem every N is a sum of four squares, so the answer is
1 to 4, and classical theorems tell which:

- 1 when N is a perfect square;
- 2 when every prime of the form 4 k + 3 divides N an even number of
  times (Fermat's theorem on sums of two squares);
- 4 when N = 4ᵃ(8 b + 7), after removing every factor 4 (Legendre's
  three-square theorem);
- 3 otherwise.

Only the two-square test needs the factorization of N. In C++, Go, Java
and Rust trial division by odd numbers up to √N, at most about 1.6·10⁷
of them, is fast enough; whatever is left at the end is 1 or a prime. In
Python that loop is too slow, so small divisors up to 1000 are removed
by trial division and the rest is split by Pollard's rho, with a
Miller–Rabin test using the first twelve primes as bases, which is exact
far beyond 10¹⁵.

Python's complexity is an expected estimate for randomized rho; its
retries give no deterministic worst-case time bound.

The answers were checked against a dynamic programming over all N up to
20000.

Pitfalls:

- the square root needs care: a floating-point root of a number near
  10¹⁵ can be off by one, so it is corrected with integer steps;
- the product of two primes near √N, both 4 k + 3, has no small factor
  and leaves remainder 1 modulo 4, so stopping trial division at the
  cube root and guessing about the rest gives a wrong answer (test 06);
- the factor left after trial division must be checked too: when N is a
  prime 4 k + 3 itself, nothing divides it below √N (test 08); the prime
  2 never matters, since 2 = 1 + 1.
- generated inputs must also respect N ≤ 10¹⁵: bound the prime search
  in generator mode 2, and reserve the +7 before multiplying by 4ᵃ in
  mode 4. Neither boundary issue affects a stored numbered test.

The trial-division C++/Go/Java/Rust algorithms use O(1) live numeric state: no table up to N and no list of all trial divisors. Rust also retains O(I) full input; line-reading versions temporarily retain their input line, with I denoting raw input bytes. Factorization versions store O(log N) factor/parity entries and recursion frames because each nontrivial split reduces the operand and N has at most floor(log₂N) prime factors with multiplicity. Each rho walk itself uses O(1) scalar residues: batches accumulate a product rather than a list of points. Simple Python additionally stores the factor list; the optimized sets retain only relevant odd parities. Counts here are bounded-size words for N≤10¹⁵; arbitrary-precision bit costs would need a separate model outside this task range.

## Optimized solutions

The optimized versions check for a square and apply Legendre's test before factoring. Miller–Rabin identifies prime factors, and Pollard's rho splits remaining composite factors. Square factors can be dropped because they contribute even exponents.

The rho estimate assumes pseudorandom mapping behavior modulo a least prime factor p: a birthday-style collision suggests O(√p) iterations, hence O(N^(1/4)) for a balanced composite. This is a heuristic model, as in [Pollard](https://pages.cs.wisc.edu/~cs812-1/pollardrho.pdf) and [Brent](https://maths-people.anu.edu.au/brent/pd/rpb051a.pdf).

The optimized implementations actually try c=1,2,… deterministically, with cycle-doubling batches of 64 and a per-attempt cycle cap of 65536; the outer retry count is unbounded. Simple Python chooses random parameters after trial division below 1000. Neither variant has a proved deterministic worst-case running-time guarantee. The table’s O(N^(1/4) log N) label is a conventional heuristic word-work estimate including gcd/primality overhead, not a theorem about these fixed parameter sequences or a bit-complexity bound. Twelve fixed Miller–Rabin bases take O(log N) modular multiplications per primality test. Early square/Legendre/residue checks often avoid factorization; they do not change the retry guarantee.

G++ 13.2 x64, submission 11322019. Time 0.171 → 0.031 s, memory 116 → 172 KB.

Go 1.14 x64, submission 11322020. Time 0.203 → 0.031 s, memory 1072 → 1104 KB.

Java 1.8, submission 11322021. Time 0.578 → 0.109 s, memory 1624 → 524 KB.

Python 3.12 x64, submission 11322023. Time 0.109 → 0.093 s, memory 944 → 780 KB.

Rust 1.75 x64, submission 11322024. Time 0.156 → 0.046 s, memory 220 → 216 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11322314 · Go 1.14 x64 №11322315 · Java 1.8 №11322316 · Python 3.12 x64 №11322319 · Rust 1.75 x64 №11322320.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

Meaningful trial-division and factorization versions are retained. C++, Java and Rust have qualifying optimized exact sources; the Python base and optimized sources both qualify by time alone below 1024 KB. Go has no eligible rival after compiler/language fallback: its unchanged optimized source is individually reviewed against unchanged optimized C++, with an explicit source-bound qualitative approval and no invented numerical rank. Its existing numerical-unknown star remains. C++/Rust use widened 128-bit modular products, Go uses `Mul64`/`Div64`, Java uses its bounded strictfp quotient/remainder routine, and Python uses exact integers. All source/compiler/Accepted pairs remain their own observations.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1593_math.cpp](1593_math.cpp) | G++ 13.2 x64 | math | O(√N) | AC | 0.171 s | 116 KB | 11322314 |
| [1593_math.go](1593_math.go) | Go 1.14 x64 | math | O(√N) | AC | 0.203 s | 1072 KB | 11322315 |
| [1593_math.java](1593_math.java) | Java 1.8 | math | O(√N) | AC | 0.578 s | 1624 KB | 11322316 |
| [1593_math.py](1593_math.py) | Python 3.12 x64 | math | O(N^(1/4) log N) heuristic | AC | 0.109 s | 944 KB | 11322319 |
| [1593_math.rs](1593_math.rs) | Rust 1.75 x64 | math | O(√N) | AC | 0.156 s | 220 KB | 11322320 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1593_math_optimized.cpp](1593_math_optimized.cpp) | G++ 13.2 x64 | math | O(N^(1/4) log N) heuristic | AC | 0.031 s | 172 KB | 11322019 |
| [1593_math_optimized.go](1593_math_optimized.go) \* | Go 1.14 x64 | math | O(N^(1/4) log N) heuristic | AC | 0.031 s | 1104 KB | 11322020 |
| [1593_math_optimized.java](1593_math_optimized.java) | Java 1.8 | math | O(N^(1/4) log N) heuristic | AC | 0.109 s | 524 KB | 11322021 |
| [1593_math_optimized.py](1593_math_optimized.py) | Python 3.12 x64 | math | O(N^(1/4) log N) heuristic | AC | 0.093 s | 780 KB | 11322023 |
| [1593_math_optimized.rs](1593_math_optimized.rs) | Rust 1.75 x64 | math | O(N^(1/4) log N) heuristic | AC | 0.046 s | 216 KB | 11322024 |

\* Accepted; Go has no eligible numerical comparison. Its unchanged source has qualitative approval against C++; the existing numerical-unknown marker is retained.
