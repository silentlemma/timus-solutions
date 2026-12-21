# 2065. Few distinct segment sums

[Timus 2065](https://acm.timus.ru/problem.aspx?space=1&num=2065) · difficulty 318 · constructive

Original problem by Nikita Sivukhin, prepared by Alexey Danilyuk and Nikita Sivukhin, from the Ural Regional Team Programming Contest 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Build an array of n integers with at least k distinct values such that
the sums of its contiguous segments take as few distinct values as
possible. Every value must be at most 10⁶ in absolute value. The limits
are 1 second and 64 MB.

## Input

The only line contains two space-separated integers n and k, 1 ≤ k ≤ n ≤ 500.

## Output

The n integers on one line. Any optimal array is accepted. An optimal array with every absolute value at most 10⁵ is guaranteed to exist. This is an existence guarantee, not a tighter output limit: answers may still use values up to 10⁶ in absolute value.

## Checking

A checker verifies the values and the number of distinct values and
counts the distinct segment sums, which must equal k.

## Examples

### Example 1

Input:

```
2 1
```

Output:

```
0 0
```

### Example 2

Input:

```
8 4
```

Output:

```
6 -3 3 0 0 0 0 0
```

## Solution

Every single element is a segment, so an array with k distinct values
has at least k distinct segment sums. This bound can always be reached:
take n − k + 1 zeros followed by 1, −1, 2, −2, 3, … until there are n
numbers. The zeros and the k − 1 other numbers give exactly k distinct
values.

For k = 1 all terms are zero, so 0 is the only sum. Otherwise put m = ⌊k/2⌋. Prefix sums stay in [0,m], so each segment sum (later prefix minus earlier prefix) lies in [−m,m]. For odd k this gives at most 2m + 1 = k sums. For even k, m occurs only at the last prefix, ruling out −m and leaving at most 2m = k sums. The lower bound is therefore attained in O(n) time.

In the examples, two zeros have one distinct entry and one segment sum. The second array has entry values and nonempty segment sums exactly {-3,0,3,6}. It is a reversed, scaled form of the zero-prefix construction and is also optimal.

## Optimized solutions

Both basic programs in Go and Java already compute terms directly. Go replaces fmt, bufio and strconv with system calls and manual decimal conversion, avoiding temporary number strings. Java replaces Scanner and the full output StringBuilder with fixed byte buffers and direct digit conversion.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Go** — same time, less memory.
- **Java** — less time, less memory.

## Language notes

Java flushes a 1024-byte output buffer as it fills. Go uses a fixed buffer for all 500 possible entries and handles short writes.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2065_constructive.cpp](2065_constructive.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.015 s | 112 KB | 11325631 |
| [2065_constructive.go](2065_constructive.go) | Go 1.14 x64 | constructive | O(n) | AC | 0.031 s | 1056 KB | 11294350 |
| [2065_constructive.java](2065_constructive.java) | Java 1.8 | constructive | O(n) | AC | 0.109 s | 1648 KB | 11325630 |
| [2065_constructive.py](2065_constructive.py) | Python 3.12 x64 | constructive | O(n) | AC | 0.078 s | 456 KB | 11294354 |
| [2065_constructive.rs](2065_constructive.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.015 s | 260 KB | 11325632 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2065_constructive_optimized.go](2065_constructive_optimized.go) | Go 1.14 x64 | constructive | O(n) | AC | 0.031 s | 316 KB | 11311234 |
| [2065_constructive_optimized.java](2065_constructive_optimized.java) | Java 1.8 | constructive | O(N) time; O(1) auxiliary space | AC | 0.093 s | 364 KB | 11327446 |
