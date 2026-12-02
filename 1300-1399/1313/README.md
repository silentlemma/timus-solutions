# 1313. Pixels in Diagonal Order

[Timus 1313](https://acm.timus.ru/problem.aspx?space=1&num=1313) · difficulty 34 · implementation

Original problem: idea by Stanislav Vasiliev, prepared by Stanislav Vasiliev and Alexander Klepinin, from the Eighth Ural Team Student Programming Championship, Yekaterinburg, March 11–16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current Java source-matched Accepted.** `1313_implementation_optimized.java` — #11335406: 0.078 s / 412 KB. The comment clarification is included in the verified bytes. Executable code and readable base implementations are preserved.

**Historical Java Accepted before this comment move.** The optimized Java source, including its corrected
parser comment, is verified by #11335076: 0.125 s / 384 KB. The executable
code is unchanged. Earlier #11303592 (0.093 s / 392 KB) belongs to the source
before the comment correction and remains a separate historical measurement.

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
fixed input/output buffers. Optimized Python uses `O(N²+H+Z+B)`
with a byte grid, current line/split words, bounded colour table and
byte answer. With ordinary bounded-width colours these are `O(N²)`.
Including input and output byte work, time is `O(I+N²+Z)`.

Pitfalls:

- the diagonals of the lower right half are shorter and stop before
  row 0, hence the max(0, s − N + 1) bound (test 04);
- N = 1 is a single pixel (test 02).

## Optimized solutions

**Historical Java measurements.** The optimized Java solution replaces `StringTokenizer` and a String
matrix with manual numeric parsing and a flat byte grid. It emits
decimal digits into a 1 KB output buffer. Paired exact Accepted:
base #11284908 `0.078 s / 1176 KB`; optimized #11303592
`0.093 s / 392 KB`. Memory decreases, but this recorded run is slower.
The diagonal traversal is unchanged.

Optimized Python uses a bytearray grid, constructs each colour's text
once and builds a byte answer. Paired exact Accepted: base #11284907
`0.046 s / 1892 KB`; optimized #11303739 `0.062 s / 484 KB`.
This recorded run uses less memory and more time.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1313_implementation_optimized.go`. The base already uses Scanner,
stored pixel strings and strings.Join, not fmt. This version reads all
input with ioutil.ReadAll/bytes.Fields, parses only N, indexes a flat
pixel-token slice and appends token bytes into one output buffer.
Pixel tokens are not numerically converted; traversal is unchanged.

Accepted #11328649 (Go 1.14 x64): **0.001 s / 1248 KB**. Archived comparison: `1313_implementation.go` (Go 1.14 x64) — 0.046 s / 1352 KB (#11303290).

`1313_implementation_optimized.rs`. Only N switches from the general
string parser to parse_integer::<usize>; valid N is positive. Pixel
tokens remain borrowed &str in both versions. The full input String,
nested reference grid, output reference vector and joined output remain.
The generic parser's negative branch is unused for this task.

Accepted #11328537 (Rust 1.75 x64): **0.015 s / 580 KB**. Archived comparison: `1313_implementation.rs` (Rust 1.75 x64) — 0.031 s / 588 KB (#11284910).

## Language notes

- Every version parses N as an integer. Only pixel values stay as text
  in simple Go, Java, Python, both Rust files and optimized Go. C++
  and optimized Java/Python parse the pixels numerically.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1313_implementation.cpp](1313_implementation.cpp) | G++ 13.2 x64 | implementation | O(N^2) | AC | 0.015 s | 244 KB | 11284904 |
| [1313_implementation.go](1313_implementation.go) | Go 1.14 x64 | implementation | O(N^2) | AC | 0.046 s | 1352 KB | 11303290 |
| [1313_implementation.java](1313_implementation.java) | Java 1.8 | implementation | O(N^2) | AC | 0.078 s | 1176 KB | 11284908 |
| [1313_implementation.py](1313_implementation.py) | Python 3.12 x64 | implementation | O(N^2) | AC | 0.046 s | 1892 KB | 11284907 |
| [1313_implementation.rs](1313_implementation.rs) | Rust 1.75 x64 | implementation | O(N^2) | AC | 0.031 s | 588 KB | 11284910 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1313_implementation_optimized.java](1313_implementation_optimized.java) | Java 1.8 | implementation | O(N^2) | AC | 0.078 s | 412 KB | 11335406 |
| [1313_implementation_optimized.py](1313_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N^2) | AC | 0.062 s | 484 KB | 11303739 |
| [1313_implementation_optimized.go](1313_implementation_optimized.go) | Go 1.14 x64 | implementation | O(N^2) | AC | 0.001 s | 1248 KB | 11328649 |
| [1313_implementation_optimized.rs](1313_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N^2) | AC | 0.015 s | 580 KB | 11328537 |
