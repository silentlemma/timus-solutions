# 1302. Delta-wave

[Timus 1302](https://acm.timus.ru/problem.aspx?space=1&num=1302) · difficulty 347 · math

Original problem from the Second Ural Team Student Programming Championship, Yekaterinburg, April 3–4, 1998.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

An infinite triangle is cut into unit triangles and numbered row by
row: row 1 holds cell 1, row 2 holds cells 2 to 4, row k holds the
2k − 1 cells from (k − 1)² + 1 to k², alternating triangles pointing
up and down. A step crosses an edge into a neighbouring cell (crossing
a corner does not count). Find the fewest steps from cell m to cell n,
1 ≤ m, n ≤ 10⁹.

Time limit: 1 second. Memory limit: 64 MB.

## Input

m and n.

## Output

The length of the shortest route.

## Checking

Token comparison (`judging: tokens` in `tests/tests.json`). The answer is
one integer; whitespace around it does not affect comparison.

## Examples

### Example 1

Input:

```
8 14
```

Output:

```
3
```

## Solution

The edges of the grid lie on three families of parallel lines:
horizontal ones and two families of slanted ones. Number the strips
between the lines of each family. Every cell then has three numbers:
its row r, its strip counted from the left edge and its strip counted
from the right edge. For cell n with r = ⌈√n⌉ and place
p = n − (r − 1)² in its row (1 to 2r − 1):

- left strip ⌊(p + 1) / 2⌋, right strip ⌊(2r − p + 1) / 2⌋.

Crossing an edge crosses exactly one line, so it changes exactly one
of the three numbers by 1. Hence every route is at least as long as the
sum of the three differences, and on this grid that sum can always be
reached, so

answer = |Δrow| + |Δleft| + |Δright|.

In our example, cell 8 is (3, 2, 1) and cell 14 is (4, 3, 2), so
the answer is 1 + 1 + 1 = 3.

Pitfalls:

- consecutive numbers can be far apart: k² ends one row and k² + 1
  starts the next at the other edge (tests 06 and 07);
- cells 1 and 2 touch only at a corner, so they are 2 steps apart
  (test 03);
- the row must come from an exact integer square root: the row ends
  exactly at k², and a root that is one off puts a cell in the wrong
  row.

An independent edge-neighbor graph on 60 physical rows is searched
for all 74256 start/target pairs with 1≤start<120 and 1≤target<625.
Full-size fixture answers also have actual edge-by-edge routes whose
length reaches the strip-crossing lower bound; rows are located by
integer binary search, independently of the source root calculation.

## Optimized solutions

All versions use the same three-strip distance formula. The simple
Python version uses `isqrt(n-1)+1`; the simple native versions start
from `sqrt(n-1)` and correct up/down using integer squares. None builds
the infinite board or searches it.

Optimized C++ replaces scanf with a getchar decimal parser, uses int
and a fixed std::array<int,3> instead of long long output arrays, and
computes ceil(sqrt(cell)) with one square comparison. Its paired receipts
are #11284779 `0.015 s / 132 KB` and #11310791 `0.015 s / 80 KB`.
Optimized Go replaces fmt input/output with syscall.Read/Write and fixed
64-byte input/16-byte output buffers, retrying interruptions and short
writes; its row arithmetic uses the same one-comparison ceil root.
Base #11284783 is `0.015 s / 1068 KB`, fast #11311228 `0.015 s / 292 KB`.

Optimized Rust replaces the base full-input String/value Vec and std::io
formatting with a C-runtime entry, fixed 64-byte input/16-byte output
buffers, manual decimal conversion and direct tuple coordinates. It
uses i32 arithmetic instead of the base i64 arrays: base #11284793
`0.015 s / 224 KB`, fast #11311243 `0.015 s / 56 KB`.
`1302_math_optimized.java` replaces Scanner with BufferedReader and
StringTokenizer. It computes the two rows and the three differences
directly using int locals instead of allocating two long[] coordinate
arrays. Row lookup uses sqrt(index-1) with an integer correction. Base
#11284790 is `0.109 s / 1576 KB`, fast #11324218 `0.093 s / 504 KB`.

For cell numbers up to 10⁹, required integer squares fit signed 32-bit
arithmetic and are exactly representable in double. The native fast
variants therefore retain exact row boundaries under these bounds.
Arithmetic time/state are O(1) at the specified fixed numeric limit;
reading still takes time proportional to input bytes. Simple Rust
retains input, whereas fast native buffers are bounded. All simple
files and meaningful comments remain; no new algorithm is claimed.

The saved source-bound audit admits simple Python #11284786
`0.078 s / 504 KB` by the two-rival same-compiler time limit `0.14375 s`.
Simple Java has time rank 8/16 but memory rank 12/16 and does not meet
the required memory comparison. It remains a teaching implementation;
optimized Java passes ordinary time rank 3/16 with memory below 1024 KB.
The old blanket base-admission sentence is historical and superseded.
Teaching rows carry no optimization-target stars. Both C++, both Go
and both Rust versions also pass their saved required comparisons.
The shared [criteria](../../RATING_CRITERIA.md) ignore memory below
1024 KB; all source bytes and paired Accepted measurements are unchanged.

## Language notes

These notes describe the simple implementations.

- Python uses `math.isqrt`; the other languages adjust a
  floating-point root up or down until it is exact.

Compute the three strip coordinates with bounded integer arithmetic and add their absolute differences directly. Accepted submission 11324218 took 0.093 s and used 504 KB. The simple version took 0.109 s and used 1576 KB.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1302_math.cpp](1302_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 132 KB | 11284779 |
| [1302_math.go](1302_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1068 KB | 11284783 |
| [1302_math.java](1302_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1576 KB | 11284790 |
| [1302_math.py](1302_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 504 KB | 11284786 |
| [1302_math.rs](1302_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 224 KB | 11284793 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1302_math_optimized.cpp](1302_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 80 KB | 11310791 |
| [1302_math_optimized.go](1302_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 292 KB | 11311228 |
| [1302_math_optimized.rs](1302_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 56 KB | 11311243 |
| [1302_math_optimized.java](1302_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 504 KB | 11324218 |
