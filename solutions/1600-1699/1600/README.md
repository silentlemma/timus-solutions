# 1600. Airport

[Timus 1600](https://acm.timus.ru/problem.aspx?space=1&num=1600) · difficulty 552 · geometry

Original problem by Vladimir Yakovlev, from the Ninth Ural State University Open Personal Contest, March 1, 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

At most 500 objects move along straight lines with constant velocity in three dimensions. Initially every pair is farther apart than d. Find the earliest nonnegative time at which some pair is at distance at most d. Touching the boundary counts; if several pairs reach it simultaneously, report any one of them.

The critical distance satisfies 0.1 ≤ d ≤ 10000. Each initial coordinate has absolute value at most 10000, and each object's speed (the Euclidean norm of its velocity) is at most 100. The statement gives no bound on the number of decimal digits.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains n and d. The next n lines each contain x, y, z, vx, vy, vz: the initial position followed by the velocity components. Objects are numbered 1 through n in input order. Values can be fractional; a component bound alone does not replace the bound on the speed norm.

## Output

Print `OK` if no pair ever reaches the critical distance. Otherwise print `ALARM!`, then the earliest time rounded to three decimal places and two distinct object numbers. Either order of the pair is valid.

## Checking

The local checker splits on whitespace and requires exactly `OK` for a no-alarm fixture. Otherwise it requires four tokens: `ALARM!`, a finite nonnegative decimal time, and two distinct indices in 1..n. Absolute error against the stored earliest time must be at most 0.0011. It also reconstructs the selected pair from the original decimals as exact rational numbers and proves that its first entry lies within proposed time ±0.0011, by evaluating its quadratic before/at/after the closest approach; no floating square root is used. Another simultaneous pair and either index order are allowed. The stored earliest-time fixture remains trusted; the checker does not independently enumerate all pairs. Huge-time and almost-tangent fixtures have analytically established answers.

## Examples

### Example 1

Input:

```
2 2
0 0 0 1 0 0
10 0 0 -1 0 0
```

Output:

```
ALARM!
4.000 1 2
```

The separation starts at 10 and decreases by 2 per second, so it first reaches 2 after 4 seconds. The former published example is retained as test 14.

## Solution

For a pair, write a=v·v, b=p·v, c=p·p−d² for relative position p and velocity v. Initially c>0. The boundary equation is a t²+2 b t+c=0. If b≥0, the initially safe pair cannot approach; if Δ=b²−ac<0, it misses. Otherwise a>0 and the smaller root is its first entry. A zero discriminant is a valid tangency. Every first alarm belongs to one pair, so enumerating the n(n−1)/2 pairs (at most 124750) and selecting the smallest entry is sufficient.

The teaching C++, Java and Rust normalize decimals to a common integer scale; Go reads exact rationals and clears denominators, and Python uses `Fraction` before the same integer reduction. No sign decision rounds input decimals. All teaching implementations remain as separate files. Their final comparison and formatting have been corrected along with the optimized files; previous normalized floating ratios could not preserve milliseconds at time 9·10^40.

Times are now kept as exact quadratic coefficients, not floating values. To compare a first root r with a rational q, use the vertex −b/a: at or after the vertex r≤q; before it, the sign of a q²+2 b q+c is the sign of r−q. For two roots, first check whether the right root lies after the left vertex. Otherwise eliminate its quadratic term in the left polynomial, leaving a linear expression in the right root; its sign is one more rational comparison. This also recognizes equal roots without choosing a pair through a floating tie.

Only the winning root is rounded. Python, Go and Java compute floor(sqrt(Δ·scale²)) exactly and an integer quotient for floor(scale·r); one rational comparison corrects the possible one-unit overestimate. Java 8 uses Newton integer square root. C++ and Rust instead bracket the scaled root by integer doubling and binary search. With scale=2000, `(floor(2000r)+1)//2` gives milliseconds rounded half up. Formatting splits the integer milliseconds into seconds and three decimal digits, with no conversion to float and no Python decimal digit-cap dependency. A sweep deadline uses an exact integer upper bound too.

The additional regressions are important: test 15 misses d=1 by exactly 10^-40; 16 contains a legal 163-character zero-padded token; 17 has time 9·10^40; 18 has two huge entry times one second apart and requires pair 1,3; 19 has time 9·10^200; 20 is a true hit only 10^-70 inside tangency. Tiny relative speed gives no general upper bound on time.

Complexity separates pair count from precision. Let I be input size, B the maximum normalized operand/output precision, P the parsing/scaling cost, A(B) an upper bound on exact arithmetic per pair (including root comparisons), and R(B) the final integer rounding cost. The bound is O(P+n² A(B)+R(B)); only fixed-size pair operations justify O(n²). Custom limb multiplication is quadratic in limb count; rational reduction, library integers and division also depend on precision. C++/Rust rounding uses O(B) exact polynomial evaluations, so R(B)=O(B M(B)) for multiplication cost M(B); the other languages use integer sqrt/division. Exact object arrays occupy O(nB), pair/winning-root temporaries O(B), and retained raw input adds O(I); no version stores every pair. The x-sorted Python version sorts n objects and uses O(n) peak suffix slices, but retains a quadratic worst-case pair count.

Test 21 reproduces a further underflow trap: speed 5 e-160 produces a floating discriminant of −5 e-324 for a true intersection. Floating error budgets therefore include a positive 1 e-280 floor. With input magnitudes bounded by 10000 and speed by 100, this is conservatively above propagated subnormal rounding errors; tiny/uncertain cases go to exact arithmetic instead of being rejected with a zero error allowance.

## Optimized solutions

- C++ keeps buffered input and the certified cent-grid path. Other decimals now also receive conservative floating-point miss tests, with an explicit underflow allowance. An outward-rounded upper bound on the best exact entry rejects pairs still outside and approaching at that deadline. Only certified misses are discarded; every remaining root is verified, compared and finally rounded with full integer limbs. If the bound cannot be represented safely, that pruning is skipped.
- `1600_geometry_optimized.py` stores scaled exact integers, sorts by x with original indices, rejects pairs unable to close along x, and stops scans using `floor(best_time)+1` computed exactly. Both original-index reporting and the conservative deadline remain valid at enormous times.
- `1600_bruteforce_geometry.py` parses exact decimal coefficients once, normalizes them to a common integer scale and enumerates all pairs. It does not use the x-sorted sweep of the other Python file. An exact polynomial test at an upper bound on the best entry avoids root comparisons that cannot improve the answer. Ordinary decimal exponents occupy one byte each; an auxiliary dictionary preserves unrestricted larger exponents. The flat input is released while objects are grouped, avoiding simultaneous full matrices. Roots and rounding remain exact, with O(nB+W) storage for operand precision B and longest input line W. Standard output and standard error are flushed before os._exit(0).
- Java retains buffered tokenization and both double/`BigDecimal` objects, unlike the teaching `Scanner`/global `BigInteger` matrix. Error bounds reject clear misses; every surviving pair becomes an exact integer quadratic by clearing decimal scales. Nonzero velocities that underflow to zero are not treated as identically equal velocities.
- Go retains floating objects and original decimal strings, unlike its rational/global-integer teaching version. Conservative filters reject clear misses; surviving pairs use exact rational coefficients, cleared denominators, exact root comparison and integer sqrt rounding. Equal original velocity tokens permit a cheap safe rejection. Its buffered tokenizer grows dynamically.
- `1600_geometry_math_optimized.rs` checks its bounded i128 path before allocating global limb arrays. Conservative floating miss/deadline filters now precede both exact paths; ambiguous and underflow cases retain exact arithmetic. The i128 deadline test is used only within its proved coefficient/time bounds. Remaining candidates are widened for exact root ordering and final rounding. The earlier distinct Rust version remains available.

Every table row is now tied to an Accepted receipt for the exact current source. Earlier measurements from preceding revisions are historical comparisons and are not transferred to the corrected code. Five teaching versions and seven distinct optimized alternatives remain.

## Language notes

All versions retain exact root ordering and integer rounding. The renewed C++ and Rust files use floating values only to reject certified misses, while the renewed brute-force Python uses scaled integers throughout. Maintaining a conservative deadline is included in the per-pair exact-arithmetic cost A(B); it does not change the stated precision-dependent bound. Teaching implementations and the separate x-sorted Python alternative are preserved. Paired measurements and actual compiler versions appear in the tables; the shared rating policy ignores memory only below 1024 KB.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1600_geometry.cpp](1600_geometry.cpp) | G++ 13.2 x64 | geometry | O(P + n² A(B) + R(B)) | AC | 0.343 s | 600 KB | 11333884 |
| [1600_geometry.go](1600_geometry.go) | Go 1.14 x64 | geometry | O(P + n² A(B) + R(B)) | AC | 0.109 s | 2772 KB | 11333414 |
| [1600_geometry.java](1600_geometry.java) | Java 1.8 | geometry | O(P + n² A(B) + R(B)) | AC | 0.234 s | 7016 KB | 11333934 |
| [1600_geometry.py](1600_geometry.py) | Python 3.12 x64 | geometry | O(P + n² A(B) + R(B)) | AC | 0.171 s | 1652 KB | 11333881 |
| [1600_geometry.rs](1600_geometry.rs) | Rust 1.75 x64 | geometry | O(P + n² A(B) + R(B)) | AC | 0.234 s | 616 KB | 11333960 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1600_geometry_optimized.py](1600_geometry_optimized.py) | Python 3.12 x64 | geometry | O(P + n² A(B) + R(B)) | AC | 0.093 s | 1260 KB | 11333882 |
| [1600_bruteforce_geometry.py](1600_bruteforce_geometry.py) | Python 3.12 x64 | bruteforce, geometry | O(P + n² A(B) + R(B)) | AC | 0.171 s | 1336 KB | 11334241 |
| [1600_geometry_optimized.java](1600_geometry_optimized.java) | Java 1.8 | geometry | O(P + n² A(B) + R(B)) | AC | 0.109 s | 2844 KB | 11333937 |
| [1600_geometry_optimized.go](1600_geometry_optimized.go) | Go 1.14 x64 | geometry | O(P + n² A(B) + R(B)) | AC | 0.031 s | 4276 KB | 11333423 |
| [1600_geometry_optimized.cpp](1600_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(P + n² A(B) + R(B)) | AC | 0.015 s | 500 KB | 11334112 |
| [1600_geometry_optimized.rs](1600_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(P + n² A(B) + R(B)) | AC | 0.031 s | 544 KB | 11333962 |
| [1600_geometry_math_optimized.rs](1600_geometry_math_optimized.rs) | Rust 1.75 x64 | geometry, math | O(P + n² A(B) + R(B)) | AC | 0.015 s | 460 KB | 11334362 |
