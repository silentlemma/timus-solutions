# 1904. Reversing Absolute Folds

[Timus 1904](https://acm.timus.ru/problem.aspx?space=1&num=1904) · difficulty 478 · math, sorting

Original problem by Alexander Ipatov, from Ural Championship 2012.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

For a real input x, apply k operations in order: replace the current
value y by |y−aᵢ|. Describe every x whose final value is at most 1.
Return the set as sorted, nonintersecting closed intervals with integer
endpoints. The original x can be negative. Limits: 1 second and 64 MB.

## Input

First k, with 1 ≤ k ≤ 10. Then k integer references a₁,…,aₖ in forward
processing order, with −1000 ≤ aᵢ ≤ 1000.

## Output

Print the number of intervals and then one pair l ≤ r per line, in
increasing order. A single point is allowed; print 0 for an empty set.
Include boundary points whose final value equals 1.

## Checking

Tests use `tokens` and compare the sorted connected components exactly.
Overlapping or touching intervals are merged into a single closed component.

## Examples

```
4
-2 6 2 1
```

```
2
-12 -4
0 8
```

## Solution

Work backward from the accepted final range [0,1]. Suppose a desired
output interval of one operation is [l,r]. Absolute values cannot be
negative, so discard the interval if r < 0; otherwise clip l to max(l,0).
The full preimage under `z = |y−a|` is

`[a−r, a−l] ∪ [a+l, a+r]`.

Apply this to every current interval, sort the resulting intervals and
merge all intersections, including shared endpoints. Repeat for
aₖ,aₖ₋₁,…,a₁. Each intermediate variable is the output of an absolute
value, so clipping the desired output at each inversion is necessary.
After the last inversion, retain negative original inputs; do not clip
the final answer to nonnegative values.

The invariant is that the current union contains exactly the values
that pass through the already reversed suffix of operations successfully.
The two reflected branches are precisely all solutions of one absolute
value constraint. Intersecting its output with [0,∞) removes impossible
values, while sorting and merging preserve the union. Induction through
all operations gives exactly the required original inputs.

All initial endpoints and reference values are integers. Reflection,
translation, clipping at zero and union preserve integer endpoints.
Every accepted original reading satisfies `|x| ≤ 1 + Σ|aᵢ| ≤ 10001`,
so ordinary signed 32-bit integers suffice.

At most twice as many intervals arise at a step. With at most `2^k`
candidates and sorting at each level, time is `O(k·2^k)` and auxiliary
space is `O(2^k)`. Here k ≤ 10. An empty union remains empty.

In the own example, reverse 1 to obtain [0,2], then 2 to obtain [0,4], and 6 to obtain [2,10]. Reversing −2 finally gives [−12,−4] and [0,8]. Touching branches merge; negative original inputs remain valid.

## Optimized solutions

The C++/Rust alternatives remove sorting from interval reversal. Clip desired intervals to nonnegative outputs first. The negative preimages [a−r,a−l] become increasing when traversing the old list backwards, and all end at or left of a. Positive preimages [a+l,a+r] increase in forward order and start at or right of a. Concatenate these two traversals and merge overlaps/touching endpoints as they are emitted. This preserves exactly the old union, including isolated points and negative original inputs. The first reversal of [0,1] is one interval; each later step at most doubles the count, so k≤10 needs at most512 intervals. Endpoints lie within±10001 and fit int16. Two fixed512-entry buffers use4096 bytes of endpoint fields. Time O(2^k), space O(2^k). All simple sorting versions remain; Java/Python reuse their qualifying bases; Go uses its distinct accepted I/O revision.

The accepted Rust 1.75 x64 run takes 0.031 s versus 0.015 s for the base and uses 52 KB versus 260 KB.

The existing Java/Python bases cover the fast set without identical copies. Go uses the distinct [1904_math_sorting_optimized.go](1904_math_sorting_optimized.go): its 1020 KB is below the strict 1024 KB exception, so only time is tested. The historical 1252 KB simple Go run fails its sparse-cohort memory limit; that teaching version is retained. Rust has no eligible numerical peers. Its readable source has an individual qualitative algorithm review; the compact source keeps its existing uncertainty marker, not a measured numerical-failure claim.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1904_math_sorting_optimized.go`. Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a reused output buffer. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

Accepted #11328607 (Go 1.14 x64): **0.031 s / 1020 KB**. Archived comparison: `1904_math_sorting.go` (Go 1.14 x64) — 0.031 s / 1252 KB (#11291260).

## Language notes

All five simple sources invert the same closed real intervals, sort by both endpoints, clip impossible negative outputs before each inverse, and merge when next.left ≤ previous.right. Keep isolated points and negative ORIGINAL inputs. Java modifies only a newly generated merged interval. The compact C++/Rust sources emit already ordered negative branches in reverse old-list order, then positive branches in forward order. Their boundary at a is safe because every negative branch ends at or left of a and every positive branch starts at or right of a. Empty unions remain empty.

The first inversion of [0,1] merges its two touching branches into one interval. Each later inversion doubles the count at most, so k≤10 needs at most 512 components. Every intermediate endpoint has absolute value ≤1+Σ|aᵢ|≤10001 and fits i16; two 512-entry arrays contain 4096 bytes of endpoint fields, not a claim about process memory. Sorting all levels costs O(k·2^k) in total; ordered traversal costs O(2^k). Both need O(2^k+k) state. Include O(L) input time for L bytes. Python/basic Rust and optimized Go retain full input, adding O(L) space; simple Go's decimal token string needs O(B) for longest token B. C++/Java stream input; Java also holds O(I) output for I≤512 components. Compact C++ uses 8192-byte input and Rust uses C getchar/putchar with scalar digit state. Signed decimal references, touching endpoints and final negative x are preserved.

The simple Go input now reads text tokens and strconv.Atoi in decimal, preserving the interval algorithm. Its historical Accepted #11291260 and metrics remain in the table, but the revised bytes require a fresh Accepted. Other seven judged sources are unchanged. The C++ compact evidence #11315316 matches after line-ending normalization, not a byte-exact receipt; Java, compact Go and compact Rust have exact receipts, and the remaining archived bases have verified Accepted-archive bindings.

Under the [shared policy](../../RATING_CRITERIA.md), use top ten or top 15%, except 1–10 exact-compiler rivals use the selected reference and judge-tick allowance. First exclude foreign sub-0.015 s results; own memory strictly below 1024 KB means time only. There is no 30% improvement or language-first-place waiver. Saved C++ has 29 current rivals (eight foreign sub-0.015 s excluded), both times 1/30 and time-only passes. Java has 11, time/memory 10/12, both pass top ten. Python has three exact CPython 3.12 rivals among five current family entries: selected THIRD #11167386 at 0.093 s / 1004 KB gives time limit 0.109 s; own 0.093 s / 540 KB passes time only. Go has ONE exact #10802773 at 0.031 s / 1024 KB; time limit 0.046 s and, when relevant, memory 1177.60 KB. Historical base 0.031 s / 1252 KB fails memory, while optimized 0.031 s / 1020 KB passes time only. Descriptive 1/2 ranks do not replace that test. Rust has no peer even across old compilers: qualitative review of the unchanged sorting algorithm is separate from numerical ranking and does not invent a rank. These are saved cohorts, not live positions.

Independent tests propagate piecewise-affine branches forwards on the original x-domain and then filter the final value ≤1. A separate integer-point/half-cell forward evaluation checks the real intervals, including isolated points. This avoids using the C++ inverse algorithm as the sole oracle. Negative references can eliminate the answer: [0,−2] is empty, while [2,−1] accepts only x=2.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1904_math_sorting.cpp](1904_math_sorting.cpp) | G++ 13.2 x64 | math, sorting | O(L+k 2^k) time; O(2^k+k) space | AC | 0.015 s | 436 KB | 11291258 |
| [1904_math_sorting.go](1904_math_sorting.go) | Go 1.14 x64 | math, sorting | O(L+k 2^k) time; O(B+2^k+k) space | AC | 0.031 s | 1164 KB | 11333379 |
| [1904_math_sorting.java](1904_math_sorting.java) | Java 1.8 | math, sorting | O(L+k 2^k) time; O(2^k+k) space | AC | 0.156 s | 2724 KB | 11328321 |
| [1904_math_sorting.py](1904_math_sorting.py) | Python 3.12 x64 | math, sorting | O(L+k 2^k) time; O(L+2^k+k) space | AC | 0.093 s | 540 KB | 11291263 |
| [1904_math_sorting.rs](1904_math_sorting.rs) | Rust 1.75 x64 | math, sorting | O(L+k 2^k) time; O(L+2^k+k) space | AC | 0.015 s | 260 KB | 11291269 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1904_math.cpp](1904_math.cpp) | G++ 13.2 x64 | math | O(L+2^k) time; O(2^k+k) space | AC | 0.015 s | 76 KB | 11315316 |
| [1904_math.rs](1904_math.rs) \* | Rust 1.75 x64 | math | O(L+2^k) time; O(2^k+k) space | AC | 0.031 s | 52 KB | 11315317 |
| [1904_math_sorting_optimized.go](1904_math_sorting_optimized.go) | Go 1.14 x64 | math, sorting | O(L+k 2^k) time; O(L+2^k+k) space | AC | 0.031 s | 1020 KB | 11328607 |

\* Accepted. No eligible Rust peer exists, so a numerical rank is unknown. The private auditor separately records an individual qualitative approval for the readable Rust source; this compact-source marker is retained without asserting a measured failure.
