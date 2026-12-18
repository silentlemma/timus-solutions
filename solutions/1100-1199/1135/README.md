# 1135. Counting the turns of recruits facing each other until the row is stable

[Timus 1135](https://acm.timus.ru/problem.aspx?space=1&num=1135) · difficulty 160 · math

Original problem from the Central Russia regional quarterfinal, Rybinsk, October 17–18, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`1 ≤ N ≤ 30000` recruits stand in a row, each facing left (`<`) or right
(`>`). Every second, all pairs of neighbours facing each other (`><`)
turn around at once. Count the pair turns until nothing changes, or
print `NO` if it never stops.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains the integer N. The remaining input contains only `<`, `>` and line breaks, with exactly N direction symbols in total and at most 255 characters per line.

## Output

Print the total number of pair turns, or NO if stabilization is impossible. The proof below shows that NO never occurs on permitted input.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
6
>>><<<
```

Output:

```
9
```

## Solution

A turning pair `><` becomes `<>`. The recruits stay in their positions, but the direction symbols undergo an adjacent swap. Consider the potential equal to the number of position pairs with `>` before `<`. Every outside position has the same aggregate contribution with the two swapped symbols, because their multiset is unchanged. The pair's internal inversion disappears, so the potential decreases by exactly one in total; individual pairs of physical recruits may disappear or appear. Simultaneous turning pairs are disjoint, hence their swaps commute and the decrease equals the number of turning pairs. The nonnegative potential eventually reaches zero: a stable row has all `<` before all `>`, and any unstable row has a `><` somewhere. Thus termination is guaranteed, `NO` is never needed and the total pair turns equal the initial potential. Count it in one pass by adding the number of earlier `>` at each `<`, in O(N) time.

Let I be the input bytes read, including the header and separators.
The counting kernel processes N directions, but reading them costs
O(I), so complete work is O(I+N), not solely O(N) if blank lines or
spaces increase independently of N. Streaming C++/Go and optimized
Java/Rust use constant counters and bounded buffers (simple Java
retains a bounded-length line). Simple Python/Rust and optimized Python
read the full input, using O(I) storage, with split/join copies in
the Python base. They still count only the first N direction symbols.

Pitfalls:

- count pair turns, not elapsed seconds: test `01` has nine pair turns
  over five seconds;
- the row is split over several lines, possibly with empty ones, so read
  characters until `N` of them are found;
- the answer reaches `15000² = 2.25·10⁸`, still within 32 bits, but 64-bit
  counters cost nothing;
- the order of turns inside a second does not matter for the count.

## Optimized solutions

All versions retain the inversion invariant. Java uses a reusable four-KiB byte buffer instead of BufferedReader/decoded lines. Go uses bounded256-byte input and64-byte output storage with syscall.Read/Write, retries EINTR and partial writes, and recognizes zero-byte EOF. Rust uses C-runtime character input/output instead of retaining decoded input and Rust-formatted text. These three compact implementations use constant live working memory.

Python still reads the complete binary input, splits its header from the remainder and counts exactly N significant direction bytes with local counters. It flushes its answer before os._exit(0). This removes teardown overhead but does not make input storage constant. No implementation embeds a pregenerated sequence.

Java and Rust improve both recorded metrics; Go has equal displayed time with lower recorded memory. Python is faster in its paired receipt but consumes more memory; both Python records are below1024KB, so the shared policy assesses only time. Readable versions are retained. The complete compiler, time, memory and submission pairs appear only in the two tables.

## Language notes

C++ and the qualifying readable Go/Rust rows already cover their families without identical optimized copies. Compact Java, Go, Rust and CPython also have qualifying exact-source receipts under the shared [rating criteria](../../RATING_CRITERIA.md). Readable Java/Python remain teaching versions even if they miss the fast target. Below1024KB memory is excluded; otherwise both metrics apply.

All complete programs take O(I+N) time for I input bytes. C++/Go and compact Java/Rust stream through bounded storage; readable Java retains only a bounded physical line. Readable Python/Rust and compact Python retain full input; Python base also forms split/join copies. The answer is at most floor(N²/4)=225000000, safely within signed32bits; the implementations may use wider counters.

`tests/test_turns.py` reproducibly compares inversion counts with literal simultaneous neighbour turns for all rows of length1..8 and two hundred seeded rows of at most300 recruits. It also checks stored reference counts. Compiler-version suites separately run every generated maximum-length and line-splitting case.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1135_math.cpp](1135_math.cpp) | G++ 13.2 x64 | math | O(I+N) | AC | 0.015 s | 132 KB | 11279403 |
| [1135_math.go](1135_math.go) | Go 1.14 x64 | math | O(I+N) | AC | 0.031 s | 1100 KB | 11279405 |
| [1135_math.java](1135_math.java) | Java 1.8 | math | O(I+N) | AC | 0.125 s | 532 KB | 11279408 |
| [1135_math.py](1135_math.py) | Python 3.12 x64 | math | O(I+N) | AC | 0.078 s | 420 KB | 11279406 |
| [1135_math.rs](1135_math.rs) | Rust 1.75 x64 | math | O(I+N) | AC | 0.031 s | 248 KB | 11279409 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1135_math_optimized.java](1135_math_optimized.java) | Java 1.8 | math | O(I+N) | AC | 0.078 s | 364 KB | 11307457 |
| [1135_math_optimized.rs](1135_math_optimized.rs) | Rust 1.75 x64 | math | O(I+N) | AC | 0.015 s | 56 KB | 11325144 |
| [1135_math_optimized.go](1135_math_optimized.go) | Go 1.14 x64 | math | O(N+I) time; O(1) space | AC | 0.031 s | 332 KB | 11325651 |
| [1135_math_optimized.py](1135_math_optimized.py) | Python 3.12 x64 | math | O(I) time; O(I) space | AC | 0.062 s | 628 KB | 11326692 |
