# 1313. Pixels in Diagonal Order

[Timus 1313](https://acm.timus.ru/problem.aspx?space=1&num=1313) · difficulty 34 · implementation

Original problem: idea by Stanislav Vasiliev, prepared by Stanislav Vasiliev and Alexander Klepinin, from the Eighth Ural Team Student Programming Championship, Yekaterinburg, March 11–16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given an N × N image (1 ≤ N ≤ 100), print its pixels along the diagonals:
starting at the top left corner, one diagonal after another, each
diagonal from its lower left end up to its upper right end. The example
shows the order.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

An integer N, 1 ≤ N ≤ 100, then N rows of N integers from 1 through 100.

## Output

The N² numbers in diagonal order, separated by whitespace. The implementations use one line.

## Checking

Token comparison (`judging: tokens` in `tests/tests.json`): exactly N²
pixel values in the required order; surrounding/inter-token whitespace
does not affect comparison. A single line is the chosen presentation, not an extra acceptance condition.

## Examples

### Example 1

Input:

```
3
5 11 17
23 29 31
37 41 43
```

Output:

```
5 23 11 37 29 17 41 31 43
```

## Solution

Diagonal s holds the cells whose row and column add up to s, for s from
0 to 2N − 2. Walking a diagonal from its lowest cell up means taking
the row i from min(s, N − 1) down to max(0, s − N + 1), with column
s − i. `O(N²)`.

All versions retain the matrix or its token references: there is no
constant-space streaming traversal. Let I be input bytes, T retained
pixel-token bytes, Z output bytes, H longest input line and B bounded
I/O buffers. C++ uses `O(N²+B)` and streams output; simple Go uses
`O(N²+T+Z+B)`, Java `O(N²+T+Z+H+B)`. Simple Python retains split tokens, the reference grid and joined output; the raw
read buffer is released after split. Both Rust files retain their complete input
String as well as references and joined output. Their peak bound is `O(I+N²+Z+B)`,
including the temporary read/split allocation in Python. Optimized Go retains full input, fields and output:
`O(I+N²+Z+B)`. Optimized Java uses `O(N²+B)` with a byte grid and
fixed input/output buffers. Optimized Python uses O(I+N²+Z+B), including the temporary bulk read/split and packing peak. Afterwards it retains the byte grid, bounded colour table, joined diagonal texts and final Unicode answer. With ordinary bounded-width colours these are `O(N²)`.
Including input and output byte work, time is `O(I+N²+Z)`.

Pitfalls:

- the diagonals of the lower right half are shorter and stop before
  row 0, hence the max(0, s − N + 1) bound (test 04);
- N = 1 is a single pixel (test 02).

## Optimized solutions

The optimized Java solution replaces `StringTokenizer` and a String matrix with manual numeric parsing and a flat byte grid. It emits decimal digits into a 1 KB output buffer. The diagonal traversal is unchanged.

Optimized Python packs numeric pixel values into a bytearray and releases input-token objects before building the answer. Upward/right diagonal steps reduce the flat index by N-1; a C-level byte slice gathers one diagonal and a local list comprehension selects cached Unicode colour texts. Unicode join creates each diagonal, then the complete one-line answer; it avoids the per-pixel buffer descriptors needed by a large bytes join. Temporary colour references use O(N) space; diagonal texts and the final answer use O(Z). N=1 is handled separately. It performs one bulk read/split, packs through map(int, ...), and deletes the token list before preparing colour texts.

Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule.

**Go.** The base already uses Scanner, stored pixel strings and strings.Join, not fmt. This version reads all input with ioutil.ReadAll/bytes.Fields, parses only N, indexes a flat pixel-token slice and appends token bytes into one output buffer. Pixel tokens are not numerically converted; traversal is unchanged.

**Rust.** Only N switches from the general string parser to parse_integer::<usize>; valid N is positive. Pixel tokens remain borrowed &str in both versions. The full input String, nested reference grid, output reference vector and joined output remain. The generic parser's negative branch is unused for this task.

## Language notes

- Every version parses N as an integer. Only pixel values stay as text in simple Go, Java, Python, both Rust files and optimized Go. C++ and optimized Java/Python parse the pixels numerically.

The paired Rust receipts record one displayed tick less time and slightly lower memory for the optimized source. Since only the single bounded dimension conversion changes, the observations cannot isolate its effect or establish a repeatable general speedup.

Paired table comparisons with the shared time floor: Java: equal comparison time and lower recorded memory; Python: equal comparison time and lower recorded memory; Go: lower recorded time and memory. These observations support the retained roles; specialized parsing/output adds implementation detail, and individual runs do not establish repeatable causal speedups.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1313_implementation.cpp](1313_implementation.cpp) | G++ 13.2 x64 | implementation | O(N^2) | AC | 0.015 s | 244 KB | 11284904 |
| [1313_implementation.go](1313_implementation.go) | Go 1.14 x64 | implementation | O(N^2) | AC | 0.046 s | 1352 KB | 11303290 |
| [1313_implementation.java](1313_implementation.java) | Java 1.8 | implementation | O(N^2) | AC | 0.078 s | 1176 KB | 11284908 |
| [1313_implementation.py](1313_implementation.py) | Python 3.12 x64 | implementation | O(N^2) | AC | 0.046 s | 1744 KB | 11339743 |
| [1313_implementation.rs](1313_implementation.rs) | Rust 1.75 x64 | implementation | O(N^2) | AC | 0.031 s | 588 KB | 11284910 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1313_implementation_optimized.java](1313_implementation_optimized.java) | Java 1.8 | implementation | O(N^2) | AC | 0.078 s | 412 KB | 11335406 |
| [1313_implementation_optimized.py](1313_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N^2) | AC | 0.046 s | 928 KB | 11339774 |
| [1313_implementation_optimized.go](1313_implementation_optimized.go) | Go 1.14 x64 | implementation | O(N^2) | AC | 0.001 s | 1248 KB | 11328649 |
| [1313_implementation_optimized.rs](1313_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N^2) | AC | 0.015 s | 580 KB | 11328537 |
