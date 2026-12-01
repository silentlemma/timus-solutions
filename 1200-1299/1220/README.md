# 1220. A thousand stacks in three quarters of a megabyte

[Timus 1220](https://acm.timus.ru/problem.aspx?space=1&num=1220) · difficulty 281 · implementation

Original problem by Pavel Atnashev, from the Seventh Ural State University Collegiate Programming Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Run up to `10⁵` operations on 1000 stacks: `PUSH A B` puts the number
`B ≤ 10⁹` on stack `A`, and `POP A` takes the top of stack `A` and prints
it. Every `POP` finds its stack non-empty. The memory limit is only
0.75 MB.

Time limit: 0.5 seconds. Memory limit: 0.75 MB.

## Input

The first line contains integer `1 ≤ N ≤ 100000`. Each of the next N lines is `PUSH A B` or `POP A`, with stack index `1 ≤ A ≤ 1000` and integer value `0 ≤ B ≤ 10⁹`. Every stack is initially empty, and every POP is valid. Print one value for each POP in input order.

## Output

The value of every `POP`, one per line, in order.

## Checking

Compare the exact answer tokens; whitespace formatting is immaterial.

- `1220_implementation_optimized.rs` (Rust 1.75 x64): 13 repository cases; 8 additional source-bound comparisons.

## Examples

### Example 1

Input:

```
10
PUSH 1000 0
PUSH 1 7
PUSH 1 1000000000
POP 1
PUSH 1000 9
POP 1000
POP 1
POP 1000
PUSH 1 12
POP 1
```

Output:

```
1000000000
9
7
0
12
```

## Solution

Storing every pushed value with a 32-bit link to the one below it would need
about 800 KB for `10⁵` values, already over the memory limit, and a
separate array per stack would waste space on the empty ones.

So every stack is a chain of blocks of 10 values, the newest block first,
and every block remembers the next older block of the same stack. A
stack's size tells how full its newest block is, so no per-block counter
is needed: a push into a full block (or an empty stack) takes a block
from a free list, and a pop that empties the newest block gives it back.
Only the newest block of each stack can be partly full, so at most
`10⁵/10 + 1000` blocks are ever in use, about 460 KB in total. Small
fixed buffers for reading and writing keep the input and output fast
without much memory. `O(N)`.

Pitfalls:

- the C++ streams library alone costs noticeable memory, so the program
  reads and writes through `fread` and `fwrite`;
- a block must be returned as soon as it empties, or a stack that grows
  and shrinks again and again would exhaust the pool;
- 16-bit block numbers are enough, since there are fewer than 32,768
  blocks.

The output was compared with a plain list-based simulation on every test,
including 100,000 operations of several kinds.

## Optimized solutions

Only C++ and Rust are supported in the saved judge-language evidence; retain both simple sources. The current simple C++ and Rust already use a single shared block pool, chains of ten unpacked 32-bit values, 16-bit links and a free list. Simple Rust allocates contiguous vectors for the pool, top indices and sizes; it does not allocate a separate growing value vector for every stack. Compact Rust changes the pool representation: eight 30-bit values occupy 30 bytes, followed by a separate u16-link entry. Values are nonnegative and at most 10⁹ < 2³⁰. At most 1000 top blocks are partial, so the fixed 100000/8 + 1000 + 1 slots fit u16 indices. Each push/pop touches a bounded four/five-byte window and preserves neighboring packed values. It uses fixed global storage and bounded C-ABI I/O instead of the base heap vectors and ordinary Rust I/O. All use O(1) work per operation after initialization. With P=100000 the fixed operation capacity, S=1000 stacks and buffer size B, whole-run time is bounded by `O(P + S + N)` and allocated space by `O(P + S + B)`; storage does not shrink for a short input. Simple pools use 11001 ten-value slots, compact Rust uses 13501 eight-value slots. The meaningful readable block-pool versions remain.

- `1220_implementation_optimized.rs`: 0.031 s / 436 KB; base `1220_implementation.rs`: 0.031 s / 672 KB; relative change: time -0.0%, memory -35.1%.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md) and cached exact-source receipts. C++ #11283689 at 0.015 s / 540 KB and both Rust versions (#11329299 at 0.031 s / 672 KB, #11309741 at 0.031 s / 436 KB) qualify. Every row is below 1024 KB, so compare time only; the compact version has lower recorded memory but the same time as current simple Rust. Rust uses its two-rival exact-compiler reference comparison; no special first-place, 30%-gain, fixed-ID or empty-sample admission applies. Preserve current paired receipts and both simple versions. Older 1–2 November ranks were historical snapshots, not new current rankings.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1220_implementation.cpp](1220_implementation.cpp) | G++ 13.2 x64 | implementation | O(P + S + N) time; O(P + S + B) fixed-capacity space | AC | 0.015 s | 540 KB | 11283689 |
| [1220_implementation.rs](1220_implementation.rs) | Rust 1.75 x64 | implementation | O(P + S + N) time; O(P + S + B) fixed-capacity space | AC | 0.031 s | 672 KB | 11329299 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1220_implementation_optimized.rs](1220_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(P + S + N) time; O(P + S + B) fixed-capacity space | AC | 0.031 s | 436 KB | 11309741 |

**Current measurements.** The solution tables record the exact preserved sources and their latest Accepted runs. Earlier performance comparisons describe historical runs; current admission follows the shared [rating criteria](../../RATING_CRITERIA.md).
