# 1554. Multiplicative Functions

[Timus 1554](https://acm.timus.ru/problem.aspx?space=1&num=1554) · difficulty 639 · number_theory

Original problem from the Novosibirsk SU Contest at the Petrozavodsk Training Camp, September 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given the first N values (N ≤ 10⁴) of a multiplicative function F with
values modulo 2007, find the first N values of its inverse G under
Dirichlet convolution, (F * G)(n) = Σ F(n/d)·G(d) over the divisors d of
n, which must be 1 at n = 1 and 0 elsewhere.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

The first line contains 1 ≤ N ≤ 10000. The second contains N integers F(1),…,F(N), each from0 to2006. The input represents a multiplicative function modulo2007: F(1)=1, and F(ab)=F(a)F(b) modulo2007 whenever gcd(a,b)=1. Output residues in0…2006.

## Output

G(1), …, G(N) on one line.

## Checking

Repository tests compare the complete output after stripping trailing whitespace only. Print N integer residues on one line, separated by single spaces. Leading whitespace, altered internal separators or extra tokens are significant.

## Examples

### Example 1

Input:

```
8
1 2 3 4 5 6 7 8
```

Output:

```
1 2005 2004 0 2002 6 2000 0
```

## Solution

At n = 1 the condition reads F(1)·G(1) = 1. For n > 1 it gives
F(1)·G(n) = −Σ F(n/d)·G(d) over the proper divisors d of n, all smaller
than n. A multiplicative F has F(1) = 1; the solutions still divide by
F(1), through its inverse modulo 2007, which costs nothing.

So G is filled in increasing order like a sieve: once G(d) is known,
add F(k)·G(d) to an accumulator at every multiple d·k ≤ N with k ≥ 2;
when the loop reaches n, its accumulator holds the whole sum over the
proper divisors. This takes O(N log N) steps, about 10⁵.
The results were checked against the definition directly.

Pitfalls:

- 2007 = 9·223 is not prime, so −1 is 2006 and inverses need the
  extended Euclidean algorithm or a library call;
- the inverse of 1 everywhere is the Möbius function (test 01), of the
  identity n·μ(n) (test 03), of Liouville's function |μ| (test 04).

All versions use O(N) numeric cells for the function, inverse and/or pending sums. The simple Python accumulator is not reduced on each update: acc[d*k] += F(k)*G(d), and only G(d) is reduced when derived. Thus its pending cells may exceed2006; Python integers hold them exactly. At n, at most tau(n)−1 terms each ≤2006² accumulate, giving a finite bound for N≤10000. Native implementations reduce their pending sums on each update, and compact Go/Rust/Java can retain residues in16-bit cells with wider arithmetic. Input text/token arrays and a buffered answer, where retained, add O(I) and O(N) bytes/references; the divisor sieve remains O(N log N) arithmetic work under the stated bounds.

## Optimized solutions

Compact Go, Rust and Java reduce every pending update modulo2007, so their stored function values and sums fit16bits; multiplication uses a wider integer. Zero coefficients contribute nothing and their updates are skipped. This storage argument does not apply to the unreduced simple Python accumulator described above.

Go submission 11317288 took 0.031 s and used 968 KB, versus 0.031 s and 1676 KB for the base.

Rust submission 11317290 took 0.015 s and used 240 KB, versus 0.015 s and 940 KB for the base.

Java submission 11317291 took 0.109 s and used 528 KB, versus 0.109 s and 1152 KB for the base.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321745 · Go 1.14 x64 №11322093 · Java 1.8 №11322412 · Python 3.12 x64 №11321746 · Rust 1.75 x64 №11322455.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

Simple C++, Python and Java have qualifying numerical evidence; the separate compact Java also qualifies. Java is not an open rating target and has no star. Go and Rust have no eligible numerical rivals and retain unresolved numerical markers; their unchanged optimized sources have individually revalidated qualitative approvals against the unchanged simple C++ reference. These approvals provide algorithmic coverage without inventing a rank. All variants retain the same proper-divisor recurrence and their own exact Accepted measurement pairs.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1554_number_theory.cpp](1554_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(N log N) | AC | 0.015 s | 264 KB | 11321745 |
| [1554_number_theory.go](1554_number_theory.go) | Go 1.14 x64 | number_theory | O(N log N) | AC | 0.031 s | 1676 KB | 11322093 |
| [1554_number_theory.java](1554_number_theory.java) | Java 1.8 | number_theory | O(N log N) | AC | 0.109 s | 1152 KB | 11322412 |
| [1554_number_theory.py](1554_number_theory.py) | Python 3.12 x64 | number_theory | O(N log N) | AC | 0.109 s | 2636 KB | 11321746 |
| [1554_number_theory.rs](1554_number_theory.rs) | Rust 1.75 x64 | number_theory | O(N log N) | AC | 0.015 s | 940 KB | 11322455 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1554_number_theory_optimized.go](1554_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(N log N) | AC | 0.031 s | 968 KB | 11317288 |
| [1554_number_theory_optimized.rs](1554_number_theory_optimized.rs) \* | Rust 1.75 x64 | number_theory | O(N log N) | AC | 0.015 s | 240 KB | 11317290 |
| [1554_number_theory_optimized.java](1554_number_theory_optimized.java) | Java 1.8 | number_theory | O(N log N) | AC | 0.109 s | 528 KB | 11317291 |

\* Accepted; Go and Rust lack eligible numerical comparisons. Their source-bound qualitative approvals do not establish numerical ranks; the existing unresolved markers are retained. Java meets the shared target and is unmarked.
