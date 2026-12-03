# 1493. Lucky Neighbouring Ticket

[Timus 1493](https://acm.timus.ru/problem.aspx?space=1&num=1493) · difficulty 47 · implementation

Original problem by Vladimir Yakovlev, from the Thirteenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 14, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `1493_math_parsing.go` — #11335460, 0.015 s / 792 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

A ticket has a six-digit number, leading zeros included; it is lucky if
its first three digits and its last three digits have equal sums. The
given ticket's two sums differ by exactly one. Print "Yes" if the
previous or the next ticket is lucky, and "No" otherwise.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The six digits of the ticket.

## Output

"Yes" or "No".

## Checking

Compare the complete output after trimming trailing whitespace only. The answer is the case-sensitive word `Yes` or `No`; leading whitespace, extra tokens and other characters are rejected.

## Examples

### Example 1

Input:

```
123124
```

Output:

```
Yes
```

### Example 2

Input:

```
427129
```

Output:

```
No
```

### Example 3

Input:

```
003004
```

Output:

```
Yes
```

## Solution

Check the previous and next integer ticket numbers and compare each pair of three-digit sums. Leading zeroes contribute zero. The original sums differ, so the input is neither 000000 nor 999999 and both neighbours are valid tickets. Recomputing the neighbour sums handles every carry and borrow. The simple Python file formats each neighbour with six digits; C++, Go, Java and Rust compute sums by division and remainders. Time and auxiliary arithmetic state are O(1) for fixed six-digit tickets: at most two neighbours, six digits and bounded result text. Python and Rust whole-input readers additionally retain I input bytes; their two-element containers and Python six-character strings are bounded, not arrays proportional to the ticket value.

Pitfalls:

- the number may start with zeros, and they still count as digits
  (test 03); a reader that treats a leading 0 as octal breaks it;
- a carry or a borrow across the middle changes both halves, as from
  100000 to 099999 (tests 06, 08, 09);
- the neighbours 000000 and 999999 are lucky tickets too (tests 04, 05).

## Optimized solutions

The optimized solutions (Java, Rust) check the same two neighbours
without the range check: the ticket is neither 000000 nor 999999, so
both neighbours are tickets. Rust writes the answer as a byte string
with `write_all`: 0.031 s instead of 0.062 s, with the same memory.

The optimized Java solution parses the six digits byte by byte from
`System.in` instead of using `Scanner`: 0.078 s instead of 0.140 s and
308 KB instead of 1596 KB.

Calculate the digit sums by division and remainders, without constructing decimal strings for the neighbours. Accepted submission 11302025 took 0.078 s and used 372 KB. The simple version took 0.062 s and used 376 KB. The recorded runtime is higher than for the simple version.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1493_math_parsing.go` computes both half sums once and updates neighbouring sums with exact carry/borrow counts and endpoint guards. A bounded refill buffer parses the decimal integer directly. Output is the selected `Yes`/`No` byte slice, with a loop advancing over any partial writes; there is no general numeric-output formatter or reusable answer buffer. This changes constant factors of the same fixed-width ticket test.

Accepted #11329147 (Go 1.14 x64): **0.015 s / 792 KB**. Archived comparison: `1493_implementation.go` (Go 1.14 x64) — 0.031 s / 1064 KB (#11287207).

## Language notes

The simple Python implementation uses six-character strings; the arithmetic variants avoid those temporary strings. Java replaces Scanner with byte input; optimized Rust omits redundant range guards and writes literal bytes. These implementation details do not change the O(1) fixed-width algorithm. Preserve the paired timings below, including the optimized Python run that is slower than its simple counterpart.

Pending exact-source revalidation: `1493_math_parsing.go` has a corrected output comment and a named constant for the existing three-digit half width. Numeric values and algorithm branches are unchanged. Accepted #11329147 and its table metrics belong to the preceding source bytes; this revision requires a fresh Accepted.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1493_implementation.cpp](1493_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 124 KB | 11287206 |
| [1493_implementation.go](1493_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1064 KB | 11287207 |
| [1493_implementation.java](1493_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.140 s | 1596 KB | 11287209 |
| [1493_implementation.py](1493_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.062 s | 376 KB | 11287208 |
| [1493_implementation.rs](1493_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.062 s | 224 KB | 11287210 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1493_implementation_optimized.java](1493_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.078 s | 308 KB | 11303750 |
| [1493_implementation_optimized.rs](1493_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.031 s | 224 KB | 11303611 |
| [1493_implementation_optimized.py](1493_implementation_optimized.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 372 KB | 11302025 |
| [1493_math_parsing.go](1493_math_parsing.go) | Go 1.14 x64 | math, parsing | O(1) | AC | 0.015 s | 792 KB | 11335460 |
