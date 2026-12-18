# 2091. Two courses that split the programs most evenly

[Timus 2091](https://acm.timus.ru/problem.aspx?space=1&num=2091) · difficulty 271 · bitmask, bruteforce

Original problem by Dmitry Ivankov, from the Open Ural FU Personal Contest 2014.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

An n × m table says which of m courses each of n programs includes.
Choose two different courses A and B; they split the programs into four
groups: with both, with A only, with B only, with neither. Make the
largest group as small as possible and output its size and the two
courses. Any optimal pair is accepted. The limits are 1 second and
64 MB.

## Input

n and m, 4 ≤ n, m ≤ 100, then the n rows of m zeros and ones.

## Output

On the first line print the minimum possible largest-group size. On the second print two DISTINCT course numbers A and B, both in 1..m, using the original 1-based column numbering. Any optimal pair and either order are allowed.

## Checking

The local checker reads three whitespace-separated digit-only integer tokens: the claimed size and two distinct indices in 1..m. It compares the size with the FIRST token of the expected output, then scans the input rows to verify that this pair really attains that size. It does not independently search for the optimum: the expected value is a trusted premise. Any optimal pair, either order and arbitrary separating whitespace are accepted; signs, extra tokens, invalid indices or a pair giving another size are rejected. The check counts below are retained historical reports for the named files, not fresh evidence for every current source revision.

- `2091_bitmask.cpp` (G++ 13.2 x64): 13 repository cases.

- `2091_bitmask.go` (Go 1.14 x64): 13 repository cases.

- `2091_bitmask.java` (Java 1.8): 13 repository cases.

- `2091_bitmask.py` (Python 3.12 x64): 13 repository cases.

- `2091_bitmask.rs` (Rust 1.75 x64): 13 repository cases.

## Examples

### Example 1

Input:

```
9 5
0 0 0 0 0
0 0 0 0 0
0 0 0 0 0
0 0 0 0 1
0 0 0 0 1
0 1 0 0 0
0 1 0 0 0
0 1 0 0 1
0 1 0 0 1
```

Output:

```
3
2 5
```

## Solution

There are fewer than 5000 pairs of courses, and the groups of a pair are
counted in one pass over the programs, with the group number
2·[A] + [B]. Trying every pair costs O(m² n), half a million steps.

In the own example courses 2 and 5 give both={8,9}, only 2={6,7}, only 5={4,5}, neither={1,2,3}. The largest group has 3 programs, attaining ceil(9/4), so the pair is optimal. Other columns are constant; repeated rows still count as different programs.

Let I be the number of input bytes and use the stated n,m ≤100 bounds. Every simple file stores all nm memberships: time O(I+nm²), space O(nm), plus O(I) retained input in Python/Rust. Fast native versions process each membership once, then at most 4950 pairs with two 64-bit intersections/popcounts: time O(I+nm+m²). Python masks have at most 100 bits, so the same bounded-domain time applies. Fast C++/Go/old Java keep O(m) numerical state and fixed I/O buffers; Python/Rust also retain O(I) input. The newer Java additionally allocates O(n) bucket heads, hence O(m+n) working space, not just O(m). Its sorted per-column bound ceil(max(c,n−c)/2) is safe because each side of that column is split into at most two groups; stable ascending order makes every break exclude only pairs unable to improve the current best.

## Optimized solutions

`2091_bitmask_optimized.java`. Keep two long masks per column for N≤100 and exact four-group popcounts. A column with c ones gives every pair containing it the lower bound ceil(max(c,N−c)/2). Stable bucket ordering of these bounds allows a monotone break when the bound cannot beat the current best. The global ceil(N/4) optimum exit and original column IDs remain exact. O(NM+M²) worst-case time, O(M+N) machine words; pruning improves work without promising a smaller worst-case bound.

Exact-source Java 1.8 Accepted #11327755: 0.078 s / 468 KB. Saved 2026-11-20 compiler-cohort ranks, time then memory: 1/43; 1/43. Strict admission uses time only below 1024 KB: top ten or top 15%, ties share rank and percentage cutoff rounds up. Both metrics rank first; no asterisk. The preserved previous variant has its own paired receipt #11308008 (Java 1.8): 0.125 s / 400 KB; do not mix measurements or runtimes. All teaching sources remain unchanged.

- `2091_bitmask_optimized.java`: 0.078 s / 468 KB; retained teaching base `2091_bruteforce.java` (Java 1.8): 0.125 s / 5664 KB.

Keep the direct pair-and-program enumeration. Fast bitmask sources encode program membership once per course. For a pair with course counts ca,cb and intersection count t, the four groups have sizes t,ca-t,cb-t,N-ca-cb+t. Intersection plus population count therefore replaces scanning all N programs for each pair. Test distinct course pairs and minimize the largest group; ceil(N/4) is a universal lower bound, so reaching it permits a proven early exit. Duplicate program rows remain separate bits: their multiplicity must not be lost. For N<=100 native sources use two64-bit words per course; Python uses arbitrary-precision integers. Membership masks use O(M ceil(N/W)) words; the newer Java adds O(N) bucket heads. Python/Rust also retain O(I) input bytes, O(NM) for canonical spacing. Time is O(NM+M² ceil(N/W)), with at most two native words under the actual bound. The checker accepts any pair attaining the optimum.

- `2091_bitmask.cpp`: 0.015 s / 112 KB; base `2091_bruteforce.cpp`: 0.015 s / 228 KB; relative change: time -0.0%, memory -50.9%.
- `2091_bitmask.go`: 0.015 s / 304 KB; base `2091_bruteforce.go`: 0.031 s / 1200 KB; relative change: time -51.6%, memory -74.7%.
- `2091_bitmask.java`: 0.125 s / 400 KB; base `2091_bruteforce.java`: 0.125 s / 5664 KB; relative change: time -0.0%, memory -92.9%.
- `2091_bitmask.py`: 0.078 s / 592 KB; base `2091_bruteforce.py`: 0.125 s / 676 KB; relative change: time -37.6%, memory -12.4%.
- `2091_bitmask.rs`: 0.015 s / 220 KB; base `2091_bruteforce.rs`: 0.015 s / 464 KB; relative change: time -0.0%, memory -52.6%.

## Language notes

Shared [rating criteria](../../RATING_CRITERIA.md) now apply to ALL five families: top 10 or top 15% for ordinary cohorts; 1–10 exact-version foreign submissions instead use the designated first/second/third reference, 15% time/memory allowance and one-tick minimum time tolerance. Our memory below 1024 KB means time only; at/above 1024 KB both metrics matter. Exclude our author and foreign times below 0.015 s before cohort selection; floor our own smaller times for comparison. There is NO submission-ID cutoff or 1000-row memory cap. Missing rivals mean unknown numerical evidence and require a separately bound explicit algorithm review, not formal numerical coverage. Current saved snapshots establish: C++ fast/base time 1/57 (fast memory 1/57,base 4/57), both time-only pass; Go has 3 EXACT rivals, third #10231443 at 0.046 s/1624 KB gives caps 0.062 s/1867.60 KB, so base 0.031 s/1200 KB passes BOTH and fast 0.015 s/304 KB passes time only; Java newer #11327755 time 1/43 passes, old #11308008 time 28/43 is a KNOWN miss despite 400 KB and keeps its star. Java teaching base 0.125 s/5664 KB is retained for correctness. Python has 10 EXACT CPython rivals, third #11186416 at 0.140 s/832 KB gives time cap 0.1610 s; base 0.125 s/676 KB and fast 0.078 s/592 KB both pass time only. Rust has 1 EXACT rival #11251278 at 0.031 s/320 KB, time cap 0.046 s; both 0.015 s versions pass time only. Python/PyPy are different exact interpreters for this override.

HISTORICAL profile only, 1–2 November 2026: the next two paragraphs and five bullets preserve the OLD first-place/ID-cutoff/memory-cap filters and their measured ranks. They do NOT determine current admission, current compiler cohorts, current covering filenames or stars. Current Java coverage is provided by `2091_bitmask_optimized.java`, not the older marked file. Paired table measurements remain bound to their individual Accepted source receipts; memory reduction and a one-tick difference are not proof of reproducible runtime speedup.

Saved snapshots: 1–2 November 2026. C++ targets the top 15% or the first 10 places in both time and memory; other families target first place in both. Ties share a place. Empty competitor samples establish formal coverage only.

Use the saved current-compiler profile, exclude our own author and sub-0.015 s legacy rows; non-C++ also requires submission ID ≥10770000. C++ memory comparisons use the first 1000 qualifying rows. Treat measured times below 0.015 s as 0.015 s. The ID cutoff is a fixed comparison rule, not a precise calendar filter.

- C++: preferred teaching base `2091_bruteforce.cpp`; covering source `2091_bitmask.cpp`; time/memory places 1/1, other-author entries 56/56.

- Go: preferred teaching base `2091_bruteforce.go`; covering source `2091_bitmask.go`; time/memory places 1/1, other-author entries 1/1.

- Java: preferred teaching base `2091_bruteforce.java`; covering source `2091_bitmask.java`; time/memory places 2/1, other-author entries 3/3.

- Python/PyPy: preferred teaching base `2091_bruteforce.py`; covering source `2091_bitmask.py`; time/memory places 1/1, other-author entries 12/12.

- Rust: preferred teaching base `2091_bruteforce.rs`; covering source `2091_bitmask.rs`; time/memory places 1/1, other-author entries 1/1.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2091_bruteforce.cpp](2091_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(I+nm²) time; O(nm) space | AC | 0.015 s | 228 KB | 11308118 |
| [2091_bruteforce.go](2091_bruteforce.go) | Go 1.14 x64 | bruteforce | O(I+nm²) time; O(nm) space | AC | 0.031 s | 1200 KB | 11294643 |
| [2091_bruteforce.java](2091_bruteforce.java) | Java 1.8 | bruteforce | O(I+nm²) time; O(nm) space | AC | 0.125 s | 5664 KB | 11308125 |
| [2091_bruteforce.py](2091_bruteforce.py) | Python 3.12 x64 | bruteforce | O(I+nm²) time; O(I+nm) space | AC | 0.125 s | 676 KB | 11308827 |
| [2091_bruteforce.rs](2091_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(I+nm²) time; O(I+nm) space | AC | 0.015 s | 464 KB | 11308829 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2091_bitmask.cpp](2091_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(I+nm+m²) time; O(m) words for n≤100 | AC | 0.015 s | 112 KB | 11308002 |
| [2091_bitmask.go](2091_bitmask.go) | Go 1.14 x64 | bitmask | O(I+nm+m²) time; O(m) words for n≤100 | AC | 0.015 s | 304 KB | 11309740 |
| [2091_bitmask.java](2091_bitmask.java) \* | Java 1.8 | bitmask | O(I+nm+m²) time; O(m) words for n≤100 | AC | 0.125 s | 400 KB | 11308008 |
| [2091_bitmask_optimized.java](2091_bitmask_optimized.java) | Java 1.8 | bitmask | O(I+nm+m²) time; O(m+n) space | AC | 0.078 s | 468 KB | 11327755 |
| [2091_bitmask.py](2091_bitmask.py) | Python 3.12 x64 | bitmask | O(I+nm+m²) time; O(I+m) space for n≤100 | AC | 0.078 s | 592 KB | 11308000 |
| [2091_bitmask.rs](2091_bitmask.rs) | Rust 1.75 x64 | bitmask | O(I+nm+m²) time; O(I+m) space for n≤100 | AC | 0.015 s | 220 KB | 11308009 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
