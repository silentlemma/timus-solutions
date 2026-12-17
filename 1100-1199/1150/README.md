# 1150. How many times each digit appears in the page numbers from 1 to N

[Timus 1150](https://acm.timus.ru/problem.aspx?space=1&num=1150) · difficulty 249 · math

Original problem by Evgeny Bryzgalov, from the Ural Team Programming Championship, Perm, April 2001, English round.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Pages are numbered from 1 to `N`, `1 ≤ N < 10⁹`. Count how many times each
digit from 0 to 9 is written.

Time limit: 1 second. Memory limit: 64 MB.

## Input

One integer N with 1<=N<10^9.

## Output

Ten lines: the counts of zeros, ones, …, nines.

## Checking

Compare ten integer tokens in digit order from 0 to 9. Whitespace separates tokens.

## Examples

### Example 1

Input:

```
27
```

Output:

```
2
13
11
3
3
3
3
3
2
2
```

## Solution

Count every decimal position separately. For the position with weight
`p` (1, 10, 100, …), split `N` into the part above it, `high = N / (10p)`,
the digit `cur` there and the part below, `low = N mod p`. Look at the
numbers from 1 to `N` by their part above this position:

- every upper part from `0` to `high − 1` is followed by all `10p` lower
  endings, so each digit appears `p` times at this position for each of
  them;
- with the upper part equal to `high`, a digit `d < cur` appears `p` more
  times, `d = cur` appears `low + 1` more times (for the endings `0` to
  `low`), and larger digits not at all.

Zeros are different: a zero at this position is written only if some
nonzero digit stands above it, so the upper part `0` does not count. That
gives `(high − 1)·p` for the full upper parts from 1, and then `p` or
`low + 1` as above, all only when `high > 0`. There are at most nine
positions. `O(log N)`.

Pitfalls:

- leading zeros are not written, which is why zeros need the separate
  rule;
- the counts reach `9·10⁸` for `N = 999999999`, still within 32 bits;
- `N` itself is included.

## Optimized solutions

Go and Java count the same cycles using direct byte input. Go reads into a 256-byte buffer and writes through a 64-byte buffer, retrying partial writes. It stops before multiplying the place value by ten if the next place would exceed N. Java accumulates the number in a long. Both take O(log N) time and O(1) additional space.

## Language notes

Go and Java used less time and memory in these runs. With no eligible Go peer, the Go assessment rests on the algorithm and the verified implementation. No numerical rank is inferred.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1150_math.cpp](1150_math.cpp) | G++ 13.2 x64 | math | O(log N) | AC | 0.015 s | 128 KB | 11280268 |
| [1150_math.go](1150_math.go) | Go 1.14 x64 | math | O(log N) | AC | 0.031 s | 1084 KB | 11280291 |
| [1150_math.java](1150_math.java) | Java 1.8 | math | O(log N) | AC | 0.109 s | 1568 KB | 11280333 |
| [1150_math.py](1150_math.py) | Python 3.12 x64 | math | O(log N) | AC | 0.062 s | 460 KB | 11280317 |
| [1150_math.rs](1150_math.rs) | Rust 1.75 x64 | math | O(log N) | AC | 0.015 s | 236 KB | 11280335 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1150_math_optimized.java](1150_math_optimized.java) | Java 1.8 | math | O(log N) | AC | 0.078 s | 320 KB | 11308801 |
| [1150_math_optimized.go](1150_math_optimized.go) | Go 1.14 x64 | math | O(log N) time; O(1) space | AC | 0.015 s | 292 KB | 11325653 |
