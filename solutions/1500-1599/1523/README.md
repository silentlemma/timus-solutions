# 1523. K-inversions

[Timus 1523](https://acm.timus.ru/problem.aspx?space=1&num=1523) · difficulty 296 · fenwick

Original problem by Dmitry Gozman, from Dmitry Gozman Contest 1 at the Petrozavodsk Winter Training Camp, January 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given a permutation a1, …, an of 1 … n (1 ≤ n ≤ 20000), count its
k-inversions (2 ≤ k ≤ 10): index sequences i1 < i2 < … < ik with
ai1 > ai2 > … > aik. Print the count modulo 10⁹.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains n and k. The second contains the n integers of the permutation in order.

## Output

The number of k-inversions modulo 10⁹.

## Checking

Repository tests compare the complete text after stripping trailing whitespace only. Output the residue as one decimal integer. Leading whitespace, internal line changes and extra tokens are significant.

## Examples

### Example 1

Input:

```
4 2
3 1 4 2
```

Output:

```
3
```

### Example 2

Input:

```
6 4
6 5 4 3 2 1
```

Output:

```
15
```

## Solution

Let ends[i] count the decreasing subsequences of length L that end at position
i; for L = 1 it is 1 everywhere. A subsequence of length L + 1 ending at i is a
subsequence of length L ending at some earlier position p with ap > ai, followed
by i. So each level is one pass from left to right with a Fenwick tree
over the values: query the sum over values above ai, then add ends[i]
at ai. Counting values from the top turns "above" into a prefix. k − 1
passes give `O(n·k·log n)`.

Pitfalls:

- k can exceed the length of the longest decreasing subsequence, or even n, and
  then the answer is 0 (tests 04, 05, gen3);
- the counts grow like C(20000, 10), so reduce them modulo 10⁹ as
  they are added (gen2, gen5).

## Optimized solutions

Use one array for the counts. Save the old value before writing the new layer. Query earlier positions with larger values, then insert the saved count into the Fenwick tree. Inserting the new count would mix lengths. Clear the tree between layers. Live storage is O(n).

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Java** — same time, less memory.
- **Rust** — same time, less memory.
- **Go** — same time, less memory.

## Language notes

The optimized native programs use 32-bit residues. Go keeps 32-bit coordinates and a bounded input buffer. Basic Python keeps two count layers. Whole-input readers in Python and Rust add O(I) storage for I input bytes.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1523_fenwick.cpp](1523_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(n * k * log n) | AC | 0.031 s | 580 KB | 11344043 |
| [1523_fenwick.go](1523_fenwick.go) | Go 1.14 x64 | fenwick | O(n * k * log n) | AC | 0.031 s | 4556 KB | 11344044 |
| [1523_fenwick.java](1523_fenwick.java) | Java 1.8 | fenwick | O(n * k * log n) | AC | 0.093 s | 3516 KB | 11344040 |
| [1523_fenwick.py](1523_fenwick.py) | Python 3.12 x64 | fenwick | O(n * k * log n) | AC | 0.656 s | 5124 KB | 11344045 |
| [1523_fenwick.rs](1523_fenwick.rs) | Rust 1.75 x64 | fenwick | O(n * k * log n) | AC | 0.015 s | 1284 KB | 11344046 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1523_fenwick_optimized.cpp](1523_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(NK log N) | AC | 0.015 s | 192 KB | 11309407 |
| [1523_fenwick_optimized.java](1523_fenwick_optimized.java) | Java 1.8 | fenwick | O(NK log N) | AC | 0.093 s | 620 KB | 11344048 |
| [1523_fenwick_optimized.rs](1523_fenwick_optimized.rs) | Rust 1.75 x64 | fenwick | O(NK log N) | AC | 0.015 s | 468 KB | 11344050 |
| [1523_implementation_parsing_optimized.go](1523_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(n * k * log n) | AC | 0.031 s | 1052 KB | 11344041 |
