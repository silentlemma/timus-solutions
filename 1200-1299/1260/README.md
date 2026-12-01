# 1260. The fussy photographer

[Timus 1260](https://acm.timus.ru/problem.aspx?space=1&num=1260) · difficulty 112 · dp

Original problem by Alexander Ipatov, from the Open Team Programming Contest for Schoolchildren of the Sverdlovsk Region, October 11, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

N students aged 1, 2, …, N years (1 ≤ N ≤ 55) sit in a row. The one
aged 1 sits at the left end, and the ages of any two neighbours differ by
at most 2. How many such rows are there?

Time limit: 1 second. Memory limit: 64 MB.

## Input

N.

## Output

The number of rows.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
4
```

Output:

```
4
```

## Solution

Let a(k) be the number of rows for the ages 1..k. Look at who sits
second:

- age 2: the rest is a row of 2..k starting with 2, the same problem
  shifted by one, a(k − 1) ways;
- age 3, then age 2: the next must be 4, and the rest is a row of 4..k
  starting with 4, a(k − 3) ways;
- age 3, but 2 later: the neighbours of 2 can only be 1, 3 and 4, and 1
  and 3 are already taken next to each other, so 2 sits at the right end
  next to 4. This forces the zigzag 1, 3, 5, … up the odd ages and back
  down the even ones to 4, 2: exactly one row.

So a(k) = a(k − 1) + a(k − 3) + 1, with a(1) = a(2) = 1 and a(3) = 2.
Running the rule backwards gives a(0) = 0 and a(−1) = −1, which lets the
loop start from k = 1 with no special cases. a(55) = 1 388 937 263
still fits in 32 bits, but C++, Go, Java and Rust use 64-bit integers,
and Python uses its arbitrary-precision integers. `O(N)`.

Pitfalls:

- the third case is easy to miss: for N = 5 it is the row 1, 3, 5, 4, 2
  (test 05);
- N = 1 and N = 2 both have a single row (tests 02, 03).

The recurrence was compared with listing all permutations for N up to
10.

## Optimized solutions

`1260_dp_optimized.java`. Java retains the same recurrence and three long counters: starting from (-1,0,1), each step replaces them by (old,current,current+older+1). For N from 1 to 55 it needs at most 54 steps, O(N) time and O(1) auxiliary space. Fixed 1024-byte input/output buffers and a 20-digit scratch buffer replace per-character stream input and general number formatting. Every allowed N was checked against an independent array recurrence; small permutation enumeration also checks the counting interpretation.

Exact-source Java 1.8 Accepted #11327453 remains 0.093 s / 340 KB. The saved 2026-11-20 cohort recorded time 9/96 and memory 4/96. Below 1024 KB only time is required; the shared top-ten/top-15% rule admits this run without any separate first-place asterisk. Earlier #11304342 was the separate historical pair 0.109 s / 320 KB. Compared with the selected teaching pair 0.093 s / 1568 KB, time is unchanged and memory is lower. These receipts and all teaching sources are preserved.

- `1260_dp_optimized.java`: 0.093 s / 340 KB; retained teaching base `1260_dp.java`: 0.093 s / 1568 KB.

`1260_dp_optimized.py` is reused byte for byte. Selected exact-source CPython 3.12 Accepted #11327021 is 0.078 s / 564 KB; the saved 2026-11-20 cohort recorded time 6/44, memory 26/44. Time alone is required below 1024 KB, and the run qualifies without a separate language target. Against base CPython #11284128, 0.109 s / 404 KB, observed time decreases 28.4% while memory increases 39.6%. Earlier identical-source PyPy 3.10 #11324915 is a different pair, 0.125 s / 200 KB, not the selected row; its lower memory cannot be assigned to the CPython run.

`1260_dp_optimized.py` keeps the same recurrence and rolling state (-1,0,1), not an eliminated DP table. Read the whole byte input and run the loop at module scope, then print, flush stdout and call os._exit(0). This skips interpreter shutdown without changing the answer or asymptotic arithmetic. There are three counters: O(1) bounded-word algorithmic state for N≤55, plus input storage O(I); no claim that a slot count means constant bits for unbounded N. Measured source/runtime pairs do not isolate which code change caused a gain. The simple source remains available.

Historical base CPython / optimized PyPy comparison (different interpreters): Compared with `1260_dp.py`: time 0.109 s → 0.125 s; memory 404 KB → 200 KB.

`1260_dp_optimized.rs`. Keep a(k)=a(k-1)+a(k-3)+1 and the same rolling initial state (-1,0,1). Three accumulators replace no additional table: each iteration simultaneously advances all three old values. Time O(N), three bounded integer slots. With N<=55 the counts fit signed 64 bits; a conservative bound a(N)<2^N suffices. Keep i64 accumulators and emit the final number directly; no decoded input or Rust output formatting is retained. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

Compared with `1260_dp.rs`: time 0.015 s → 0.031 s; memory 232 KB → 56 KB.

### Measured gains

The paired Accepted measurements above are observations, not a universal claim that every selected fast run improves at least 30%. In particular the selected Python improvement is 28.4% in time with increased memory; the older PyPy memory-saving pair belongs to another interpreter/run. Admission uses the shared rating criteria, not a separate 30%-gain exception. Preserve meaningful simple versions and all historical pairs.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1260_dp_optimized.go`. Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a reused output buffer. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

Accepted #11328530 (Go 1.14 x64): **0.031 s / 936 KB**. Archived comparison: `1260_dp.go` (Go 1.14 x64) — 0.046 s / 1076 KB (#11284124).

## Language notes

Current source-bound cached audit: C++ and fast Java/CPython qualify by ordinary time ranking; simple Java and simple CPython miss their required metrics but remain teaching files. Both Go sources qualify by the sparse exact-compiler reference (base 1076 KB requires both metrics; fast 936 KB only time). Both Rust pairs qualify by ordinary time ranking. The shared [rating criteria](../../RATING_CRITERIA.md) apply equally to all families: ordinary top ten or top 15%, the prescribed sparse first/second/third reference with 15% or a judge tick, and time only below 1024 KB. There is no independent first-place target or admission from a 30% improvement/empty sample. Historical 18 November PyPy ranks 37/44 time and 1/44 memory concern the older 0.125 s / 200 KB run only; they do not describe the selected CPython pair.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1260_dp.cpp](1260_dp.cpp) | G++ 13.2 x64 | dp | O(N) | AC | 0.015 s | 128 KB | 11284122 |
| [1260_dp.go](1260_dp.go) | Go 1.14 x64 | dp | O(N) | AC | 0.046 s | 1076 KB | 11284124 |
| [1260_dp.java](1260_dp.java) | Java 1.8 | dp | O(N) | AC | 0.093 s | 1568 KB | 11284130 |
| [1260_dp.py](1260_dp.py) | Python 3.12 x64 | dp | O(N) | AC | 0.109 s | 404 KB | 11284128 |
| [1260_dp.rs](1260_dp.rs) | Rust 1.75 x64 | dp | O(N) | AC | 0.015 s | 232 KB | 11284131 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1260_dp_optimized.java](1260_dp_optimized.java) | Java 1.8 | dp | O(N) time; O(1) auxiliary space | AC | 0.093 s | 340 KB | 11327453 |
| [1260_dp_optimized.py](1260_dp_optimized.py) | Python 3.12 x64 | dp | O(N) | AC | 0.078 s | 564 KB | 11327021 |
| [1260_dp_optimized.rs](1260_dp_optimized.rs) | Rust 1.75 x64 | dp | O(N) | AC | 0.031 s | 56 KB | 11325091 |
| [1260_dp_optimized.go](1260_dp_optimized.go) | Go 1.14 x64 | dp | O(N) | AC | 0.031 s | 932 KB | 11330999 |

The Go formatter/structure pass also found four unnamed 64-bit conversion widths in `1260_dp_optimized.go`. They now share `conversionBits=64`; removing the declaration and restoring those literals reproduces the exact prior source. Algorithm, values and existing comments are unchanged. Historical Accepted #11328530, 0.031 s / 936 KB, remains paired in the table; this revised hash awaits fresh exact-source Accepted.
