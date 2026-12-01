# 1910. The Strongest Consecutive Triple

[Timus 1910](https://acm.timus.ru/problem.aspx?space=1&num=1910) · difficulty 34 · implementation

Original problem by Denis Dublennykh, from NEERC 2012, Eastern subregional contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

Given a sequence of positive values, find the three consecutive elements
with the largest sum. Report that sum and the 1-based position of the
middle element. The maximizing triple is guaranteed to be unique.
Limits: 1 second and 64 MB.

## Input

First the integer n, 3≤n≤1000, then n integers aᵢ with 1≤aᵢ≤10⁶.
Whitespace and line breaks are interchangeable separators.

## Output

Print the maximum sum followed by the 1-based middle position.

## Checking

Exactly two textual integer tokens in sum/position order; whitespace is flexible. The repository token comparator does not normalize leading zeros, plus signs or decimal spellings.

## Examples

```
7
3 8 2 9 10 7 1
```

```
26 5
```

## Solution

Try every section from the second to the next to last as the middle of
the three: add it to its two neighbours and keep the largest sum with
its number. The statement promises that the best triple is unique, so a
strict comparison is enough. `O(n)`; a sum is at most 3·10⁶ and fits a
32-bit integer.

Pitfalls:

- the answer is the number of the middle section, counted from 1;
- with n = 3 there is only one triple.

## Optimized solutions

`1910_implementation_optimized.java`. Java keeps the same rolling triple maximum. Retain only the two preceding values, add each new value, and update the best sum and the one-based middle index on a strict improvement. The stated unique maximum makes this sufficient. Every sum is at most 3000000 and fits int. Fixed byte input and raw numeric output avoid Scanner, concatenated strings and general integer formatting; the input sequence is never stored. Time O(N), auxiliary space O(1).

Exact-source Java 1.8 Accepted #11327450: 0.078 s / 356 KB. Saved 2026-11-20 compiler-cohort comparison: time 1/532, memory 2/532. Below 1024 KB strict admission uses time only: top ten or top 15%, with ties sharing a rank and percentile cutoff rounded up. This Java source is unstarred because it passes the shared time-only criterion; there is no separate first-place target. The previously documented optimized run #11303787 was 0.125 s / 380 KB; that is a separate historical pair, not this source's current measurement. The Java teaching source remains unchanged.

- `1910_implementation_optimized.java`: 0.078 s / 356 KB; retained teaching base `1910_implementation.java`: 0.156 s / 2372 KB.

The optimized C++ solution does not store the sections: it reads them
one by one with `scanf` and keeps only the two before the current one,
which is all a triple needs: 128 KB instead of 192 KB, with the same
time.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1910_implementation_optimized.rs`. The C entry calls the solver directly and flushes Rust output before returning; the archived ordinary-entry implementation remains available.

Accepted #11328940 (Rust 1.75 x64): **0.015 s / 136 KB**. Archived comparison: `1910_implementation.rs` (Rust 1.75 x64) — 0.031 s / 236 KB (#11303334).

## Language notes

The five simple sources store the whole n-value sequence. C++ uses O(n) space; Go and Java use O(n+B), where B is the longest numeric token/scanner buffer. Basic Python retains split input and an integer list, and basic Rust retains a String and a parsed vector: their total space is O(L+n), with L input bytes. All take O(L+n) time, including parsing, and O(n) time for scanning triples. A strict improvement updates the best; the promised unique maximum avoids any tie ambiguity. At n=3 the only middle index is 2, and the maximum sum 3000000 fits every used integer type.

Optimized C++/Java retain only two previous values and have O(1) total working space with fixed input/output buffers. Java reads 1024-byte blocks and converts across block boundaries; its two-number answer fits its fixed output and ten-digit scratch buffers. Optimized Rust also rolls two values, but read_to_end retains all L input bytes, so total space is O(L), not O(1). Its C entry calls the same solver and explicitly flushes Rust output before returning. The 64-byte numeric output holds the sum and middle index. Optimized Python's map converts lazily but read().split() still materializes the complete token list, so its total storage is O(L+n), not constant. Its input is read from descriptor 0; no exit shortcut is used. These variants all have O(L+n) time.

The simple Go reader now scans text and uses strconv.Atoi explicitly in decimal; integer fmt.Fscan would infer octal from a leading zero. The array/triple scan and substantive comment are retained. Table #11303324 is the historical Accepted pair, not a measurement of the revision: final bytes need fresh Accepted. The other eight sources and every compiler/ID/time/memory pair are unchanged. Six archived source bindings are downloaded Accepted sources; the Java/PyPy/Rust alternatives have exact receipts.

The own example has consecutive sums 13,19,21,26,18, so output is 26 and middle position 5. Independent tests use prefix sums to evaluate every length-three interval, separately checking uniqueness and the position. Both native and actual PyPy programs are tested.

Use the [shared criteria](../../RATING_CRITERIA.md), top ten or top 15%, except 1–10 exact-compiler peers require the selected-reference comparison with judge-tick allowance. Exclude foreign sub-0.015 s results first. Own memory strictly below 1024 KB means time only; no 30% or separate language-first-place waiver. In the complete saved cohorts, C++ has 391 current rivals after excluding 606 sub-0.015 entries, both time ranks 1/392 pass. Java has 531: optimized 1/532 time with 356 KB passes; simple time345/532 and memory261/532 fail but remain a teaching version. Python has 149 current entries (118 CPython 3.12,31 PyPy 3.10): base time1/150 passes, PyPy alternative time145/150 fails both top10 and top15% (cutoff23). Its 240 KB memory rank1 is irrelevant to time-only admission, so its existing star remains. Measured .140s/240KB versus base .062s/452KB is a memory/time tradeoff, not a speedup.

Go has seven exact Go1.14 rivals: selected THIRD #10948526 at .015s/1200KB gives .031s and 1380KB limits. Historical .015s/1108KB passes both, pending fresh evidence for revised bytes. Rust has two exact1.75 rivals: selected SECOND #10632945 at .015s/240KB gives .031s time limit; base .031s/236KB and optimized .015s/136KB pass time only. Descriptive small-cohort ranks do not replace reference tests. Saved positions are not live-ranking claims.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1910_implementation.cpp](1910_implementation.cpp) | G++ 13.2 x64 | implementation | O(L+n) time; O(n) space | AC | 0.015 s | 192 KB | 11303319 |
| [1910_implementation.go](1910_implementation.go) | Go 1.14 x64 | implementation | O(L+n) time; O(n+B) space | AC | 0.031 s | 1084 KB | 11333015 |
| [1910_implementation.java](1910_implementation.java) | Java 1.8 | implementation | O(L+n) time; O(n+B) space | AC | 0.156 s | 2372 KB | 11303327 |
| [1910_implementation.py](1910_implementation.py) | Python 3.12 x64 | implementation | O(L+n) time; O(L+n) space | AC | 0.062 s | 452 KB | 11303331 |
| [1910_implementation.rs](1910_implementation.rs) | Rust 1.75 x64 | implementation | O(L+n) time; O(L+n) space | AC | 0.031 s | 236 KB | 11303334 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1910_implementation_optimized.cpp](1910_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(L+n) time; O(1) space | AC | 0.015 s | 128 KB | 11303648 |
| [1910_implementation_optimized.java](1910_implementation_optimized.java) | Java 1.8 | implementation | O(L+n) time; O(1) space | AC | 0.078 s | 356 KB | 11327450 |
| [1910_implementation_optimized.py](1910_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(L+n) time; O(L+n) space | AC | 0.140 s | 240 KB | 11324269 |
| [1910_implementation_optimized.rs](1910_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(L+n) time; O(L) space | AC | 0.015 s | 136 KB | 11328940 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
