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

Compare the popped values as a sequence of tokens. The order and count must match.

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

Each value fits in 30 bits. Compact Rust stores eight values in 30 bytes with a separate 16-bit link. A masked update touches at most five bytes and preserves adjacent fields. At most 1000 top blocks can be partial. The pool reserves 100000/8 + 1000 + 1 slots, including one spare. The empty link is the separate value 65535 and never indexes the pool.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Rust** — same time, less memory.

## Language notes

C++ and basic Rust share ten-value blocks among stacks. Basic Rust uses contiguous vectors, compact Rust fixed storage and C I/O. For operation capacity P, stack count S and buffer size B, initialization and processing take O(P+S+N) time and O(P+S+B) space. Each stack operation costs O(1).

The Timus statement lists C, C++ and Pascal as the allowed languages. The two Rust implementations below also received Accepted. For this problem the archive checks C++ and Rust coverage. The recorded verdicts do not establish which compilers are available for new submissions.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1220_implementation.cpp](1220_implementation.cpp) | G++ 13.2 x64 | implementation | O(P + S + N) time; O(P + S + B) fixed-capacity space | AC | 0.015 s | 540 KB | 11283689 |
| [1220_implementation.rs](1220_implementation.rs) | Rust 1.75 x64 | implementation | O(P + S + N) time; O(P + S + B) fixed-capacity space | AC | 0.031 s | 672 KB | 11329299 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1220_implementation_optimized.rs](1220_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(P + S + N) time; O(P + S + B) fixed-capacity space | AC | 0.031 s | 448 KB | 11343982 |
