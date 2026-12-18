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

In the own examples,`786432 = 2^18 · 3` has 19 factors and gives No;`2621440 = 2^19 · 5` and `5811307335 = 3^19 · 5` each have 20 and give Yes.

Let I be input bytes and B=2000000. A complete conservative bound is O(I+min(sqrt(n),B)+log(n)) time for every file, with bounded-integer arithmetic under n≤10^18. The log(n) term counts successful divisions. In optimized versions, while r>2 factors are missing, a surviving lower-bound test requires divisor^r≤n, hence divisor≤10^6; the first failing test exits. When r≤2, at least 18 factors were removed, so the residual≤10^18/2^18 and trial divisors≤1953125<B. Square-root primality uses divisors<1400. Thus their pruning does not remove the worst-case trial-division term. Python powers and big integers have bounded width only for this fixed domain; this is not an unbounded bit-complexity claim. Numeric auxiliary state is O(1). Simple Rust and optimized Python read the whole input, O(I) buffering; simple Python input() retains its sole line, O(I), and simple Java Scanner has conservative O(I) buffering. C++/Go and optimized Java stream with bounded storage, O(1). Canonical decimal input has at most 19 digits plus newline.

## Optimized solutions

Java optimized implementation. Remove all factors two, three and five, then test only candidates coprime to thirty, starting at seven. An eight-gap cycle generates those candidates; it is an arithmetic wheel, not an answer table. The overflow-safe minimum-product test still divides before multiplying. With at most two missing factors, a known square contributes exactly two if and only if its root is prime; nonsquares continue through wheel trial division. Math.sqrt supplies only a candidate, checked by exact long multiplication, so a missed square safely takes the general path. At least eighteen factors have then been removed: the residual is at most 10^18/2^18, root-primality divisors stay below 1400 and fallback divisors below 1953126. Input is parsed byte by byte and constant answer bytes are emitted. Readable trial-division basics remain.

Python optimized implementation. Keep the target of exactly 20 prime factors with multiplicity. Remove powers of two and three, then try divisors 6k-1 and 6k+1. While more than two factors are needed, divisor**remaining>n proves rejection. Immediately after removing twos and threes, check once whether at most two factors remain; only then use exact isqrt: a square succeeds only when two factors are needed and its root is prime. At least 18 factors have then been removed, so the residual is at most 10^18/2^18; trial division of its square root for primality is below 1400. If the initial shortcut is not taken, later factor removals stay in the wheel loop without a new isqrt check. Nonsquares keep the wheel fallback, whose divisor bound is at most 1953125 in this phase. Fixed input bounds give constant storage; no float rounding, probabilistic primality or answer table. This version is measured on PyPy 3.10, while the basic uses CPython 3.12, so the recorded speed difference includes an interpreter change. Top-level raw output precedes os._exit(0).

C++ optimized implementation. Keep exact prime-factor counting and the lower bound on the remaining product. For positive n≤10^18, ctz counts all factors two at once; divide out threes, then test only divisors 6k±1. While more than two prime factors are needed, multiply the lower bound in unsigned 128-bit arithmetic and stop as soon as it exceeds the remainder. Before that multiplication the bound is at most 10^18 and the divisor at most about 10^9, so the temporary fits 128 bits. Once at most two factors remain, trial division uses the original square bound. No zero is passed to ctz, and the decision remains exactly twenty prime factors with multiplicity.

### Measured gains

The selected pairs in the tables describe observed complete-program costs. The implementation details above explain the actual storage and algorithm differences; useful basic versions remain.

The selected C++ and Java receipts have both lower time and lower memory than their respective basics. The selected PyPy receipt has lower time but higher memory than the CPython basic. This is a whole-program comparison across interpreters; it does not isolate an algorithmic speedup, and both Python-family memories are below the numerical memory-waiver threshold.

## Language notes

Qualification follows the [shared rating criteria](../../RATING_CRITERIA.md). The retained optimized C++, Java and PyPy rows cover their families; readable Go and Rust basics already qualify without separate optimized copies. The other basic implementations remain for instruction. Memory is waived only for a candidate strictly below 1024 KB, so the retained Go candidate must meet both time and memory checks. Small-cohort comparisons use the exact compiler as specified by the shared rule.

C++ uses ctz only for positive n, unsigned 128-bit product bounds and a 6 k±1 wheel; before each bound multiplication the partial product≤10^18 and divisor≤10^9, so the temporary≤10^27 fits 128 bits. Java enough divides before multiplying, keeping its product≤n≤10^18. Math.sqrt supplies only a candidate: root*root==n is checked exactly and a missed square falls back to the correct wheel. Python uses exact isqrt and arbitrary integers; os.write emits the answer before os._exit(0). Generic early exits reject extra factors, not just insufficient ones.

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
| [2102_number_theory_optimized.java](2102_number_theory_optimized.java) | Java 1.8 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.109 s | 376 KB | 11341108 |
| [2102_number_theory_optimized.py](2102_number_theory_optimized.py) | PyPy 3.10 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(I) space | AC | 0.14 s | 908 KB | 11341126 |
| [2102_number_theory_optimized.cpp](2102_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(I + min(sqrt(n), B) + log(n)) time; O(1) space | AC | 0.015 s | 108 KB | 11326999 |
