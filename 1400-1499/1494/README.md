# 1494. Checking a stack removal order

[Timus 1494](https://acm.timus.ru/problem.aspx?space=1&num=1494) · difficulty 90 · simulation

Original problem by Alex Samsonov, from the Thirteenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 14, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Balls 1, 2, …, N (1 ≤ N ≤ 100000) should be rolled into the only pocket
in this order. From time to time an inspector took the last ball that
had rolled in back out of the pocket, and in the end took out every
ball. Given the order in which the inspector took the balls out, print
"Cheater" if the balls cannot have been rolled in the right order, and
"Not a proof" otherwise.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains N. Each of the next N lines contains one ball
number, in the order the inspector took the balls out.

## Output

"Cheater" or "Not a proof".

## Checking

The repository compares the complete output after removing trailing whitespace only. Leading whitespace, changed internal spacing and extra tokens are significant; this is exact-text comparison rather than token comparison.

## Examples

### Example 1

Input:

```
4
2
1
4
3
```

Output:

```
Not a proof
```

### Example 2

Input:

```
4
3
1
4
2
```

Output:

```
Cheater
```

## Solution

The pocket is a stack: balls go in as 1, 2, …, N, and the inspector
always takes the top one. Replay it: roll the balls in order, and after
each one take out balls as long as the top of the pocket is the next
ball in the inspector's list. Waiting can never help, because a ball
that is not on top stays covered until everything above it is gone. If
the whole list is taken out this way, the order was possible. `O(N)`.

The simple versions use O(N) auxiliary algorithm storage for the observed order and a stack of at most N balls. In particular, simple Python retains its split input tokens, an ordinary integer list `taken`, and the dynamic list `pocket`; it is not a packed unsigned-array implementation. Rust also retains the full input string and parsed values. Whole-input readers retain I input bytes in addition to the O(N) entries. Every ball is pushed and popped at most once, giving O(N) time.

Pitfalls:

- a ball buried under a later one cannot come out first: 3, 4, 1, 2 is
  impossible (tests 02, 05);
- taking every ball out only at the end reverses the order, and taking
  each one out at once keeps it; both are possible (gen4, gen5);
- a single swap in a real game is usually enough to make it impossible
  (gen3).

## Optimized solutions

The optimized stack variants consume observations as they arrive, without retaining their full order. C++ uses getchar; Go uses a fixed reader and an int32 stack; Java and Rust parse fixed-size byte blocks. Each ball is pushed and popped at most once: O(N) time and O(N) stack entries. Python likewise checks each observation immediately with a preallocated list, retaining the current input line and tokens in addition to the stack. The readable versions still store the observation order and replay it.

The distinct Python packet variant stores ordered nonempty 32-bit words. A new maximum inserts the skipped consecutive balls. An older ball must be the highest set bit of the last word; removing its bit discards an empty word. Each entry packs the word index and mask, with at most 44 bits under N≤100000. No N-bit integer is copied for every observation and no empty words are scanned. Total work is O(N), with O(ceil(N/32)) packets and a fixed 4096-byte token reader. All state is computed from input, without a generated answer table.

The explicit-stack CPython and packet PyPy versions are distinct implementations with their own receipts. The tables retain the optional packet variant and its target marker; the qualifying CPython variant supplies Python coverage. Runtime measurements across interpreters do not isolate an algorithmic speedup.

## Language notes

The current exact-source audit qualifies simple Java and Rust as well as their optimized versions. The simple C++, Go and Python files remain teaching versions; qualifying optimized files cover those positions. Current admission and marker rules are the shared [rating criteria](../../RATING_CRITERIA.md), including time only below 1024 KB. The two Python optimized files have distinct stack/packet representations and their actual CPython/PyPy receipts are kept separate.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1494_simulation.cpp](1494_simulation.cpp) | G++ 13.2 x64 | simulation | O(N) | AC | 0.093 s | 1540 KB | 11287211 |
| [1494_simulation.go](1494_simulation.go) | Go 1.14 x64 | simulation | O(N) | AC | 0.062 s | 7684 KB | 11303301 |
| [1494_simulation.java](1494_simulation.java) | Java 1.8 | simulation | O(N) | AC | 0.109 s | 1300 KB | 11303468 |
| [1494_simulation.py](1494_simulation.py) | Python 3.12 x64 | simulation | O(N) | AC | 0.140 s | 15568 KB | 11287213 |
| [1494_simulation.rs](1494_simulation.rs) | Rust 1.75 x64 | simulation | O(N) | AC | 0.031 s | 2704 KB | 11287216 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1494_simulation_optimized.cpp](1494_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(N) | AC | 0.031 s | 512 KB | 11303751 |
| [1494_simulation_optimized.go](1494_simulation_optimized.go) | Go 1.14 x64 | simulation | O(N) | AC | 0.031 s | 1304 KB | 11336006 |
| [1494_simulation_optimized.java](1494_simulation_optimized.java) | Java 1.8 | simulation | O(N) | AC | 0.125 s | 844 KB | 11303752 |
| [1494_simulation_optimized.py](1494_simulation_optimized.py) | Python 3.12 x64 | simulation | O(N) time and space | AC | 0.14 s | 4160 KB | 11326685 |
| [1494_bitmask_simulation.py](1494_bitmask_simulation.py) \* | PyPy 3.10 x64 | bitmask, simulation | O(N) time; O(ceil(N/32)) packets + fixed buffer | AC | 0.171 s | 3748 KB | 11336064 |
| [1494_simulation_optimized.rs](1494_simulation_optimized.rs) | Rust 1.75 x64 | simulation | O(N) | AC | 0.015 s | 604 KB | 11303754 |

\* Accepted; this PyPy alternative does not meet the current rating target. Python coverage is provided by optimized Python implementation on CPython, which satisfies both time and memory criteria. The distinct packet implementation remains available with its own paired receipt.
