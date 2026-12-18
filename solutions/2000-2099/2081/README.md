# 2081. Decreasing times behind a faulty dial

[Timus 2081](https://acm.timus.ru/problem.aspx?space=1&num=2081) · difficulty 721 · greedy

Original problem by Pavel Egorov, prepared by Ivan Burmistrov.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A timer shows MM:SS on a seven-segment dial drawn with `_`, `|` and `.`,
but some lit segments may fail to show (a shown segment is always
right). Given n readings, restore times from 00:00 to 59:59, strictly
decreasing, each consistent with its reading. Any valid answer is
accepted. The limits are 2 seconds and 256 MB.

## Input

The first line contains 1 ≤ n ≤ 100. Each of the next n displays consists of three rows, each exactly 17 characters long. With columns numbered from 1, the minute digits occupy 1–3 and 5–7; the second digits occupy 11–13 and 15–17. Column 9 is `*` in rows 2 and 3; all other separator positions are dots. The ten complete digit glyphs are given below (the row labels are explanatory). A failed lit `_` or `|` becomes `.`, while an original dot stays a dot. At least one valid strictly decreasing sequence in 00:00–59:59 is guaranteed.

| Digit | Row 1 | Row 2 | Row 3 |
|---|---|---|---|
| 0 | `._.` | `|.|` | `|_|` |
| 1 | `...` | `..|` | `..|` |
| 2 | `._.` | `._|` | `|_.` |
| 3 | `._.` | `._|` | `._|` |
| 4 | `...` | `|_|` | `..|` |
| 5 | `._.` | `|_.` | `._|` |
| 6 | `._.` | `|_.` | `|_|` |
| 7 | `._.` | `..|` | `..|` |
| 8 | `._.` | `|_|` | `|_|` |
| 9 | `._.` | `|_|` | `._|` |

## Output

n lines MM:SS.

## Checking

The local checker requires exactly n nonempty lines, each matching `[0-5][0-9]:[0-5][0-9]` without spaces, then checks strict decrease and every shown segment against that digit. LF and CRLF line endings and an omitted final newline are accepted; blank lines, multiple times on one line and extra output are rejected. It validates any feasible answer independently of the reference output, rather than requiring the greedy answer.

## Examples

### Example 1

Input:

```
3
.................
..|...|.*...|...|
..|...|.*...|...|
.................
..|...|.*...|...|
..|...|.*...|...|
.................
..|...|.*...|...|
..|...|.*...|...|
```

Output:

```
11:19
11:18
11:17
```

## Solution

A digit fits a cell when every shown character equals the character of
the digit at that place. For each reading the four cells give a table
of fitting digits. Going through the readings in order, take the
largest time that fits and is below the previous answer, scanning down
from it.

This never fails when some answer exists: by induction the greedy value
of each reading is at least the value in that answer, because the
answer's value fits and is below the previous answer value, which is at
most the greedy previous value.

The scan never revisits a candidate second: after a match, the next reading starts one second below it. Across ALL readings there are at most 3600 candidate checks, plus constant digit-matching work per reading. With I input bytes, time is O(I + n + 3600), hence O(n) for the bounded-width displays and fixed time range. C++ and Go stream readings and answers with O(1) working space; Java retains O(n) output, and Python/Rust retain the whole input and output, O(I + n) space. This includes buffering, not just the small digit table.

In the own example all three displayed readings show 11:11. The supplied answer 11:19, 11:18, 11:17 is valid because those digits contain every displayed segment. Greedy may instead print 49:49, 49:48, 49:47. Equal displayed pictures need not represent equal actual times.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321978 · Java 1.8 №11321972 · Python 3.12 x64 №11321979 · Rust 1.75 x64 №11321974 · Go 1.14 x64 №11322308.

## Optimized solutions

`2081_bitmask_optimized.java`. Keep the exact 60-bit masks of feasible minutes and seconds and greedy greatest-time-below-bound choice. Read the fixed-width dot/lit-cell displays directly as bytes, without reader, decoded strings or encoding conversions; format each result into six output bytes. All bitset feasibility and descending-time rules are unchanged. O(R) time for R bounded-size displays, O(R) output storage plus constant masks/input buffer. Retain the older bitmask implementation and the teaching solution.

Exact-source Java 1.8 Accepted #11326954: 0.125 s / 464 KB. Saved current-Java comparison, 2026-11-20: time rank 10/17, memory rank 1/17. With memory below 1024 KB, strict admission uses time only.

- `2081_bitmask_optimized.java`: 0.125 s / 464 KB; retained teaching base `2081_greedy.java`: 0.14 s / 2372 KB; time change -10.7%; memory change -80.4%.

Bit masks represent feasible minute and second values separately. The highest set bit gives the largest value under the current bound. If the current minute has no feasible second, the algorithm takes the preceding feasible minute and its largest second.

Go 1.14 x64, submission 11322015. Time 0.031 → 0.031 s, memory 1128 → 928 KB.

Java 1.8, submission 11322017. Time 0.14 → 0.156 s, memory 2372 → 536 KB.

Rust maps each lit-cell pattern to a digit mask and selects the greatest time below the previous reading. Rust 1.75 x64, submission 11323256. Time 0.062 → 0.046 s, memory 252 → 64 KB.

## Language notes

C++ uses fixed-size per-reading strings and writes answers immediately; simple Go uses buffered scanning/writing. Simple Java uses Scanner, String.format and a full StringBuilder. Python reads/splits all input and joins answers; simple Rust keeps the full input string and output string. Optimized Go uses 60-bit minute/second sets and a buffered writer. Both optimized Java files keep 6n output characters/bytes; the newer version has a 4096-byte input buffer and direct byte formatting. Optimized Rust uses a compile-time 512-entry digit-match table, highest-set-bit queries and native read/write wrappers. Its fixed input/output arrays hold 8192/600 bytes: canonical maximum CRLF input is 5705 bytes including count; additional whitespace can trigger an O(I) Vec fallback. Thus its storage is O(1) for canonical inputs, O(I) for arbitrarily padded input, not unconditionally constant. Neither bitmask approach changes the greedy ordering rule.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2081_greedy.cpp](2081_greedy.cpp) | G++ 13.2 x64 | greedy | O(I+n+3600) time; O(1) space | AC | 0.015 s | 372 KB | 11321978 |
| [2081_greedy.go](2081_greedy.go) | Go 1.14 x64 | greedy | O(I+n+3600) time; O(1) space | AC | 0.031 s | 1128 KB | 11322308 |
| [2081_greedy.java](2081_greedy.java) | Java 1.8 | greedy | O(I+n+3600) time; O(n) space | AC | 0.14 s | 2372 KB | 11321972 |
| [2081_greedy.py](2081_greedy.py) | Python 3.12 x64 | greedy | O(I+n+3600) time; O(I+n) space | AC | 0.109 s | 596 KB | 11321979 |
| [2081_greedy.rs](2081_greedy.rs) | Rust 1.75 x64 | greedy | O(I+n+3600) time; O(I+n) space | AC | 0.062 s | 252 KB | 11321974 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2081_bitmask.go](2081_bitmask.go) | Go 1.14 x64 | bitmask | O(I+n) time; O(1) space | AC | 0.031 s | 928 KB | 11322015 |
| [2081_bitmask_optimized.java](2081_bitmask_optimized.java) | Java 1.8 | bitmask | O(I+n) time; O(n) space | AC | 0.125 s | 464 KB | 11326954 |
| [2081_bitmask.java](2081_bitmask.java) \* | Java 1.8 | bitmask | O(I+n) time; O(n) space | AC | 0.156 s | 536 KB | 11322017 |
| [2081_bitmask.rs](2081_bitmask.rs) \* | Rust 1.75 x64 | bitmask | O(I+n) time; O(1) canonical / O(I) padded space | AC | 0.046 s | 64 KB | 11323256 |

\* The shared [rating criteria](../../RATING_CRITERIA.md) use top 10 or top 15% for ordinary cohorts; 1–10 exact-compiler foreign submissions use the designated first/second/third reference, 15% allowance and judge-tick rule. Foreign times below 0.015 s are excluded; our own smaller time is floored for comparison. Our memory below 1024 KB waives memory comparison. Cached C++ is time 1/22. Go has one exact rival #10796212 (0.046 s / 1036 KB): caps are 0.062 s and 1191.40 KB, so both base and optimized pass (memory is waived only for the 928 KB optimized file). Python has four EXACT CPython rivals; the third reference #11264215 is 0.265 s / 29596 KB, time cap 0.30475 s, so our 0.109 s / 596 KB passes by time only. Current Java #11326954 passes time 10/17; the marked older Java is a KNOWN numerical miss at time 13/17, despite 536 KB. Rust has NO foreign rivals even after version fallback: its marked version has UNKNOWN numerical rank, separately approved by an individual algorithm review, not a measured failure. The two existing optimized markers remain. Separate teaching versions need correctness, not speed admission. Saved time/memory pairs are individual judge runs; one-tick differences and memory savings do not prove a reproducible speedup.
