# 2011. At Least Six Distinct Arrangements

[Timus 2011](https://acm.timus.ru/problem.aspx?space=1&num=2011) · difficulty 103 · combinatorics

Original problem by Alexey Kungurtsev, from the Ural Regional Team Programming Contest 2013.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

You have `n` symbols, each of one of three types. Rearrange all of them
into a word of length `n`; equal symbols are indistinguishable. Decide
whether at least six different words are possible. Every available
symbol must be used exactly once.

## Input

The first line contains `n`, `1 ≤ n ≤ 100`. The second contains `n`
integers from 1 to 3 specifying symbol types. Time limit 0.5 seconds,
memory 64 MB.

## Output

Print `Yes` if there are at least six different words, or `No`
otherwise. Capitalization matters. The unique answer is compared token
by token.

## Checking

Outputs are compared token by token.

## Examples

```
6
2 2 2 2 2 3
```

```
Yes
```

The five copies of type 2 are indistinguishable. The single type 3 can occupy any of the six positions, giving exactly six words: the inclusive threshold is met. The incremental method first reaches six at the final symbol.

## Solution

Pieces of the same kind are equal, so k pieces with c₁, c₂, c₃ of each
kind make k!/(c₁!·c₂!·c₃!) different words. Read the pieces one by one
and keep this count for the pieces read so far: when the k-th piece
comes and its kind now occurs c times, the count is multiplied by k and
divided by c, exactly. As soon as the count reaches 6 the answer is
`Yes`: the remaining pieces, appended in a fixed order, keep the words
different. If it never reaches 6, the answer is `No`. `O(n)`.

The count is at most 5 before each step, so 5 · 100 fits any integer
type; multiply before dividing.

Pitfalls:

- exactly six words is already `Yes`;
- do not compute the full factorials: they overflow.

## Optimized solutions

`2011_combinatorics_optimized.py` has exact-source CPython 3.12 x64 Accepted #11327046, 0.078 s / 732 KB. The saved 20 November 2026 current Python-family cohort gives time rank 1/52 and memory rank 41/52. Below 1024 KB only time is required; rank 1 passes the shared rule and the row correctly has no asterisk, without a separate first-place target. The same exact bytes also have historical PyPy 3.10 x64 Accepted #11325480, 0.156 s / 264 KB. Keep these paired runs separate: the table selects CPython, while the old memory comparison below refers to PyPy. No additional Python copy or algorithm is introduced; teaching sources remain.

`2011_combinatorics_optimized.py`. Keep the exact multinomial recurrence ways=ways*length/count[value] and stop once it reaches six. Parse 4096-byte chunks directly into three frequencies instead of materializing all input integers before the early exit. The number of arrangements cannot decrease when appending an item, so the unread suffix cannot undo success. Worst-case O(n) time and O(B) storage for bounded tokens and chunk size B. The Accepted row identifies the actual judge runtime and its paired time/memory. Output is flushed before os._exit(0) skips interpreter teardown; the measured memory improvement is runtime-specific and does not imply an asymptotic speedup.

Compared with `2011_combinatorics.py`: time 0.109 s → 0.156 s; memory 516 KB → 264 KB.

`2011_combinatorics_optimized.java`. Keep the incremental multinomial count ways=ways*length/count[newType] and stop as soon as it reaches six. Adding a symbol cannot reduce this count, so ignoring the unread suffix after Yes is valid. Java retains the existing early-stop algorithm but replaces Scanner. Rust removes the complete input String and parsed value vector and consumes each type directly; both keep only three counters, taking O(n) worst-case time and O(1) auxiliary storage. Before each update ways<=5 and n<=100, so the product is at most 500 and fits ordinary integer types; no factorial or big integers are needed. The comparison remains >=6 and output capitalization stays Yes/No.

Compared with `2011_combinatorics.java`: time 0.125 s → 0.109 s; memory 1668 KB → 496 KB.

`2011_combinatorics_optimized.rs`. Keep the incremental multinomial count ways=ways*length/count[newType] and stop as soon as it reaches six. Adding a symbol cannot reduce this count, so ignoring the unread suffix after Yes is valid. Java retains the existing early-stop algorithm but replaces Scanner. Rust removes the complete input String and parsed value vector and consumes each type directly; both keep only three counters, taking O(n) worst-case time and O(1) auxiliary storage. Before each update ways<=5 and n<=100, so the product is at most 500 and fits ordinary integer types; no factorial or big integers are needed. The comparison remains >=6 and output capitalization stays Yes/No.

Compared with `2011_combinatorics.rs`: time 0.062 s → 0.046 s; memory 232 KB → 64 KB.

The optimized C++ source counts while reading with scanf and stops as soon as six is reached, replacing the base’s iostream input and n-element vector. The named Accepted pair is base #11292493: 0.031 s / 380 KB, versus optimized #11303791: 0.015 s / 116 KB. The displayed times differ by one tick; this paired observation does not prove a stable speedup or a new asymptotic algorithm.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`2011_combinatorics_optimized.go`. Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a reused output buffer. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

Accepted #11328617 (Go 1.14 x64): **0.031 s / 964 KB**. Archived comparison: `2011_combinatorics.go` (Go 1.14 x64) — 0.046 s / 1112 KB (#11292495).

## Language notes

All five families use the shared [rating criteria](../../RATING_CRITERIA.md): ordinary top ten or top 15%, with the specified reference/tick comparison instead for 1–10 exact-compiler rivals. Memory below 1024 KB is waived. Foreign times below 0.015 s are excluded before counting or cohort selection; only our own faster times are floored. There is no separate first-place or 30% improvement admission rule. Meaningful simple sources need correctness and remain available.

Java optimized #11324782 (0.109 s / 496 KB) has saved time rank 8/127, memory 10/127: time alone passes. The historical PyPy #11325480 (0.156 s / 264 KB) comparison is time 47/52, memory 1/52, distinct from the selected CPython pair above. Go has two exact Go 1.14 rivals: the second, #9192439 (0.031 s / 1236 KB), gives a time cap 0.046 s and, when required, memory cap 1421.40 KB. Both base #11292495 (0.046 s / 1112 KB) and optimized #11328617 (0.031 s / 964 KB) qualify.

Rust has no eligible foreign submissions across either current or older compiler versions, so its numerical ranking is unknown, not a measured failure. The audit separately applies a source-bound qualitative algorithm approval to optimized Rust #11324869 against optimized C++ #11303791 and the unchanged English statement. That existing record comes from model-assisted review with manual exception adjudication; it does not claim an individual manual proof or a numerical place. Its measured change 0.062 s / 232 KB to 0.046 s / 64 KB is descriptive, not an admission rule. The existing Rust marker remains while numerical data are unavailable. C++ optimized qualifies at time rank 1/114.

All versions use the same exact prefix multinomial recurrence, multiply before dividing, and stop updating at six. C++/Go/Python/Rust bases materialize n values before solving; base Java already reads incrementally and can stop early. Optimized C++/Java/Rust stream tokens, with fixed numeric state. Python splits 4096-byte chunks and may prefetch a suffix before stopping token consumption; it retains O(B) bytes for bounded tokens and B=4096. Go optimized still reads all bytes and materializes n values: its memory tradeoff is lower fmt overhead, not streaming or a new recurrence. With I raw input bytes, parsing costs O(I); whole-input Python/Rust bases and optimized Go also retain O(I) input bytes in addition to O(n) values if whitespace padding is unbounded.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2011_combinatorics.cpp](2011_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(n) | AC | 0.031 s | 380 KB | 11292493 |
| [2011_combinatorics.go](2011_combinatorics.go) | Go 1.14 x64 | combinatorics | O(n) | AC | 0.046 s | 1112 KB | 11292495 |
| [2011_combinatorics.java](2011_combinatorics.java) | Java 1.8 | combinatorics | O(n) | AC | 0.125 s | 1668 KB | 11303363 |
| [2011_combinatorics.py](2011_combinatorics.py) | Python 3.12 x64 | combinatorics | O(n) | AC | 0.109 s | 516 KB | 11292497 |
| [2011_combinatorics.rs](2011_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(n) | AC | 0.062 s | 232 KB | 11292499 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2011_combinatorics_optimized.cpp](2011_combinatorics_optimized.cpp) | G++ 13.2 x64 | combinatorics | O(n) | AC | 0.015 s | 116 KB | 11303791 |
| [2011_combinatorics_optimized.java](2011_combinatorics_optimized.java) | Java 1.8 | combinatorics | O(n) | AC | 0.109 s | 496 KB | 11324782 |
| [2011_combinatorics_optimized.rs](2011_combinatorics_optimized.rs) \* | Rust 1.75 x64 | combinatorics | O(n) | AC | 0.046 s | 64 KB | 11324869 |
| [2011_combinatorics_optimized.py](2011_combinatorics_optimized.py) | Python 3.12 x64 | combinatorics | O(n) time; O(B) space | AC | 0.078 s | 732 KB | 11327046 |
| [2011_combinatorics_optimized.go](2011_combinatorics_optimized.go) | Go 1.14 x64 | combinatorics | O(n) | AC | 0.031 s | 964 KB | 11328617 |

\* Accepted; this Rust version’s numerical ranking is unknown, not a measured failure. A separate qualitative algorithm approval is recorded in the audit; it does not establish a numerical rank. The existing marker is retained while comparable numerical evidence is unavailable.
