# 1355. Bald Spot Revisited

[Timus 1355](https://acm.timus.ru/problem.aspx?space=1&num=1355) · difficulty 212 · number_theory

Original problem by Aleksandr Bikbaev, from the School Championship, March 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Taverns are numbered by positive integers, and from tavern n one may go
only to a tavern whose number is a multiple of n. A walk starts at
tavern a and must end at tavern b, with a mug of ale in every tavern on
the way, a and b included. For each of T ≤ 20 pairs with
1 ≤ a, b ≤ 10⁹, print the largest number of mugs, or 0 if b cannot be
reached.

Time limit: 1 second. Memory limit: 64 MB.

## Input

T, then T lines with a and b.

## Output

T lines with the answers.

## Checking

Exact answer tokens. Each new source has its own full target-runtime checks, independent mathematical comparisons and source-bound Accepted; retained simple versions keep their own metrics.

## Examples

### Example 1

Input:

```
5
30 89
2 16
3 243
1 1
2 2
```

Output:

```
0
4
5
1
1
```

## Acceptance update

Refreshed files: [1355_number_theory_math.py](1355_number_theory_math.py). Their new exact-source Accepted results are listed in the solution tables. Earlier comparison measurements and rankings for these files refer to preceding source snapshots and are retained as historical evidence. The cached audit confirms qualifying coverage in every available language. Teaching versions are retained for clarity; a source that also serves as the fast version must meet the performance criterion.

## Solution

Every number on the walk divides the next one, so b is reachable only
when a divides b. Then each step multiplies the number by some factor
greater than 1, and the product of all the factors is q = b / a. To
visit as many taverns as possible, each factor should be a single
prime, so the number of steps is Ω(q), the count of prime factors of q
with repetition. The answer is 1 + Ω(q), counting tavern a itself.

Trial division up to √q ≤ 31 623 finds Ω(q). `O(T · √(b / a))`.

Pitfalls:

- a = b gives one mug, not zero (example);
- b smaller than a, or not a multiple of it, gives 0 (test 04);
- T can be 0, and then no answers are printed (test 02);
- q = 2²⁹ gives the most steps, 30 mugs (test 03).

## Optimized solutions

`1355_number_theory_optimized.go`. Keep factorization of R=B/A: reject nondivisibility, return one for R=1, remove factor two and then odd divisors. Multiplicities determine the same answer; no sieve or stored factors. O(Σ√R) time over queries and constant auxiliary space. Use bounded 256-byte input and 64-byte output buffers with Go 1.14 syscall.Read/Write, retrying EINTR and partial writes and handling zero-byte EOF. This removes fmt/bufio/os.File initialization overhead. Linux tests and Windows cross-builds establish functional/build checks; the paired memory figures below come from our own exact Windows judge Accepted. Preserve the readable teaching source.

Compared with `1355_number_theory.go`: time 0.015 s → 0.046 s; memory 1100 KB → 268 KB.

`1355_number_theory_optimized.rs`. Keep the prime-factor count with multiplicity for B/A and the extra initial element. Return zero when A does not divide B. Strip factor two first, then test odd divisors only, using d<=value/d; a remaining prime adds one. This is the same trial-factorization algorithm with fewer divisions, streamed queries and direct output. Worst-case O(sum sqrt(B/A)) over divisible queries and O(1) auxiliary storage; ratio one still gives one.

Compared with `1355_number_theory.rs`: time 0.015 s → 0.015 s; memory 212 KB → 44 KB.

Trial division remains the teaching version. The faster Python source computes the gcd of the quotient with a fixed product of all primes up to 1000. This square-free gcd identifies the small prime divisors. Divide each of them out of the quotient with its full multiplicity. The remaining factors exceed 1000, so a quotient bounded by 10^9 can contain at most two. A second fixed product covers the primes from 1001 through 31623. A remaining composite must have a factor in that range, while a remaining prime above 10^6 has gcd 1 with the product. Count one or two factors accordingly. The products are generated once from a sieve and stored as hexadecimal constants.

- `1355_number_theory_math.py`: 0.062 s / 584 KB; base `1355_number_theory.py`: 0.109 s / 392 KB; relative change: time -43.1%, memory +49.0%.

## Language notes

Use the shared [criteria](../../RATING_CRITERIA.md), without separate first-place or 30% improvement admission. Only memory strictly below 1024 KB excludes memory comparison; exactly 1024 KB requires both metrics. Exclude rival times below 0.015 s and floor only our own time. Historical comparisons retain paired measurements from their own revisions, not mixed with current receipts.

Rust has one eligible older-compiler rival in the same-language fallback, so both base and optimized time ranks 1/2 pass; admission is not based on an empty sample or measured improvement. Go likewise falls back to two older-compiler rivals: base time/memory ranks 1/3 and 2/3 pass, optimized time 3/3 passes below 1024 KB. C++ time 1/62 and Java 3/45 pass. Python has four exact CPython rivals: the third reference gives a 0.30475 s time limit, passed by both base 0.109 s / 392 KB and current math #11330230, 0.062 s / 616 KB. The earlier 0.062 s / 584 KB math comparison is historical. Simple sources remain; no duplicate optimized copy is required for an already qualifying base.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1355_number_theory.cpp](1355_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(T·√(b/a)) | AC | 0.015 s | 132 KB | 11285268 |
| [1355_number_theory.go](1355_number_theory.go) | Go 1.14 x64 | number_theory | O(T·√(b/a)) | AC | 0.015 s | 1100 KB | 11285270 |
| [1355_number_theory.java](1355_number_theory.java) | Java 1.8 | number_theory | O(T·√(b/a)) | AC | 0.078 s | 448 KB | 11285272 |
| [1355_number_theory.py](1355_number_theory.py) | Python 3.12 x64 | number_theory | O(T·√(b/a)) | AC | 0.109 s | 392 KB | 11285271 |
| [1355_number_theory.rs](1355_number_theory.rs) | Rust 1.75 x64 | number_theory | O(T·√(b/a)) | AC | 0.015 s | 212 KB | 11285273 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1355_number_theory_math.py](1355_number_theory_math.py) | Python 3.12 x64 | number_theory, math | O(T*(P+log Q)) bounded arithmetic, P=1000 | AC | 0.062 s | 616 KB | 11330230 |
| [1355_number_theory_optimized.rs](1355_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(sum sqrt(B/A)) time; O(1) space | AC | 0.015 s | 44 KB | 11325504 |
| [1355_number_theory_optimized.go](1355_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(Σ√R) time; O(1) space | AC | 0.046 s | 268 KB | 11325656 |
