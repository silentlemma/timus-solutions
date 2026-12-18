# 1330. Range sums from prefix totals

[Timus 1330](https://acm.timus.ru/problem.aspx?space=1&num=1330) · difficulty 95 · prefix_sums

Original problem by Den Raskovalov, from the Tenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

N ≤ 10 000 sensors give integer readings from −10 000 to 10 000. Answer
up to 100 000 questions: the sum of the readings of sensors i to j,
i ≤ j.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

Integer N, 1 ≤ N ≤ 10000; then N integer readings, each on its own
line and between −10000 and 10000 inclusive. Then integer Q,
0 ≤ Q ≤ 100000, followed by Q pairs with 1 ≤ i ≤ j ≤ N.

## Output

One sum per line.

## Checking

Token comparison (`judging: tokens` in `tests/tests.json`): exactly
Q integer sums in query order. Implementations print one per line;
surrounding and separating whitespace is ignored. With Q=0 there
are no answer tokens.

## Examples

### Example 1

Input:

```
6
7
-2
5
0
9
-4
4
1 6
2 5
4 4
5 6
```

Output:

```
15
12
0
5
```

## Solution

Keep before[i], the sum of the first i readings, with before[0] = 0.
The sum from i to j is then before[j] − before[i − 1], one subtraction
per question. `O(N + Q)`.

Pitfalls:

- the sums lie between −10⁸ and 10⁸, which fits a 32-bit integer;
- there may be no questions at all (test 03);
- with 100 000 questions the input and the output have to be read and
  written in large pieces to stay within 0.5 seconds.

## Optimized solutions

Optimized Python uses the same prefix sums, answering [i,j] with before[j]-before[i-1]. It parses 65536-byte blocks with split/map and carries partial numbers across block boundaries, replacing the base whole-input read and split. It retains prefix sums in a list and writes batches of at most 4096 answers, without retaining every query or the full output. Time O(N+Q); state O(N) plus bounded input/output batches.

In the optimized Python space bound, B is the fixed 65536-byte input block and S the fixed 4096-answer output batch. Neither grows with the query count. Use the shared [rating criteria](../../RATING_CRITERIA.md) and source-matched measurements in the tables.

The optimized C++ and Java solutions keep the prefix sums as 32-bit
integers, which is enough for sums between −10⁸ and 10⁸. C++ parses the
numbers and writes the answers by hand through 4 KB buffers and keeps
the sums in a static array.

The optimized Java solution reads the input in 4 KB blocks and parses it by hand instead of using `StreamTokenizer`, and writes the answers into a 4 KB byte buffer instead of building strings.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Rust implementation. Retain the archived algorithm and its integer types. Convert decimal integer tokens directly instead of calling the general string parser; negative values are accumulated with their sign so the minimum signed value remains representable. Existing input storage and algorithmic bounds are unchanged.

## Language notes

- The simple Java solution reads with `StreamTokenizer`, which handles
  the negative readings, and collects the answers in one string.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1330_prefix_sums.cpp](1330_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(N + Q) | AC | 0.125 s | 2784 KB | 11284999 |
| [1330_prefix_sums.go](1330_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(N + Q) | AC | 0.046 s | 2828 KB | 11285000 |
| [1330_prefix_sums.java](1330_prefix_sums.java) | Java 1.8 | prefix_sums | O(N + Q) | AC | 0.156 s | 7324 KB | 11303461 |
| [1330_prefix_sums.py](1330_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(N + Q) | AC | 0.156 s | 27756 KB | 11338255 |
| [1330_prefix_sums.rs](1330_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(N + Q) | AC | 0.046 s | 3736 KB | 11285004 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1330_prefix_sums_optimized.cpp](1330_prefix_sums_optimized.cpp) | G++ 13.2 x64 | prefix_sums | O(N + Q) | AC | 0.015 s | 132 KB | 11303598 |
| [1330_prefix_sums_optimized.java](1330_prefix_sums_optimized.java) | Java 1.8 | prefix_sums | O(N + Q) | AC | 0.125 s | 452 KB | 11303742 |
| [1330_prefix_sums_optimized.py](1330_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(N+Q) time; O(N+B+S) space | AC | 0.156 s | 2648 KB | 11326660 |
| [1330_prefix_sums_optimized.rs](1330_prefix_sums_optimized.rs) | Rust 1.75 x64 | prefix_sums | O(N + Q) | AC | 0.015 s | 3676 KB | 11328541 |
