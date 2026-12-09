# 1740. Travel-time bounds from fixed-length intervals

[Timus 1740](https://acm.timus.ru/problem.aspx?space=1&num=1740) · difficulty 138 · math

Original problem by Sergey Pupyrev (prepared by Daniil Ayzenshteyn), from the XIV Open USU Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 1.0 second. Memory limit: 64 MB.

A route has length l kilometres. Travel time may vary within it, but every interval of length k kilometres takes exactly h hours. Determine the lower and upper bounds on the total time for the route.

## Input

Integers l, k and h (1 ≤ k ≤ l ≤ 1000, 1 ≤ h ≤ 1000).

## Output

The shortest and the longest time, with an error of at most 10⁻⁵.

## Checking

Repository tests compare numeric tokens with |actual-reference| <= 1e-5·max(1,|reference|), reject nonfinite values, and compare nonnumeric tokens exactly.

## Examples

### Example 1

Input:

```
17 6 4
```

Output:

```
8.00000000 12.00000000
```

## Solution

Let t(x) be the time to reach position x, with t(0)=0. The interval condition gives t(x+k)=t(x)+h. Write l=n*k+r, where 0<=r<k; then t(l)=n*h+t(r). Since elapsed time is nondecreasing, 0<=t(r)<=h. When r>0, the time distribution within each repeated k-kilometre period can make the first r kilometres take arbitrarily little or almost all of that period time. Thus the bounds are n*h and (n+1)*h. For r=0 both bounds equal n*h. The calculation uses O(1) bounded arithmetic.

Our example has 17=2·6+5. The two full periods contribute 8 hours and the five-kilometre remainder can approach either 0 or 4 hours, giving bounds 8 and 12.

The quantity bounded by 0 and h is the remainder time t(r), not the periodic deviation f(x)=t(x)−xh/k. For example, use a period of two kilometres with times per kilometre 1/4 then 3/4 hour, repeated forever: every two-kilometre interval takes one hour, but f(1)=1/4−1/2=−1/4. The algorithm was already correct; seven explanatory source comments have been corrected without changing any computation. Products stay at most 10^6 and fit 32-bit integers; arithmetic uses O(1) operations/state. Simple Rust and optimized Python read the physical input I into memory, and simple Python reads one whole line, giving O(I) peak input storage; the Java optimized reader uses a fixed 1024-byte refill buffer and Rust optimized uses C input plus a fixed 20-digit writer. Integer tokens and eight-decimal tokens represent the same exact extrema.

Pitfalls:

- when k divides l, both bounds coincide;
- integer output and eight-place decimal output represent the same values.

## Optimized solutions

optimized Java implementation. Keep l=qk+r and the exact integer bounds qh and (q+[r>0])h. Parse the three integers through a bounded 1024-byte buffer instead of Scanner/character decoding. Output appends eight literal decimal zeros, avoiding floating conversion while preserving the required numeric values. O(1) arithmetic and auxiliary space; the teaching implementation remains.

Optimized Java reads through a 1024-byte refill buffer instead of the basic java.util.Scanner; it does not replace StreamTokenizer. Its numerical output and refill logic are unchanged by the explanatory-comment correction. The current source already has its own verified Accepted in the table, so earlier Java measurements do not certify or override a different source revision.

- optimized Java implementation: 0.093 s / 368 KB; retained teaching base basic Java implementation: 0.14 s / 1792 KB; time change -33.6%; memory change -79.5%.

The optimized C++ solution reads the three numbers with `scanf` instead
of `std::cin`, so the program does not carry the `iostream` machinery at
all; the computation and the output are the same:
optimized C++ implementation.

### Measured gains

The current table contains verified exact-source Accepted for every retained solution. Historical paired measurements are not a separate improvement-percentage admission rule and do not establish portable acceleration. In particular, comparing CPython and PyPy cannot isolate the effect of interpreter teardown. The earlier comment-only revisions have already been submitted and accepted; all meaningful teaching versions remain.

Optimized Python keeps l=q*k+r and computes the exact integer bounds q*h and (q+[r!=0])*h. It uses divmod and outputs the integer tokens directly instead of formatting eight decimal places; numeric judging accepts the equal values. Products are at most 10^6, giving O(1) bounded arithmetic and state. The standalone program explicitly flushes stdout before os._exit(0). Skipping normal teardown changes neither the formula nor its asymptotic complexity, and runtime effects depend on the interpreter. This accepted optional PyPy implementation remains distinct from the qualifying readable CPython base.

Compared with basic Python implementation: time 0.078 s → 0.125 s; memory 384 KB → 188 KB.

Optimized Rust uses the same integer quotient and remainder formulas. It keeps i64 arithmetic and writes integer results through the C runtime, avoiding f64 conversion, decoded input String storage and Rust floating-point formatting. Both bounds are exact integers within the stated range. Its current source has verified Accepted, and the readable Rust implementation is preserved.

Compared with basic Rust implementation: time 0.046 s → 0.015 s; memory 252 KB → 48 KB.

## Language notes

Apply the shared [criteria](../../RATING_CRITERIA.md) to every family: top 10 OR top 15% in relevant metrics; our memory below 1024 KB means time alone. Exact-compiler cohorts of 1–10 rivals use the sparse-reference override, with the larger of the relative and one-tick time limits. Exclude foreign times below 0.015 s. No first-place-only or 30%-improvement admission rule applies.

For the archived source measurements, C++ has 68 current rivals and both versions pass time at 1/69. Go has one exact Go 1.14 rival,  (0.031 s/1024 KB), with limits 0.046 s/1177.60 KB: the archived 0.031 s/1092 KB passes both. Java has 89 current rivals: base time 57/90 and memory 67/90 fail; compact 368 KB passes time alone at 4/90. CPython/PyPy has 28 current rivals, enough for ordinary ranks: base CPython 384 KB passes time 3/29, compact PyPy 188 KB fails time 22/29 despite memory 1/29, so its existing star remains.

Rust has no eligible foreign results even after same-language fallback, so no numerical rank is claimed. The private ledger already applies a current statement/candidate/C++-reference approval to the compact Rust source, preserving its original model-assisted review and individual manual revalidation provenance. This qualitative approval supplies Rust coverage; it does not invent a numerical first place. Current candidate and reference bytes have their own Accepted. No source submission or approval renewal is pending for these bindings.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1740_math.cpp](1740_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.001 s | 388 KB | 11333873 |
| [1740_math.go](1740_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1068 KB | 11333033 |
| [1740_math.java](1740_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1760 KB | 11333875 |
| [1740_math.py](1740_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 336 KB | 11334373 |
| [1740_math.rs](1740_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 252 KB | 11333948 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1740_math_optimized.cpp](1740_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.001 s | 124 KB | 11333874 |
| [1740_math_optimized.java](1740_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 376 KB | 11333876 |
| [1740_math_optimized.py](1740_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 188 KB | 11324913 |
| [1740_math_optimized.rs](1740_math_optimized.rs) \* | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 48 KB | 11325145 |

\* The optional PyPy implementation misses the recorded time target. Rust numerical ranking is unknown; its family coverage is supplied by the applied source-bound qualitative approval, not by a measured rank.