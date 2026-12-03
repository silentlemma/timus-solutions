# 2066. The smallest value of three numbers

[Timus 2066](https://acm.timus.ru/problem.aspx?space=1&num=2066) · difficulty 28 · bruteforce

Original problem by Kirill Borozdin, from the Ural Regional Team Programming Contest 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current Accepted receipts.** These revised files now have their own source-matched Accepted: `2066_math.py` — #11334957, 0.125 s / 212 KB; `2066_math.rs` — #11334939, 0.031 s / 156 KB. The tables use the time and memory from each single listed submission. Comparisons and rank observations labelled historical below refer to earlier receipts and do not override the current tables. Readable basic versions remain.

**Current rating check (saved cohorts).** Covered language families: cpp, go, java, python, rust. Memory below 1024 KB is ignored; at or above 1024 KB both time and memory are checked. Basic teaching versions are retained regardless of speed when another source covers the language.

## Task

Three non-negative integers may be written in any order with one of the
signs +, − or × between each two neighbours; multiplication goes first,
and there are no brackets or unary minus. Find the smallest value such
an expression can have. The limits are 1 second and 64 MB.

## Input

The numbers a ≤ b ≤ c, 0 ≤ a, each on its own line, c ≤ 100.

## Output

The smallest value.

## Checking

Outputs are compared token by token.

## Examples

### Example 1

Input:

```
2
4
7
```

Output:

```
-26
```

## Solution

There are at most 6 orders and 9 pairs of signs, so the programs try up to
54 expressions. Evaluate x op₁ y op₂ z with the usual precedence: if
only the second sign is ×, compute y × z first; otherwise go from left
to right.

The search always ends with the same shape: the smallest number minus
the larger of b + c and b × c, that is a − max(b + c, b × c). Subtracting
as much as possible from the smallest number is clearly best, and b + c
beats b × c only when one of them is 0 or 1. Checking all 176 851
inputs confirms the formula, but the plain search needs no argument.

In the own example,2-4*7=-26, whereas 2-4-7=-9; the product candidate is smaller.

## Optimized solutions

The optimized Java solution parses the numbers byte by byte from
`System.in` instead of using `Scanner`: 0.093 s instead of 0.140 s and
400 KB instead of 1584 KB.

`2066_math.py`. Replace enumeration of permutations and operator pairs by two expressions. For sorted nonnegative a<=b<=c, the minimum among additive expressions is a-b-c. If a product is subtracted, put the two larger operands in it to get a-b*c; positive products and other mixed placements cannot improve both candidates. Return their minimum. The math filename distinguishes this argument from the preserved brute-force teaching version. Time and storage O(1). The standalone judge program explicitly flushes stdout before os._exit(0), skipping normal interpreter finalization. Its own Accepted measures the memory gain. The exit change alone does not improve asymptotic complexity, and its runtime benefit is not a portable guarantee. The simple version remains unchanged.

**Historical measurements.** Compared with `2066_bruteforce.py`: time 0.078 s → 0.14 s; memory 532 KB → 208 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`2066_math.rs`. Unlike simple Rust, this file does not enumerate six orders and nine operator pairs: it returns min(a-b-c,a-b*c) using the guaranteed sorted nonnegative input. With no product, subtracting both larger values is minimal. A subtracted product is minimized by a-b*c, because replacing the first operand a by b increases the result by (b-a)(1+c), and similarly for c. A nonnegative product minus one operand is at least -c, while a-b-c<=-c; expressions with only nonnegative terms cannot improve either candidate. Thus the two expressions cover every operator placement. Input still uses read_to_end and retains all I bytes; borrowed token slices are converted directly from decimal digits, replacing the simple String/token parsing and numeric Vec. Output formats its one signed answer into a 64-byte stack buffer and uses locked write_all rather than generic println. With #![no_main], the C entry invokes the solver, explicitly flushes Rust stdout and returns 0. Arithmetic is O(1); reading and retaining arbitrary input text take O(I), although canonical three-number input is bounded. The paired .046 s/224 KB and .031 s/152 KB receipts remain separate. A one-tick change does not isolate the effects of the formula, I/O or entry point and is not a causal speedup proof.

**Historical measurements.** Accepted #11328943 (Rust 1.75 x64): **0.031 s / 152 KB**. Archived comparison: `2066_bruteforce.rs` (Rust 1.75 x64) — 0.046 s / 224 KB (#11303808).

## Language notes

The 18 November 2026 comparison is historical, without submission-ID/date cutoff. Current decisions follow the shared [rating criteria](../../RATING_CRITERIA.md): top ten OR top 15% for every required metric and every family. Below 1024 KB compare time alone; at 1024 KB or more compare both. With 1–10 exact-compiler rivals, use reference min(3,count) instead of ranks, allowing 15% and at least one displayed tick for time; take the greater time cap, not their sum. Exclude FOREIGN times below 0.015 s before choosing cohorts; floor only OUR time at 0.015 s. Prefer current compilers, otherwise record same-language historical fallback. Separate first-place and 30%-improvement admission are obsolete. Historical paired measurements are retained.

**Historical measurements.** `2066_math.py`: time place 330/341, memory place 3/341 in this comparable sample.

**Historical measurements.** previous saved coverage: C++176 KB passes time 1/636; Go 1080 KB passes TOP TEN with time 5/17 and memory 10/17, not top 15%. Java optimized 400 KB passes time 7/849 while its teaching base fails. Basic CPython 532 KB passes time 5/341; PyPy math 208 KB fails time 330/341, so its existing star remains despite memory 3/341. Four EXACT Rust 1.75 rivals select THIRD #11187906 (.031 s/472 KB), effective time limit.046 s (one-tick cap exceeds relative.03565). Both Rust versions are below 1024 KB and pass that time-only override; their ordinary 4/5 and 3/5 ranks are not alternative admission routes. Reuse suitable bases without duplicate files and preserve all simple versions.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2066_bruteforce.cpp](2066_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(1) | AC | 0.015 s | 176 KB | 11303806 |
| [2066_bruteforce.go](2066_bruteforce.go) | Go 1.14 x64 | bruteforce | O(1) | AC | 0.031 s | 1080 KB | 11294375 |
| [2066_bruteforce.java](2066_bruteforce.java) | Java 1.8 | bruteforce | O(1) | AC | 0.140 s | 1584 KB | 11303807 |
| [2066_bruteforce.py](2066_bruteforce.py) | Python 3.12 x64 | bruteforce | O(1) | AC | 0.078 s | 532 KB | 11294380 |
| [2066_bruteforce.rs](2066_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(1) | AC | 0.046 s | 224 KB | 11303808 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2066_bruteforce_optimized.java](2066_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(1) | AC | 0.093 s | 400 KB | 11303798 |
| [2066_math.py](2066_math.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 212 KB | 11334957 |
| [2066_math.rs](2066_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 156 KB | 11334939 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
