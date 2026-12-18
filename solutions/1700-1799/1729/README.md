# 1729. Dead Man's Chest

[Timus 1729](https://acm.timus.ru/problem.aspx?space=1&num=1729) · difficulty 630 · geometry

Original problem by Fedor Fominykh (prepared by Denis Dublennykh), from the Ural Regional Team Programming Contest 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 0.5 seconds. Memory limit: 64 MB.

Jack stands at the center of a round island of radius r covered with
jungle, so he sees the sea only from the shore. His boat lies off the
shore somewhere, and it is visible from the shore points within a
degrees of the shore point nearest to it. Find the shortest route
length that lets him see the boat in the worst case.

## Input

r and a (1 ≤ r ≤ 1000, 0.001 ≤ a ≤ 45), with at most three digits
after the decimal point.

## Output

The worst-case distance for the best route, with at least six digits
after the decimal point.

## Checking

The manifest uses `float:1e-6`: exactly one finite numeric token with |answer−expected|≤10⁻⁶·max(1,|expected|). Leading/trailing whitespace is ignored; extra/missing tokens, NaN and infinities fail. This local numerical comparison does not enforce a specific decimal spelling; the statement requires at least six fractional digits. All stored programs print seven, except the compact C++ program which prints nine. Do not require identical last digits across math libraries. Independent high-precision arithmetic checks the numerical formula, and a separate integer-degree partition DP checks the chord-sum minimization on its discrete grid.

## Examples

### Example 1

Input:

```
2.000 45.000
```

Output:

```
10.4852814
```

## Solution

Reaching the shore takes r. From then on, each shore point Jack visits
shows him an arc of 2 a degrees centered on it, and in the worst case
the boat is seen only at the last one. Between two shore points the
shortest way is the chord, and consecutive points may be at most 2 a
apart, while the sweep from the first to the last must cover at least
360 − 2 a so that the arcs close up around the island.

So the route is r plus chords whose angles add up to 360 − 2 a, each at
most 2 a. A chord of angle θ has length 2 r·sin(θ/2), which grows slower
than θ, so for a fixed total the sum is smallest when the pieces are as
unequal as possible: k − 1 full chords of 2 a, with k = ⌊180/a⌋, and one
short chord for the rest, 360 − 2 ka degrees, which is empty when 2 a
divides 360. `O(1)`.

Our example uses a=45°, so four shore points 90° apart suffice. Three chords each have length r√2, giving 2 (1+3√2)=10.485281374… and the displayed 10.4852814.

Pitfalls:

- ⌊180/a⌋ computed in floating point can come out one too small; the
  solutions read a exactly as thousandths of a degree. Such an error
  would happen to give the same length anyway, since the missing full
  chord comes back as a short chord of 2 a;
- for a = 0.001 the route has 179 999 chords, so the sum is a product,
  not a loop over them.

All versions evaluate a fixed number of arithmetic/trigonometric operations; even a=0.001 uses a product for 179999 full chords, not a loop. Mathematical time/state are O(1) for the bounded two-token input. With I physical bytes, parsing takes O(I); whole-input String/line readers retain O(I), streaming versions use their fixed buffers. The distance is positive and below r(1+2π)<7284, so seven-place fixed-point output is below 7.284·10¹⁰ and fits 64 bits. Constant-size output arrays comfortably fit the at-most 13 output bytes. Independent numerical tests use an 80-digit decimal sine expansion and exact integer input units; they are separate from judge timing evidence.

## Optimized solutions

The simple programs already parse the angle text into exact integer thousandths by splitting/padding its fraction. Their integer quotient/remainder avoid uncertain floating-point floor at a divisor. They parse the radius as floating point. The implementations below change input/conversion/output details, not that mathematical formula.

C++ compact uses scanf for both floats and lround(1000·a) to recover angle units, then a precomputed radians-per-unit constant and printf with nine decimals. Rust compact still reads the whole input String, but parses a as float and rounds 1000·a instead of allocating fraction substrings/padding; it computes quotient/remainder directly and prints seven decimals. Python compact likewise uses float input plus round, module-level pi/sin/radians-per-unit and divmod, removing the text-partition helper and nested chord function. On all legal a=j/1000, j = 1..45000, binary conversion error is far below half a unit; all 45000 widths are independently checked for exact recovery. Rust's native parsing version instead reads BOTH fields as exact thousandths in 256-byte blocks through the C runtime, uses a C entry point and switches Rust println to seven-place C printf. It retains no full input String.

First Java compact replaces Scanner, angle substrings and general printf with BufferedInputStream, direct decimal-to-thousandths for BOTH values, and fixed seven-place formatting using rounded long/String pieces. The newer parsing Java uses 128 input bytes directly in Main and a 40-byte numeric output array, avoiding that wrapper and temporary decimal strings. It writes the complete answer, flushes stdout/stderr and calls Runtime.halt in the standalone process. Go compact similarly parses BOTH exact scaled values across 32-byte input refills and writes seven places from 24 output bytes. Runtime shutdown and library startup changes are not a portable speed guarantee; all mathematical work remains constant.

Paired Accepted values are unchanged: C++ #11322451 (0.015 s/452 KB)→#11316978 (0.031 s/136 KB), 316 KB less but slower measured time. Rust #11321953 (0.046 s/256 KB)→#11318489 (0.031 s/256 KB), tied memory; the old prose 260 KB did not match this base's Accepted and is corrected. Native Rust #11328988 (0.015 s/84 KB) saves 172 KB against that compact 256 KB source. Python #11322454 (0.109 s/464 KB)→#11318496 (0.078 s/520 KB) uses 56 KB more. Java #11322453 (0.140 s/1800 KB)→#11322411 (0.125 s/392 KB), 1408 KB less; newer #11329243 (0.078 s/476 KB) uses 84 KB more than 392 KB. Go #11322452 (0.031 s/1088 KB)→#11322864 (0.031 s/304 KB), 784 KB less with tied time. One-tick differences alone do not prove reliable acceleration. Every pair belongs to its own accepted bytes, and all meaningful simple and compact versions remain.

## Language notes

Shared [criteria](../../RATING_CRITERIA.md) apply. C++ sources below 1024 KB compare time alone: base 1/24 passes, compact 21/24 misses top 10 and top 15%, so its existing star remains. Java 9 exact rivals select third #6581079 (0.093 s/996 KB), time limit 0.109 s; base 0.140 s/1800 KB misses both time and 1145.40 KB, first compact 0.125 s/392 KB misses time despite ordinary rank 8/10. New parsing 0.078 s/476 KB compares time alone and passes. CPython 7 exact rivals (not the 12 in the whole family) select third #10894608 (0.078 s/500 KB), limit 0.093 s; base 0.109 fails, compact 0.078 passes, both time-only. Rust 1 exact #11117202 (0.015 s/536 KB), time limit 0.031 s; base 0.046 fails, compact 0.031/native 0.015 pass, all memory below 1024. Qualifying bases/other distinct versions provide the required coverage, simple versions remain for clarity.

Go has no eligible rivals even after same-family version fallback. Its numerical ranking is unknown, while an individual source-bound qualitative approval against the unchanged exact Accepted C++ base is recorded in the private ledger and revalidated for this contract. Preserve its existing star as unknown, not measured failure. C++ compact and first Java compact stars denote known numerical failures; their passing alternatives cover those families. All table IDs/compiler/verdict/time/memory and markers are unchanged; no new submission is needed.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1729_geometry.cpp](1729_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 452 KB | 11322451 |
| [1729_geometry.go](1729_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.031 s | 1088 KB | 11322452 |
| [1729_geometry.java](1729_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.14 s | 1800 KB | 11322453 |
| [1729_geometry.py](1729_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.109 s | 464 KB | 11322454 |
| [1729_geometry.rs](1729_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.046 s | 256 KB | 11321953 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1729_geometry_optimized.cpp](1729_geometry_optimized.cpp) \* | G++ 13.2 x64 | geometry | O(1) | AC | 0.031 s | 136 KB | 11316978 |
| [1729_geometry_optimized.rs](1729_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.031 s | 256 KB | 11318489 |
| [1729_geometry_optimized.py](1729_geometry_optimized.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.078 s | 520 KB | 11318496 |
| [1729_geometry_optimized.java](1729_geometry_optimized.java) \* | Java 1.8 | geometry | O(1) | AC | 0.125 s | 392 KB | 11322411 |
| [1729_geometry_optimized.go](1729_geometry_optimized.go) \* | Go 1.14 x64 | geometry | O(1) | AC | 0.031 s | 304 KB | 11322864 |
| [1729_geometry_parsing_optimized.rs](1729_geometry_parsing_optimized.rs) | Rust 1.75 x64 | geometry, parsing | O(1) | AC | 0.015 s | 84 KB | 11328988 |
| [1729_geometry_parsing_optimized.java](1729_geometry_parsing_optimized.java) | Java 1.8 | geometry, parsing | O(1) | AC | 0.078 s | 476 KB | 11329243 |

\* Accepted. Compact C++ and first compact Java miss their numerical targets. Go has unknown numerical ranking and separate individual qualitative approval; its old marker is retained.
