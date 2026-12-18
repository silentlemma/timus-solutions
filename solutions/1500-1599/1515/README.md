# 1515. The smallest sum that no subset of banknotes can form

[Timus 1515](https://acm.timus.ru/problem.aspx?space=1&num=1515) · difficulty 215 · greedy

Original problem by Ilya Grebnov, Nikita Rybak and Dmitry Kovalioff, from Timus Top Coders: Third Challenge.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There is one banknote of each of N values (1 ≤ N ≤ 100), given in
increasing order, each from 1 to 10⁶. Find the smallest positive value
that is not the sum of some of these banknotes; a single banknote
counts as a sum.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains the integer N. The second contains N strictly increasing integer denominations.

## Output

The smallest positive integer that cannot be paid with a subset of the banknotes.

## Checking

The local checker normalizes line endings and ignores trailing whitespace. Leading spaces and extra tokens matter.

## Examples

### Example 1

Input:

```
6
1 2 5 6 9 20
```

Output:

```
4
```

## Solution

Go through the values in increasing order and keep reach, the largest
number such that every sum from 1 to reach can be paid. If the next
value d is at most reach + 1, then every sum up to reach + d can be paid
too: the sums up to reach as before, and the larger ones as d plus a
sum up to reach. If d > reach + 1, then reach + 1 cannot be paid: the
values taken so far add up to only reach, and every other value is
larger than reach + 1 by itself. The answer is reach + 1. The input is already sorted, so no sorting is needed. The time is `O(N)`
and the greedy keeps `O(1)` extra state. C++, Go and Java read the notes
as a stream; Python and Rust also store the input, using `O(N)` memory.

Pitfalls:

- the given increasing order is essential to the greedy argument; another
  sort is unnecessary (tests 05, 06 have N = 100);
- without a banknote of 1 the answer is 1 (tests 03, 06);
- the answer can be larger than every value, up to the sum of all of
  them plus one (tests 04, 05, gen2);
- the first gap ends the scan, and no later value can fill it: with 1
  and 3 the sum 2 is missing (test 07).

## Optimized solutions

Go reads the input once into a byte slice and decodes each denomination as needed. It stops the arithmetic at the first gap, although the full input is already buffered. For I input bytes the time is O(I + N) and the input storage is O(I). The greedy state needs only a running sum.

## Language notes

The result is at most 100·10⁶ + 1 and fits a signed 32-bit integer. The Go variant reduced both measured time and memory. Streaming the notes only needs constant extra space, while storing all notes or tokens takes O(N) space for bounded denominations.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1515_greedy.cpp](1515_greedy.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.015 s | 112 KB | 11307976 |
| [1515_greedy.go](1515_greedy.go) | Go 1.14 x64 | greedy | O(N) | AC | 0.031 s | 1072 KB | 11307979 |
| [1515_greedy.java](1515_greedy.java) | Java 1.8 | greedy | O(N) | AC | 0.078 s | 420 KB | 11307981 |
| [1515_greedy.py](1515_greedy.py) | Python 3.12 x64 | greedy | O(N) | AC | 0.093 s | 352 KB | 11307983 |
| [1515_greedy.rs](1515_greedy.rs) | Rust 1.75 x64 | greedy | O(N) | AC | 0.015 s | 220 KB | 11307984 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1515_greedy_parsing_optimized.go](1515_greedy_parsing_optimized.go) | Go 1.14 x64 | greedy, parsing | O(N) | AC | 0.015 s | 936 KB | 11328888 |
