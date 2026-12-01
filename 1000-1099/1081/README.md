# 1081. The K-th binary string without two adjacent ones

[Timus 1081](https://acm.timus.ru/problem.aspx?space=1&num=1081) · difficulty 271 · dp

Original problem by Emil Kelevedzhiev, from the Informatics Tournament of the Winter Mathematical Festival, Varna 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Consider all strings of length `N` (`0 < N < 44`) made of 0 and 1 with no
two adjacent ones, sorted lexicographically. Print the `K`-th of them
(`0 < K < 10^9`), or `-1` if there are fewer than `K`.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

`N` and `K`.

## Output

The string, or `-1`.

## Checking

Repository judging compares output token by token; extra whitespace is ignored.
The binary word must still contain exactly N characters, including leading zeros,
or be the token -1 for an out-of-range rank.

Compare the N-character binary word, or -1 for an out-of-range rank. The new exact Python source passed 15 repository fixtures under PyPy 3.10. Also 239 exhaustive short binary-string/rank checks. Other retained native variants keep their own saved target-runtime checks and exact Accepted receipts. Compare output according to the problem checker, not by choosing one historical formatting.

## Examples

### Example 1

Input:

```
3 1
```

Output:

```
000
```

## Solution

Let `count[r]` be the number of valid strings of length `r`: a string
starts either with 0 and any valid rest, or with `10` and any valid rest,
so `count[r] = count[r − 1] + count[r − 2]` with `count[0] = 1` and
`count[1] = 2`, the Fibonacci numbers.

Build the answer from the left. If the previous character is 1, this one
must be 0. Otherwise the strings with 0 here come first in the order, and
there are `count[rest]` of them, where `rest` is the number of positions
after this one (the 0 does not restrict the next character). If
`K ≤ count[rest]`, write 0; otherwise subtract `count[rest]` from `K` and
write 1. If `K > count[N]` from the start, print `-1`. `O(N)`.

Teaching versions use O(N) count words and O(N) answer characters.
Compact Java uses O(1) count words but still stores its O(N) char answer.
Compact Python uses O(1) count variables and an O(N)-bit packed answer
plus its formatted string; this is not O(1) total bit storage. Rust
optimized uses a fixed 44-cell count array and emits bits directly.
All are iterative; input/output buffers are counted separately. Counts
fit signed 32 bits at N<=43, though teaching native versions use wider
counts and Python integers are unbounded.

Pitfalls:

- count[43] = 1 134 903 170 exceeds every allowed K, so N=43 always
  has an answer. The largest count fits signed 32 bits; wider teaching
  integer types are preserved.
- after a 1 the next character is forced and `K` is not changed;
- the strings are counted from `K = 1`, the all-zero string.

The answers were checked against the sorted list of all valid strings for
`N ≤ 20`, and for longer strings by computing the rank of the answer back
from a memoised count.

## Optimized solutions

`1081_dp_optimized.py`. Replace the count list with two adjacent Fibonacci
counts and reverse the recurrence while unranking a zero-based residual
rank. Test the zero-prefix block before subtracting it for a one; the
next count forces a zero after a one. Pack emitted bits into an integer
and format exactly N positions, including leading zeros. Binary input
and flushed os._exit are additional runtime changes. Rejection of an
out-of-range rank is retained, but storage and control flow differ from
the readable table/list version. O(N) bounded-word arithmetic steps.

Exact-source CPython 3.12 Accepted #11327009: 0.078 s / 660 KB. Comparison saved 2026-11-20 on the current language-family compiler cohort: time rank 3/31, memory rank 21/31. Below 1024 KB, strict admission uses time only.

- `1081_dp_optimized.py`: 0.078 s / 660 KB; retained teaching base `1081_dp.py` (Python 3.12 x64): 0.093 s / 476 KB; time change -16.1%; memory change +38.7%.

`1081_dp_optimized.rs`. Retain Fibonacci counts and lexicographic unranking of binary strings without adjacent ones. With n<=43 all counts fit u32, so replace the growing u64 vector by a fixed 44-cell u32 array. Emit each chosen bit immediately rather than accumulating an output String, and parse the two integers directly. Time O(n), count storage O(n), bounded by 44 cells here. Reject k above the total exactly as before.

Compared with `1081_dp.rs`: time 0.046 s → 0.031 s; memory 216 KB → 64 KB.

Keep the readable Fibonacci-count table. The compact versions retain only two adjacent counts and reverse the Fibonacci recurrence while unranking. If the residual zero-based rank is at least the zero-prefix count, subtract that count and emit one; otherwise emit zero. After choosing one, the residual interval is smaller than the next zero-prefix count, so the following bit is forced to zero without a separate special case. Counts also detect ranks outside the total. Python packs output bits into one integer and formats exactly N bits; only the O(N)-bit answer, not a count table, is retained.

- `1081_dp_optimized.java`: 0.078 s / 372 KB; base `1081_dp.java`: 0.125 s / 1640 KB; relative change: time -37.6%, memory -77.3%.


## Language notes

The 18 November 2026 notes describe a historical snapshot. Current
comparisons discard rival times below 0.015 s before cohort selection,
while our own smaller times are floored only for comparison. Paired
Accepted measurements remain raw. Use the shared current policy.

`1081_dp_optimized.rs`: the current cached audit has eligible rivals
and confirms ordinary time-rank admission below 1 MiB. Its memory gain
over the simple source is a measurement, not an alternative admission gate.

Current admission uses the shared [rating criteria](../../RATING_CRITERIA.md):
ordinary top-ten/top-15% comparisons or the exact-compiler small-cohort
reference when applicable, with time only below 1 MiB. A 30% gain and a
separate first-place language target are not admission criteria. Keep
meaningful teaching versions without optimization-target stars.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1081_dp.cpp](1081_dp.cpp) | G++ 13.2 x64 | dp | O(N) | AC | 0.015 s | 200 KB | 11279006 |
| [1081_dp.go](1081_dp.go) | Go 1.14 x64 | dp | O(N) | AC | 0.015 s | 1084 KB | 11279009 |
| [1081_dp.java](1081_dp.java) | Java 1.8 | dp | O(N) | AC | 0.125 s | 1640 KB | 11279012 |
| [1081_dp.py](1081_dp.py) | Python 3.12 x64 | dp | O(N) | AC | 0.093 s | 476 KB | 11279010 |
| [1081_dp.rs](1081_dp.rs) | Rust 1.75 x64 | dp | O(N) | AC | 0.046 s | 216 KB | 11279014 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1081_dp_optimized.java](1081_dp_optimized.java) | Java 1.8 | dp | O(N) | AC | 0.078 s | 372 KB | 11309292 |
| [1081_dp_optimized.py](1081_dp_optimized.py) | Python 3.12 x64 | dp | O(N) | AC | 0.078 s | 660 KB | 11327009 |
| [1081_dp_optimized.rs](1081_dp_optimized.rs) | Rust 1.75 x64 | dp | O(n) time; O(n) counts | AC | 0.031 s | 64 KB | 11325496 |
