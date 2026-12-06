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

The count is at most 5 before each step, so 5 · 100 fits the integer
types used by these solutions (16 bits already suffice); multiply before dividing.

Pitfalls:

- exactly six words is already `Yes`;
- full factorials can overflow fixed-width integers; Python can represent
  them, but the recurrence avoids unnecessary large-integer arithmetic.

## Optimized solutions

optimized Python implementation. Keep the exact multinomial recurrence ways=ways*length/count[value] and stop once it reaches six. Parse 4096-byte chunks directly into three frequencies instead of materializing all input integers before the early exit. The number of arrangements cannot decrease when appending an item, so the unread suffix cannot undo success. Worst-case O(n) time and O(B) storage for bounded tokens and chunk size B. The Accepted row identifies the actual judge runtime and its paired time/memory. Output is flushed before os._exit(0) skips interpreter teardown; the effect on time and memory is runtime-specific and does not imply an asymptotic speedup.

optimized Java implementation. Keep the incremental multinomial count ways=ways*length/count[newType] and stop as soon as it reaches six. Adding a symbol cannot reduce this count, so ignoring the unread suffix after Yes is valid. Java retains the existing early-stop algorithm but replaces Scanner. Rust removes the complete input String and parsed value vector and consumes each type directly; both keep only three counters, taking O(n) worst-case time and O(1) auxiliary storage. Before each update ways<=5 and n<=100, so the product is at most 500 and fits ordinary integer types; no factorial or big integers are needed. The comparison remains >=6 and output capitalization stays Yes/No.

optimized Rust implementation. Keep the incremental multinomial count ways=ways*length/count[newType] and stop as soon as it reaches six. Adding a symbol cannot reduce this count, so ignoring the unread suffix after Yes is valid. Java retains the existing early-stop algorithm but replaces Scanner. Rust removes the complete input String and parsed value vector and consumes each type directly; both keep only three counters, taking O(n) worst-case time and O(1) auxiliary storage. Before each update ways<=5 and n<=100, so the product is at most 500 and fits ordinary integer types; no factorial or big integers are needed. The comparison remains >=6 and output capitalization stays Yes/No.

Optimized C++ counts while reading with scanf and stops as soon as six is reached, replacing the base iostream input and n-element vector. The threshold algorithm is unchanged, and the readable base remains.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Go implementation. Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a reused output buffer. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

## Language notes

All five families use the shared [rating criteria](../../RATING_CRITERIA.md): ordinary top ten or top 15%, with the specified reference/tick comparison instead for 1–10 exact-compiler rivals. Memory below 1024 KB is waived. Foreign times below 0.015 s are excluded before counting or cohort selection; only our own faster times are floored. There is no separate first-place or 30% improvement admission rule. Meaningful simple sources need correctness and remain available.

Rust has no eligible foreign submissions, even after considering older compilers, so its numerical ranking is unknown. A separate source-bound qualitative approval compares optimized Rust with optimized C++ under the English statement. It is model-assisted evidence with manual adjudication, not a numerical rank or an independent proof of every implementation. The existing marker remains while numerical data are unavailable.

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
