# 1910. The Strongest Consecutive Triple

[Timus 1910](https://acm.timus.ru/problem.aspx?space=1&num=1910) · difficulty 34 · implementation

Original problem by Denis Dublennykh, from NEERC 2012, Eastern subregional contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given a sequence of positive values, find the three consecutive elements
with the largest sum. Report that sum and the 1-based position of the
middle element. The maximizing triple is guaranteed to be unique.
Limits: 1 second and 64 MB.

## Input

The first line contains n (3 ≤ n ≤ 1000). The second line contains n
space-separated integers aᵢ (1 ≤ aᵢ ≤ 10⁶).

## Output

Print the maximum sum followed by the 1-based middle position.

## Checking

Exactly two textual integer tokens in sum/position order; whitespace is flexible. The repository token comparator does not normalize leading zeros, plus signs or decimal spellings.

## Examples

```
7
3 8 2 9 10 7 1
```

```
26 5
```

## Solution

Try every section from the second to the next to last as the middle of
the three: add it to its two neighbours and keep the largest sum with
its number. The statement promises that the best triple is unique, so a
strict comparison is enough. `O(n)`; a sum is at most 3·10⁶ and fits a
32-bit integer.

Pitfalls:

- the answer is the number of the middle section, counted from 1;
- with n = 3 there is only one triple.

## Optimized solutions

**Java.** Java keeps the same rolling triple maximum. Retain only the two preceding values, add each new value, and update the best sum and the one-based middle index on a strict improvement. The stated unique maximum makes this sufficient. Every sum is at most 3000000 and fits int. Fixed byte input and raw numeric output avoid Scanner, concatenated strings and general integer formatting; the input sequence is never stored. Time O(n), auxiliary space O(1).

The optimized C++ solution does not store the sections: it reads them one by one with `scanf` and keeps only the two before the current one, which is all a triple needs.

Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule.

The optimized Java version keeps the one-pass three-value window. Unlike the retained Scanner-based basic version, it parses digits directly with a local cursor through a 4 KB refill buffer and does not retain the input sequence. It formats the positive sum and index directly into a 16-byte array and writes once. At most seven sum digits, three index digits and two separators are needed. Time is O(I+n), auxiliary space O(1).

## Language notes

The five basic sources keep the n-value sequence: C++ uses O(n), Go/Java O(n+B) for the token-reader bound B, and Python/Rust O(I+n) including physical input I. The retained C++/Java alternatives roll two previous values with fixed buffers and O(1) space. Java refills 4096 input bytes and formats both answers within a 16-byte output array. Total work is O(I+n). Strict improvement selects the promised unique maximum; n=3 has middle index 2, and the maximum triple sum 3000000 fits all integer types used.

The example has consecutive sums 13,19,21,26,18, so the answer is 26 with middle position 5. Fixed cases use stored `.out` answers. Generated cases obtain the expected pair from the simple C++ version, which scans every adjacent triple. The generator ensures a unique maximum. The manifest does not run a separate prefix-sum oracle; native programs and actual PyPy are tested by the runner.

The simple Go reader uses decimal strconv.Atoi on text tokens, avoiding fmt.Fscan base inference. It retains the array and the scan of adjacent triples.

The readable basic implementations already provide source-verified qualifying coverage for Python, Rust; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

Paired table comparisons with the shared time floor: C++: equal comparison time and lower recorded memory; Java: lower recorded time and memory. These observations support the retained roles; specialized parsing/output adds implementation detail, and individual runs do not establish repeatable causal speedups.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1910_implementation.cpp](1910_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+n) time; O(n) space | AC | 0.015 s | 192 KB | 11303319 |
| [1910_implementation.go](1910_implementation.go) | Go 1.14 x64 | implementation | O(I+n) time; O(n+B) space | AC | 0.031 s | 1084 KB | 11333015 |
| [1910_implementation.java](1910_implementation.java) | Java 1.8 | implementation | O(I+n) time; O(n+B) space | AC | 0.156 s | 2372 KB | 11303327 |
| [1910_implementation.py](1910_implementation.py) | Python 3.12 x64 | implementation | O(I+n) time; O(I+n) space | AC | 0.062 s | 452 KB | 11303331 |
| [1910_implementation.rs](1910_implementation.rs) | Rust 1.75 x64 | implementation | O(I+n) time; O(I+n) space | AC | 0.031 s | 236 KB | 11303334 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1910_implementation_optimized.cpp](1910_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+n) time; O(1) space | AC | 0.015 s | 128 KB | 11303648 |
| [1910_implementation_optimized.java](1910_implementation_optimized.java) | Java 1.8 | implementation | O(I+n) time; O(1) space | AC | 0.093 s | 324 KB | 11335180 |
