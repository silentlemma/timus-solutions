# 2102. Does a number have exactly twenty prime factors

[Timus 2102](https://acm.timus.ru/problem.aspx?space=1&num=2102) · difficulty 147 · number_theory

Original problem by Vladimir Leskov, from the Ural FU Junior Championship 2016.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Tell whether the prime factorisation of n has exponents adding up to
exactly 20, that is whether n is a product of exactly 20 primes counted
with multiplicity. The limits are 2 seconds and 64 MB.

## Input

One line contains integer n, 1 ≤ n ≤ 10^18. Prime factors are counted with multiplicity; n=1 has none.

## Output

`Yes` or `No`.

## Checking

Local judging is exact: run_tests.same compares COMPLETE actual and expected texts after rstrip(). Only trailing whitespace of the whole output is ignored. Case, leading whitespace, internal spaces and extra output remain significant. Print exactly `Yes` or `No`; no floating tolerance.

## Examples

### Example 1

Input:

```
786432
```

Output:

```
No
```

### Example 2

Input:

```
2621440
```

Output:

```
Yes
```

### Example 3

Input:

```
5811307335
```

Output:

```
Yes
```

## Solution

Divide n by every d from 2 up to B = 2·10⁶ while d² ≤ n, counting the
prime factors removed. If the loop stops because d² exceeds what is
left, the rest is 1 or a prime and adds 0 or 1. Otherwise the rest is at
least B² = 4·10¹², so the removed part is at most 10¹⁸ / B², less than
2¹⁸, which means fewer than 18 factors so far; the rest has no factor
below B and is at most 10¹⁸ < B³, so it adds at most two. The total
cannot reach 20, and the answer is No. The work is O(min(sqrt n, B)).

In the own examples,786432=2^18*3 has 19 factors and gives No;2621440=2^19*5 and 5811307335=3^19*5 each have 20 and give Yes.

Let I be input bytes and B=2000000. A complete conservative bound is O(I+min(sqrt(n),B)+log(n)) time for every file, with bounded-integer arithmetic under n≤10^18. The log(n) term counts successful divisions. In optimized versions, while r>2 factors are missing, a surviving lower-bound test requires divisor^r≤n, hence divisor≤10^6; the first failing test exits. When r≤2, at least 18 factors were removed, so the residual≤10^18/2^18 and trial divisors≤1953125<B. Square-root primality uses divisors<1400. Thus their pruning does not remove the worst-case trial-division term. Python powers and big integers have bounded width only for this fixed domain; this is not an unbounded bit-complexity claim. Numeric auxiliary state is O(1). Simple Rust and optimized Python read the whole input, O(I) buffering; simple Python input() retains its sole line, O(I), and simple Java Scanner has conservative O(I) buffering. C++/Go and optimized Java stream with bounded storage, O(1). Canonical decimal input has at most 19 digits plus newline.

## Optimized solutions

`2102_number_theory_optimized.java`. Keep the exactly-20-prime-factors test. Remove twos and threes, then scan 6k-1/6k+1 divisors; enough checks the minimum possible remaining product using division before multiplication to avoid overflow. With at most two missing factors, test the square shortcut: only a square of a prime can supply exactly two. Math.sqrt is only a candidate, accepted after exact long root*root==n; a missed square safely uses the unchanged wheel fallback. After removing at least 18 factors the residual is at most 10^18/2^18, so root primality needs divisors below 1400 and fallback divisors are bounded by 1953125. Parse the single long byte by byte and write constant answer bytes. No answer table or probabilistic primality. Actual Java code passed 315488 exact factor cases and 100000 overflow-safe product-bound comparisons. Teaching trial division remains.

Exact-source Java 1.8 Accepted #11327435: 0.109 s / 468 KB. Saved 2026-11-20 compiler-cohort comparison: time 1/78, memory 1/78. Below 1024 KB strict admission uses time only: top ten or top 15%, with ties sharing a rank and percentile cutoff rounded up. Time qualifies; memory is waived. The unstarred row is correct. The previously documented optimized run #11304532 was 0.14 s / 400 KB; that is a separate historical pair, not this source's current measurement. Teaching sources remain unchanged.

- `2102_number_theory_optimized.java`: 0.109 s / 468 KB; retained teaching base `2102_number_theory.java`: 0.125 s / 1592 KB.

`2102_number_theory_optimized.py`. Keep the target of exactly 20 prime factors with multiplicity. Remove powers of two and three, then try divisors 6k-1 and 6k+1. While more than two factors are needed, divisor**remaining>n proves rejection. Once at most two remain, use exact isqrt: a square succeeds only when two factors are needed and its root is prime. At least 18 factors have then been removed, so the residual is at most 10^18/2^18; trial division of its square root for primality is below 1400. Nonsquares keep the wheel fallback, whose divisor bound is at most 1953125 in this phase. Fixed input bounds give constant storage; no float rounding, probabilistic primality or answer table. This Accepted is on PyPy 3.10; the old CPython measurement is a separate runtime pair. Top-level raw output precedes os._exit(0).

Exact-source PyPy 3.10 x64 Accepted #11327440: 0.125 s / 928 KB. Saved 2026-11-20 compiler-cohort comparison: time 8/28, memory 6/28. Below 1024 KB strict admission uses time only: top ten or top 15%, with ties sharing a rank and percentile cutoff rounded up. Time rank8/28 qualifies through top10, with memory waived; the row correctly has no asterisk. The previously documented optimized run #11304531 (Python 3.12 x64) was 0.265 s / 424 KB; that is a separate historical pair, not this source's current measurement. Teaching sources remain unchanged.

- `2102_number_theory_optimized.py`: 0.125 s / 928 KB; retained teaching base `2102_number_theory.py`: 0.453 s / 388 KB.

`2102_number_theory_optimized.cpp`. Keep exact prime-factor counting and the lower bound on the remaining product. For positive n≤10^18, ctz counts all factors two at once; divide out threes, then test only divisors 6k±1. While more than two prime factors are needed, multiply the lower bound in unsigned 128-bit arithmetic and stop as soon as it exceeds the remainder. Before that multiplication the bound is at most 10^18 and the divisor at most about 10^9, so the temporary fits 128 bits. Once at most two factors remain, trial division uses the original square bound. No zero is passed to ctz, and the decision remains exactly twenty prime factors with multiplicity.

Exact-source Accepted #11326999: 0.015 s / 108 KB. Saved G++ 13.2 comparison, 2026-11-20: time rank 1/113, memory rank 1/113.

### Measured gains

Shared [rating criteria](../../RATING_CRITERIA.md): ordinary top 10 OR top 15%, ties share a rank and the percent cutoff rounds up. With 1–10 EXACT-compiler rivals, reference 1/2/3 plus 15% and a minimum timer tick REPLACES ranks. Our memory<1024 KB waives memory; otherwise both metrics must pass. Exclude our author and foreign times below 0.015 s BEFORE cohort selection; floor our own faster times. There is no separate first-place goal, top 30% alternative,30%-improvement rule or ID cutoff. All three optimized rows qualify and are unstarred; teaching bases are preserved even if slower. Historical pairs elsewhere remain individual measurements, not a repeatable-speedup claim.

## Language notes

Current cached coverage: optimized C++ time 1/113 passes; base time 20/113 fails even though its memory rank is 3/113. Java optimized time 1/78 passes with 468 KB, memory waived; base time 11/78 meets top 15% but memory 24/78 fails, so it is teaching only. PyPy optimized time 8/28 passes top 10 with 928 KB, memory waived, and has NO star; simple CPython time 22/28 fails. Both exact Python interpreter cohorts have more than 10 rivals, so ordinary current-family ranking applies. Go has 4 EXACT rivals: THIRD#9103113 at 0.046 s/984 KB gives caps 0.062 s/1131.60 KB. Its single simple/fast file 0.046 s/1120 KB passes BOTH. Rust has 1 EXACT rival:#10752730 at 0.328 s/260 KB gives cap 0.37720 s; the single 0.031 s/232 KB file passes TIME ONLY. The Rust and Go bases already cover their fast roles without duplicated files.

C++ uses ctz only for positive n, unsigned 128-bit product bounds and a 6 k±1 wheel; before each bound multiplication the partial product≤10^18 and divisor≤10^9, so the temporary≤10^27 fits 128 bits. Java enough divides before multiplying, keeping its product≤n≤10^18. Math.sqrt supplies only a candidate: root*root==n is checked exactly and a missed square falls back to the correct wheel. Python uses exact isqrt and arbitrary integers; os.write emits the answer before os._exit(0). Generic early exits reject extra factors, not just insufficient ones. The previous 315488 Java factor checks and 100000 product comparisons are historical validation counts, not fresh executions in this review. The following paired run belongs to C++, not Rust:

Exact-source Accepted #11326999: 0.015 s / 108 KB; retained simple version: 0.031 s / 116 KB. Both time values are compared with the 0.015 s timer floor.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2102_number_theory.cpp](2102_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.031 s | 116 KB | 11304072 |
| [2102_number_theory.go](2102_number_theory.go) | Go 1.14 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.046 s | 1120 KB | 11294722 |
| [2102_number_theory.java](2102_number_theory.java) | Java 1.8 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(I) space | AC | 0.125 s | 1592 KB | 11304073 |
| [2102_number_theory.py](2102_number_theory.py) | Python 3.12 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(I) space | AC | 0.453 s | 388 KB | 11304074 |
| [2102_number_theory.rs](2102_number_theory.rs) | Rust 1.75 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(I) space | AC | 0.031 s | 232 KB | 11294726 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2102_number_theory_optimized.java](2102_number_theory_optimized.java) | Java 1.8 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.109 s | 468 KB | 11327435 |
| [2102_number_theory_optimized.py](2102_number_theory_optimized.py) | PyPy 3.10 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(I) space | AC | 0.125 s | 928 KB | 11327440 |
| [2102_number_theory_optimized.cpp](2102_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.015 s | 108 KB | 11326999 |
