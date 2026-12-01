# 1740. Deer is Better!

[Timus 1740](https://acm.timus.ru/problem.aspx?space=1&num=1740) · difficulty 138 · math

Original problem by Sergey Pupyrev (prepared by Daniil Ayzenshteyn), from the XIV Open USU Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

Time limit: 1.0 second. Memory limit: 64 MB.

The way to the polling station is l km long. The deer may run any way
they like, as long as every stretch of k km takes exactly h hours. Find
the shortest and the longest possible time for the whole way.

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

Let t(x) be the time to reach kilometre x. Every stretch of k km takes h
hours, so t(x + k) = t(x) + h: t grows by h per k km plus a part that
repeats every k km. With l = nk + r, the whole way takes nh + t(r), and
t(r) lies between t(0) = 0 and t(k) = h. The deer can spend almost no
time on the first r km of every stretch, or almost all of it, so the
answers are nh and, if r > 0, (n + 1)h. `O(1)`.

Our example has 17=2·6+5. The two full periods contribute 8 hours and the five-kilometre remainder can approach either 0 or 4 hours, giving bounds 8 and 12.

The quantity bounded by 0 and h is the remainder time t(r), not the periodic deviation f(x)=t(x)−xh/k. For example, use a period of two kilometres with times per kilometre 1/4 then 3/4 hour, repeated forever: every two-kilometre interval takes one hour, but f(1)=1/4−1/2=−1/4. The algorithm was already correct; seven explanatory source comments have been corrected without changing any computation. Products stay at most 10^6 and fit 32-bit integers; arithmetic uses O(1) operations/state. Simple Rust and optimized Python read the physical input I into memory, and simple Python reads one whole line, giving O(I) peak input storage; the Java optimized reader uses a fixed 1024-byte refill buffer and Rust optimized uses C input plus a fixed 20-digit writer. Integer tokens and eight-decimal tokens represent the same exact extrema.

Pitfalls:

- when k divides l, both bounds coincide;
- integer output and eight-place decimal output represent the same values.

## Optimized solutions

`1740_math_optimized.java`. Keep l=qk+r and the exact integer bounds qh and (q+[r>0])h. Parse the three integers through a bounded 1024-byte buffer instead of Scanner/character decoding. Output appends eight literal decimal zeros, avoiding floating conversion while preserving the required numeric values. O(1) arithmetic and auxiliary space; the teaching implementation remains.

Historical Accepted for the previous Java source bytes: #11326958, Java 1.8, 0.093 s/368 KB. The saved 2026-11-20 cohort gave time 4/90 and memory 1/90; below 1024 KB only time is relevant. The reader replaces the simple java.util.Scanner, not StreamTokenizer. Its numeric output and 1024-byte refill logic are unchanged; the corrected explanatory comment requires a fresh exact-source Accepted before these measurements can certify the new bytes.

- `1740_math_optimized.java`: 0.093 s / 368 KB; retained teaching base `1740_math.java`: 0.14 s / 1792 KB; time change -33.6%; memory change -79.5%.

The optimized C++ solution reads the three numbers with `scanf` instead
of `std::cin`, so the program does not carry the `iostream` machinery at
all; the computation and the output are the same:
[1740_math_optimized.cpp](1740_math_optimized.cpp).

### Measured gains

These are historical paired Accepted measurements, not an independent 30%-improvement admission rule or proof of portable acceleration. C++ had tied time and 72.28% lower memory. Java had the paired changes below. The Python pair uses CPython 3.12 for the base and PyPy 3.10 for the compact source: 384→188 KB but 0.078→0.125 s, so this does not isolate the effect of os._exit. The seven comment-corrected files await fresh exact-source acceptance; their table pairs remain historical and are not reassigned to the changed bytes. Simple versions remain.

- `1740_math_optimized.cpp`: time reduction +0.00%; memory reduction
  +72.28%; base: `1740_math.cpp`.

`1740_math_optimized.py`. Keep the period decomposition l=q*k+r. The shortest time is q*h and the longest is (q+[r!=0])*h. Both extrema are integers; emit integer tokens directly instead of converting them to floats and formatting eight decimals. Numeric judging accepts these equivalent values. Under the statement limits products are at most 10^6, with O(1) time and state. Reuse divmod for quotient and remainder and avoid the decimal-formatting operation. The standalone judge program explicitly flushes stdout before os._exit(0), skipping normal interpreter finalization. The historical pair shows lower memory on a different interpreter, not an isolated benchmark of the exit change. The exit change alone does not improve asymptotic complexity, and its runtime benefit is not a portable guarantee. The simple algorithm remains; its comment-corrected source awaits fresh Accepted.

Compared with `1740_math.py`: time 0.078 s → 0.125 s; memory 384 KB → 188 KB.

`1740_math_optimized.rs`. Keep the period decomposition l=q*k+r. The shortest time is q*h and the longest is (q+[r!=0])*h. Both extrema are integers; emit integer tokens directly instead of converting them to floats and formatting eight decimals. Numeric judging accepts these equivalent values. Under the statement limits products are at most 10^6, with O(1) time and state. Use i64 quotient/remainder and the manual integer writer rather than f64 values and Rust floating-point formatting. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple algorithm is retained; its comment-corrected bytes await fresh Accepted.

Compared with `1740_math.rs`: time 0.046 s → 0.015 s; memory 252 KB → 48 KB.

## Language notes

Apply the shared [criteria](../../RATING_CRITERIA.md) to every family: top 10 OR top 15% in relevant metrics; our memory below 1024 KB means time alone. Exact-compiler cohorts of 1–10 rivals use the sparse-reference override, with the larger of the relative and one-tick time limits. Exclude foreign times below 0.015 s. No first-place-only or 30%-improvement admission rule applies.

For the archived source measurements, C++ has 68 current rivals and both versions pass time at 1/69. Go has one exact Go 1.14 rival, #9211950 (0.031 s/1024 KB), with limits 0.046 s/1177.60 KB: the archived 0.031 s/1092 KB passes both. Java has 89 current rivals: base time 57/90 and memory 67/90 fail; compact 368 KB passes time alone at 4/90. CPython/PyPy has 28 current rivals, enough for ordinary ranks: base CPython 384 KB passes time 3/29, compact PyPy 188 KB fails time 22/29 despite memory 1/29, so its existing star remains.

Rust has no eligible foreign results even after same-family fallback. Its unchanged compact source still has exact Accepted #11325145 (0.015 s/48 KB), but its numerical rank is unknown. The previous private qualitative approval references C++ compact #11304455. That reference now has a corrected comment, so the old source-bound approval cannot certify the current reference bytes. Preserve the original review as historical evidence; revalidation is pending a fresh Accepted of the corrected C++ source. The Rust star stays unknown, not a measured failure. Seven changed sources are locally checked and held for the next large submission batch. Tables keep their previous IDs, compilers, verdicts and paired time/memory; no new judge result is claimed.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1740_math.cpp](1740_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.001 s | 388 KB | 11333873 |
| [1740_math.go](1740_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1068 KB | 11333033 |
| [1740_math.java](1740_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1760 KB | 11333875 |
| [1740_math.py](1740_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.093 s | 352 KB | 11333480 |
| [1740_math.rs](1740_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 252 KB | 11333948 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1740_math_optimized.cpp](1740_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.001 s | 124 KB | 11333874 |
| [1740_math_optimized.java](1740_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 376 KB | 11333876 |
| [1740_math_optimized.py](1740_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 188 KB | 11324913 |
| [1740_math_optimized.rs](1740_math_optimized.rs) \* | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 48 KB | 11325145 |

\* PyPy misses the archived time target; Rust has unknown numerical ranking and its qualitative revalidation awaits the corrected C++ reference Accepted. Existing markers are retained.
