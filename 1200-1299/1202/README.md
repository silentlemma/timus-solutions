# 1202. The shortest walk through a chain of rectangles

[Timus 1202](https://acm.timus.ru/problem.aspx?space=1&num=1202) · difficulty 442 · greedy

Original problem by Leonid Volkov, from the Ural State University Team Contest, March 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Fewer than `10⁵` rectangles on squared paper form a chain from left to right:
the first has its lower left corner at `(0, 0)`, each one starts where
the previous one ends horizontally, and every side is from 2 to 100
cells long. Where two neighbours touch, their shared border disappears. A
traveller walks along grid lines from `(1, 1)` to one cell inside the
upper right corner of the last rectangle, may not walk along any
rectangle border, and can only pass from one rectangle to the next
through the vanished part of their border. Find the length of the
shortest walk, or `-1` if there is none.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains the positive integer n, 1 ≤ n < 100000. Each of the next n lines gives integer coordinates x1 y1 x2 y2: the lower-left and upper-right corners, satisfying the chain and side-length conditions above.

## Output

The length of the shortest walk, or `-1`.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
4
0 0 3 8
3 4 6 10
6 0 9 8
9 -2 12 3
```

Output:

```
17
```

## Solution

The walk has to get from `x = 1` to `x = x2 − 1` of the last rectangle,
and it can always do so without ever stepping left, so the horizontal
part is fixed. Between rectangles `i` and `i + 1` the walk crosses the
line `x = x2ᵢ` at a whole height strictly inside both rectangles, that is
in `[max(y1) + 1, min(y2) − 1]`; if that range is empty there is no walk.
Inside a rectangle any change of height is possible on an inner vertical
line, so the vertical length is the total change of height between the
start, the chosen crossing heights and the goal.

To minimise that, move only when forced: keep the current height and, at
each border, clamp it into the allowed range. By induction the cheapest
way to stand at height `h` after border `i` costs the greedy total so far
plus `|h − greedy height|`, so the greedy choice is never worse. `O(n)`.

The native C++/Go/Java bases process one rectangle at a time, using O(1) algorithmic state and fixed input buffers. Python retains the entire parsed coordinate list, copied rectangle lists and an additional list slice: O(n) objects plus O(I) input/token storage at peak, where I is the input length. Simple Rust retains its input String, parsed coordinate vector and vector of rectangle slices: O(I + n) space. Both preserve the same O(n) greedy work. Streaming alternatives use constant algorithmic state; their input storage is O(B + L) for buffer/chunk size B and the longest token length L, not a retained list of all rectangles. With fixed-width coordinate tokens this is bounded independently of n.

Pitfalls:

- rectangles that touch along fewer than two units, or only at a corner,
  leave no crossing at all;
- rectangles may extend below zero;
- with a single rectangle the answer is just the distance from `(1, 1)`
  to the goal, and 0 for a 2×2 rectangle.

The answers were compared with a separately written solution on 400
random chains and on every test.

## Optimized solutions

`1202_greedy_optimized.py`. Keep the same shortest-path greedy clamping into each consecutive rectangle overlap. Stream four coordinates per rectangle in 4096-byte chunks, retaining only the previous vertical interval, current height and accumulated vertical motion. This removes both the integer input list and the copied rectangle list. Empty overlap returns -1 immediately; otherwise use the final rectangle’s right/top boundary exactly as before. Time O(n), auxiliary space O(B) for bounded coordinate tokens and chunk B. Flush the complete answer before the standalone interpreter exit.

Historical comparison of the earlier PyPy streaming run with the CPython base: Compared with `1202_greedy.py`: time 0.328 s → 0.203 s; memory 39384 KB → 6 920 KB.

The new C++ and Go versions preserve the same projection onto each shared-border interval. They already need only the previous rectangle, current height and accumulated vertical distance; no rectangle list is introduced. C++ replaces repeated scanf parsing with an 8192-byte reader. Go replaces bufio/fmt with bounded standard-handle input and output. Negative coordinates are parsed explicitly, and 64-bit arithmetic is retained for coordinates and path totals on the target platforms. An empty crossing interval returns −1 immediately. Time remains O(n), auxiliary storage is bounded. All ordinary sources remain. Java reuses its qualifying base; the current Python and Rust fast set uses the separately listed streaming sources.

Use the shared [rating criteria](../../RATING_CRITERIA.md) and cached exact-source evidence. Optimized C++, simple Java, current streaming CPython and streaming Rust qualify. Simple C++/Python/Rust remain unstarred teaching versions where their numerical targets are missed. Below 1024 KB compare time only; the current Python pair is CPython 0.421 s / 844 KB, while earlier PyPy 0.203 s / 6920 KB is a separate historical pair and has no current rank inferred from the old 3/15 and 8/15 snapshot. Applicable 1–10 exact-compiler samples use reference comparison with the one-tick time allowance. No separate first-place or 30%-gain rule applies.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1202_greedy_optimized.py`. Reuse the exact existing streaming source on CPython 3.12 instead of PyPy. Rectangle processing and bounded input buffering are unchanged. The new Accepted has a slower recorded time but lower memory; it passes the time-only criterion below 1024 KB. No duplicate source file is added.

Accepted #11328666 (Python 3.12 x64): **0.421 s / 844 KB**. Archived comparison: `1202_greedy_optimized.py` (PyPy 3.10 x64) — 0.203 s / 6920 KB (#11325482).

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1202_greedy_parsing_optimized.rs`. Process the rectangle chain as a stream, retaining only adjacent rectangles, the current crossing height and accumulated vertical distance. Clamping only when forced preserves the greedy optimum with constant algorithmic state. Read tokens through a bounded native byte buffer; short tokens stay inline and only long tokens allocate spill storage. Decimal conversion retains the signed bounds without keeping the full command input. This alternative retains ordinary Rust startup and cleanup with the same compact algorithmic state.

Accepted #11329005 (Rust 1.75 x64): **0.015 s / 188 KB**. Archived comparison: `1202_greedy.rs` (Rust 1.75 x64) — 0.031 s / 8696 KB (#11283565).

## Language notes

In this review, `1202_greedy_parsing_optimized.rs` only names the existing upper-coordinate index and 32-byte inline-token capacity to satisfy the structural linter. Expanding those constants reproduces the original executable text. The table preserves historical Accepted #11329005 and its paired 0.015 s / 188 KB; the current bytes require fresh exact-source Accepted in the later batch. The simple Rust source and every meaningful comment remain unchanged.

Go has no rival submissions in any compiler version, so neither Go source has a known numerical rank. The saved optimized-Go model-assisted review with manual batch-exception adjudication is a separate qualitative assessment, not independent individual proof or admission for memory reduction alone. The historical Go marker is retained without asserting a measured failure. All simple sources and Accepted pairs remain.

## Solutions

The earlier qualitative approval of `1202_greedy_optimized.go` has been individually revalidated against `1202_greedy_optimized.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1202_greedy.cpp](1202_greedy.cpp) | G++ 13.2 x64 | greedy | O(n) | AC | 0.234 s | 132 KB | 11283557 |
| [1202_greedy.go](1202_greedy.go) | Go 1.14 x64 | greedy | O(n) | AC | 0.046 s | 1088 KB | 11283561 |
| [1202_greedy.java](1202_greedy.java) | Java 1.8 | greedy | O(n) | AC | 0.14 s | 540 KB | 11283564 |
| [1202_greedy.py](1202_greedy.py) | Python 3.12 x64 | greedy | O(n) | AC | 0.328 s | 39384 KB | 11283563 |
| [1202_greedy.rs](1202_greedy.rs) | Rust 1.75 x64 | greedy | O(n) | AC | 0.031 s | 8696 KB | 11283565 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1202_greedy_optimized.cpp](1202_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(n) | AC | 0.015 s | 88 KB | 11315050 |
| [1202_greedy_optimized.go](1202_greedy_optimized.go) \* | Go 1.14 x64 | greedy | O(n) | AC | 0.046 s | 312 KB | 11315069 |
| [1202_greedy_optimized.py](1202_greedy_optimized.py) | Python 3.12 x64 | greedy | O(n) time; O(B) space | AC | 0.421 s | 844 KB | 11328666 |
| [1202_greedy_parsing_optimized.rs](1202_greedy_parsing_optimized.rs) | Rust 1.75 x64 | greedy, parsing | O(n) time; O(1) state + bounded input buffer | AC | 0.015 s | 196 KB | 11331125 |

\* Historical Go marker retained while numerical ranking is unknown; it does not establish a missed threshold. The saved source-bound qualitative review is separate and its revised statement binding needs review.
