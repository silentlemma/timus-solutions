# 1113. The least fuel for a one-way trip with fuel depots

[Timus 1113](https://acm.timus.ru/problem.aspx?space=1&num=1113) · difficulty 265 · math

Original problem from the Bulgarian National Olympiad in Informatics, Day 2.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A vehicle must cross `N` km of desert, burning one litre per kilometre.
It carries at most `M` litres, with `M < N ≤ 5M` and `N < 32000`. The
start has unlimited fuel, and the vehicle may leave any amount of fuel at
any point on the way and pick it up later. Find the least total amount
of fuel, in litres, needed to reach the target, rounded up to an integer.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

`N M` on one line.

N and M are positive integers.

## Output

The least amount of fuel, rounded up.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
372 200
```

Output:

```
1160
```

## Solution

Work backwards from the destination. The final M kilometres consume one full load. Before that, two outbound trips and one return trip across M/3 consume M litres from the initial 2M, leaving M at the next depot. In general k outbound and k−1 return trips consume one load over M/(2k−1), delivering k−1 of the original k loads. As long as more than (k−1)M litres must cross a cut, capacity requires at least k outward crossings and k−1 returns. The shuttle attains this bound by caching fuel after each outward trip and reserving enough to return except on the last trip.

Let S₀ = 0 and Sⱼ = M · Σ(i=1..j) 1/(2i−1). Choose the least k with Sₖ ≥ N. The initial partial stage costs (2k−1)(N−Sₖ₋₁) litres. Including the remaining stages gives Fₖ = (k−1)M + (2k−1)(N−Sₖ₋₁). Since S₃₀₉₁/M < 5 ≤ S₃₀₉₂/M, k ≤ 3092.

Basic Python finds k using exact fractions. Basic C++, Go, Java and Rust locate the crossing with binary64. Until the first crossing the sum is below N, and adding one term keeps it below 64000. Even charging 2⁻³⁷ absolute error per division or addition gives less than 10⁻⁷ over 6184 operations. By exact summation S₃₀₉₂/M exceeds 5 by more than 0.00004. Successive thresholds are at least 1/6183 apart, so a disputed Sⱼ can only switch stages j and j+1. Their fuel values are jM plus (2j−1)(N−Sⱼ) or (2j+1)(N−Sⱼ). Both corrections have the same sign and magnitude below one, hence the same ceiling. For the selected stage, exact comparisons against the rational sum correct its estimated fractional floor before subtraction.

Let B be the maximum big-integer length in machine words. Native
teaching C++/Go/Java/Rust explicitly update their rational numerator
and denominator using bounded word factors/divisors, giving O(kB)
time and O(B) live arithmetic storage. Python instead uses Fraction;
its large numerator/denominator operations are not single-word work.
Here each added term has denominator at most 6183, so Fraction
cross-cancellation gcds keep a bounded operand. The final ceiling
divides two multiword integers, but its quotient is at most 3092*M
<2^27, one CPython 30-bit limb, so long division is O(B). Thus this
CPython implementation also has the stated O(kB) upper bound, for
these reasons rather than a universal one-word-operand assertion.

Pitfalls:

- For N = 59 and M = 35, S₄ = 176/3. Sequential double addition rounds this distance slightly down. Subtraction makes the fuel slightly larger than 143, so a naive ceiling can give 144.
- the stretches shrink only like the odd harmonic series, so `N = 5M`
  needs 3092 of them, not at most 3000 ([test 08](tests/08.in): `5 1`);
  the exact fraction grows to thousands of digits, so counting only
  iterations understates the arithmetic cost.

An independent check can binary-search the smallest integer fuel amount F reaching N. For q = ⌊F/M⌋ complete loads, the reachable distance is M · Σ(i=1..q) 1/(2i−1) + (F−qM)/(2q+1). Compare exact fractions to include equality.

## Optimized solutions

Round each distance term down at scale D = 20000000. Through stage 3092 the loss is below 3092/D < 1/6185, at most the length of one further stage even for M = 1. The first crossing of N in the rounded sums therefore occurs at k or k+1. Since Fⱼ₊₁ − Fⱼ = 2(N−Sⱼ), the maximum is at k. Take the larger ceiling for the selected stage and its predecessor. In each Fⱼ subtract the integer parts exactly. For j = 1 the empty sum is exact. For j ≥ 2 the scaled sum of j−1 fractional remainders is less than j−1 units above the sum of their floors. If the interval leaves the floor ambiguous, compute it using exact fractions. Subtracting that floor from the integral part gives the exact ceiling.

Here k is the number of fuel stages. Exact-arithmetic steps are not constant-cost bit operations: the rare rational fallback depends on numerator and denominator lengths.

## Language notes

In the recorded runs the optimized versions compared with their basic counterparts as follows.

- C++, Rust — lower memory at the same time.
- Go, Java, Python — lower time and memory.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1113_math.cpp](1113_math.cpp) | G++ 13.2 x64 | math | O(kB), k ≤ 3092 | AC | 0.015 s | 604 KB | 11342456 |
| [1113_math.go](1113_math.go) | Go 1.14 x64 | math | O(kB), k ≤ 3092 | AC | 0.031 s | 3324 KB | 11342460 |
| [1113_math.java](1113_math.java) | Java 1.8 | math | O(kB), k ≤ 3092 | AC | 0.171 s | 6308 KB | 11342465 |
| [1113_math.py](1113_math.py) | Python 3.12 x64 | math | O(kB), k ≤ 3092 | AC | 0.156 s | 956 KB | 11342468 |
| [1113_math.rs](1113_math.rs) | Rust 1.75 x64 | math | O(kB), k ≤ 3092 | AC | 0.015 s | 508 KB | 11342471 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1113_math_optimized.cpp](1113_math_optimized.cpp) | G++ 13.2 x64 | math | O(k) exact-arithmetic steps | AC | 0.015 s | 168 KB | 11309282 |
| [1113_math_optimized.go](1113_math_optimized.go) | Go 1.14 x64 | math | O(k) exact-arithmetic steps | AC | 0.015 s | 1044 KB | 11309284 |
| [1113_math_optimized.java](1113_math_optimized.java) | Java 1.8 | math | O(k) exact-arithmetic steps | AC | 0.078 s | 368 KB | 11309283 |
| [1113_math_optimized.py](1113_math_optimized.py) | Python 3.12 x64 | math | O(k) exact-arithmetic steps | AC | 0.062 s | 480 KB | 11309281 |
| [1113_math_optimized.rs](1113_math_optimized.rs) | Rust 1.75 x64 | math | O(k) exact-arithmetic steps | AC | 0.015 s | 224 KB | 11309285 |
