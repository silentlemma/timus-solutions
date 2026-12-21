# 1032. Choosing numbers whose sum is a multiple of N

[Timus 1032](https://acm.timus.ru/problem.aspx?space=1&num=1032) · difficulty 302 · prefix_sums, math

Original problem from the Third Ural Collegiate Team Programming Championship, 1999.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given `N` positive integers (`1 ≤ N ≤ 10 000`, each at most 15 000, repeats
allowed), choose one or more of them whose sum is divisible by `N`. If there
is no such choice, print 0.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`, then the `N` numbers, one per line.

## Output

Print the selected count on the first line and each selected value on its own following line, in any order. If no selection exists, print 0.

## Checking

The checker requires one decimal integer per line. It verifies a positive count, the exact number of values, their available multiplicities and divisibility of the sum by N. A solution always exists by the prefix argument below.

## Examples

### Example 1

Input:

```
4
3
8
6
1
```

Output:

```
1
8
```

### Example 2

Input:

```
1
15000
```

Output:

```
1
15000
```

## Solution

**A choice always exists**, and it can even be a block of consecutive
numbers. Look at the `N + 1` prefix sums `S_0 = 0, S_1, ..., S_N` modulo
`N`. They take at most `N` different values, so by the **pigeonhole
principle** two of them are equal, `S_i ≡ S_j (mod N)` with `i < j`; then
`a_{i+1} + ... + a_j = S_j - S_i` is a multiple of `N`.

Walk through the numbers keeping the prefix sum modulo `N` and the first
position where each remainder appeared (remainder 0 at position 0). The
first repeated remainder gives the block. `O(N)`.

For basic Python the linear time bound assumes expected amortized constant-time dictionary operations. Allowing linear probes per operation gives a conservative O(N²) bound. Optimized Python indexes an array by remainder.

The simple implementations retain `O(N)` values and first-seen remainders,
including any copied witness or accumulated output. Python and Rust also
read the complete input, adding `O(I)` storage for input preparation, where
`I` is its byte length. Streaming input does not remove the `O(N)` values
needed to print the witness.

So the answer 0 is never needed.

Pitfalls:

- the remainder 0 must be "seen" at position 0, so that a prefix that is
  itself a multiple of `N` is found;
- the numbers in the output are the values, not their positions;
- `N = 1`: any single number works.

## Optimized solutions

Save the first position of each prefix remainder. A repeated remainder immediately yields the nonempty interval after the saved position through the current one. Python packs positions and values into unsigned shorts. With N≤10000 and values at most 15000, the offset positions and values fit. Zero denotes an unseen position and one represents the empty prefix. Output batches of at most 512 values limit temporary strings.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Python** — less time, less memory.
- **Java** — less time, less memory.
- **Rust** — less time, less memory.

## Language notes

Java uses buffered numeric input and output. Rust parses ASCII digits directly and accumulates the witness in a string. Both use O(N) array entries. Rust also retains the input text and Python temporarily splits one line at a time.

Optimized Python explicitly flushes the answer before calling `os._exit(0)`. This saves shutdown work but skips normal cleanup and exit handlers. The timing includes all changes together.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1032_prefix_sums.cpp](1032_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(N) | AC | 0.015 s | 232 KB | 11278431 |
| [1032_prefix_sums.go](1032_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(N) | AC | 0.031 s | 1368 KB | 11278432 |
| [1032_prefix_sums.java](1032_prefix_sums.java) | Java 1.8 | prefix_sums | O(N) | AC | 0.156 s | 944 KB | 11278435 |
| [1032_prefix_sums.py](1032_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(N) expected, O(N²) worst case | AC | 0.093 s | 2608 KB | 11278433 |
| [1032_prefix_sums.rs](1032_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(N) | AC | 0.046 s | 464 KB | 11278437 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1032_prefix_sums_optimized.py](1032_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(N) time; O(N) storage + bounded output chunk | AC | 0.078 s | 824 KB | 11344049 |
| [1032_prefix_sums_optimized.java](1032_prefix_sums_optimized.java) | Java 1.8 | prefix_sums | O(N) | AC | 0.109 s | 592 KB | 11325005 |
| [1032_prefix_sums_optimized.rs](1032_prefix_sums_optimized.rs) | Rust 1.75 x64 | prefix_sums | O(N) | AC | 0.031 s | 456 KB | 11328489 |
