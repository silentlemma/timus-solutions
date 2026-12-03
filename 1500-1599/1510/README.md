# 1510. Finding a Guaranteed Majority

[Timus 1510](https://acm.timus.ru/problem.aspx?space=1&num=1510) · difficulty 87 · greedy

Original problem by Den Raskovalov, from the Yekaterinburg quarterfinal of the 31st ACM ICPC, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `1510_parsing_optimized.go` — #11335806, 0.031 s / 796 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

There are N banknotes (1 ≤ N ≤ 500000) with values from 0 to 10⁹, and
more than half of them have the same value. Print that value.

Time limit: 1 second. Memory limit: 16 MB.

## Input

N, then the N values, one per line.

## Output

The value of the majority.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation. Print the guaranteed majority value as one integer line.

## Examples

### Example 1

Input:

```
7
9
4
9
2
9
9
4
```

Output:

```
9
```

## Solution

Boyer–Moore voting: keep a candidate and a counter. A note equal to the
candidate raises the counter, any other lowers it, and when the counter
is zero the next note becomes the candidate. Each decrease cancels one
note of the candidate against one other note; the majority has more
notes than all the others together, so it cannot be cancelled out and
is the candidate at the end. `O(N)` time and `O(1)` memory.

Pitfalls:

- 16 MB is tight: in Python, reading the whole input at once and
  splitting it can take about 29 MB, so every solution reads the notes
  one at a time;
- the majority can come after all the other notes (test 03, gen2) or
  alternate with them (test 04);
- the majority value can be 0 (test 05).

## Optimized solutions

The optimized solutions (C++, Java) parse the up to 500 000 numbers by
hand from 16 KB blocks instead of `scanf` and `StreamTokenizer`, and
keep the values in `int`, which holds `10⁹`. C++ takes 0.031 s instead
of 0.437 s and 104 KB instead of 136 KB; Java 0.140 s instead of
0.265 s, although its memory grows from 488 KB to 584 KB. The vote is
the same.

The optimized Python solution converts each of the N value lines directly with int, without splitting into tokens. Its own Accepted #11303965 measured 0.203 s / 432 KB, versus 0.375 s / 444 KB for the simple Python source #11287308. The measured memory differs by 12 KB; these are paired results from the two actual runs, not an equal-memory claim.

`1510_greedy_optimized.rs`. Use Boyer–Moore cancellation while reading each value, keeping only a candidate and a balance. The guaranteed strict majority survives cancellation; no second pass or input vector is needed. Time O(N), auxiliary space O(1). Rust uses the C runtime for input/output, avoiding full decoded input/output String values and Rust formatting. The simple accepted source remains unchanged.

Compared with `1510_greedy.rs`: time 0.109 s → 0.156 s; memory 232 KB → 56 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1510_parsing_optimized.go`. Keep the exact Boyer–Moore vote and local-cursor bounded parser. Write its single result with a specialized stack decimal buffer instead of generic output dispatch. Specialize token conversion and numeric output to the types actually used, removing unused generic branches while retaining the algorithm and comments. Use an 8192-byte refillable input buffer instead of retaining the entire input. Tokens and partial/EOF reads retain their original meaning. Convert complete digit runs within the current input block, keeping the cursor local until a token or block boundary. Negative accumulation handles the full signed minimum and removes a sign branch or byte-reader call per digit; EOF and optional signs are preserved.

Accepted #11329130 (Go 1.14 x64): **0.031 s / 812 KB**. Archived comparison: `1510_greedy.go` (Go 1.14 x64) — 0.093 s / 6024 KB (#11287307).

## Language notes

All files use the same cancellation invariant. C++ and Java replace standard token parsing with fixed 16 KB buffers; optimized Go uses an 8192-byte refillable buffer. Python and simple Rust process one input line at a time rather than retaining all N notes; their temporary storage includes the current line and its tokens. On the specified one-value-per-line format, auxiliary storage is bounded independently of N apart from unusually long whitespace. Optimized Python uses int over each entire value line, while its teaching version splits that line. Optimized Rust streams C-runtime bytes. These I/O choices change constants, not the O(N) vote.

The current Go revision has exact-source Accepted #11335806 (0.031 s / 796 KB). It names the existing 24-byte decimal capacities and places the refill and partial-write explanations next to the relevant operations; numeric values and computation remain unchanged. The earlier #11329130 (0.031 s / 812 KB) is historical. Each time/memory pair belongs to its own submission; the other source files are unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1510_greedy.cpp](1510_greedy.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.437 s | 136 KB | 11287306 |
| [1510_greedy.go](1510_greedy.go) | Go 1.14 x64 | greedy | O(N) | AC | 0.093 s | 6024 KB | 11287307 |
| [1510_greedy.java](1510_greedy.java) | Java 1.8 | greedy | O(N) | AC | 0.265 s | 488 KB | 11287309 |
| [1510_greedy.py](1510_greedy.py) | Python 3.12 x64 | greedy | O(N) | AC | 0.375 s | 444 KB | 11287308 |
| [1510_greedy.rs](1510_greedy.rs) | Rust 1.75 x64 | greedy | O(N) | AC | 0.109 s | 232 KB | 11287310 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1510_greedy_optimized.cpp](1510_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.031 s | 104 KB | 11303963 |
| [1510_greedy_optimized.java](1510_greedy_optimized.java) | Java 1.8 | greedy | O(N) | AC | 0.140 s | 584 KB | 11303964 |
| [1510_greedy_optimized.py](1510_greedy_optimized.py) | Python 3.12 x64 | greedy | O(N) | AC | 0.203 s | 432 KB | 11303965 |
| [1510_greedy_optimized.rs](1510_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(N) | AC | 0.156 s | 56 KB | 11324862 |
| [1510_parsing_optimized.go](1510_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(1) state + bounded input buffer | AC | 0.031 s | 796 KB | 11335806 |
