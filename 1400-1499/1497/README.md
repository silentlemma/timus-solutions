# 1497. Cutting a Square

[Timus 1497](https://acm.timus.ru/problem.aspx?space=1&num=1497) · difficulty 304 · implementation

Original problem by Alexander Toropov, from the Thirteenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 14, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

An N × N sheet of squares (3 ≤ N ≤ 1000) is cut into a black piece
(cells 1) and a white piece (cells 0), both connected through sides.
The pieces lie together on a table. Can one of them be moved far away
from the other without lifting either off the table? Print "Yes" or
"No".

Time limit: 1 second. Memory limit: 64 MB.

## Input

N, then N rows of N characters 0 and 1.

## Output

"Yes" or "No".

## Checking

The repository compares the complete output after removing trailing whitespace only. Leading whitespace, changed internal spacing and extra tokens are significant; this is exact-text comparison rather than token comparison.

## Examples

### Example 1

Input:

```
5
10001
10001
10001
11111
11111
```

Output:

```
Yes
```

### Example 2

Input:

```
5
11011
11011
10001
11111
11111
```

Output:

```
No
```

## Solution

Moving one piece away is the same as moving the other the opposite way,
so only the black piece needs to move. It can slide straight up when no
column has a white cell above a black one, and likewise for down, left
and right. A diagonal slide needs nothing more: every edge between the
pieces must face away from the motion, and then both axis slides that
make up the diagonal are free as well. So it is enough to check the four
directions, one pass over the sheet for each. `O(N²)`.

The stored-grid simple versions take O(N²) time over at most four directional scans and O(N²) matrix storage. C++ keeps a cell matrix; Go and Java keep all row strings; Rust retains the full input text and O(N) borrowed row views, rather than copying a second matrix. Simple Python retains all rows, creates a reversed row-reference list and a transposed list of N strings, then scans these views; the transpose also costs O(N²) time and storage. Its `zip` column tuples are O(N) temporary references. Whole-input readers additionally retain I input bytes, while per-direction scan state itself is O(1). This differs from the O(N) row state of the streaming optimized files.

Pitfalls:

- a piece enclosed by the other can never leave (test 03, gen2);
- a single hook, even one cell long, locks the pieces (tests 05, 07,
  gen4);
- a staircase cut slides apart along an axis, though its edges point
  two ways (test 04, gen1).

## Optimized solutions

`1497_implementation_optimized.cpp`. Keep the four monotone-direction flags. SSE2 compares sixteen cells at once and turns each row block into a bit mask; shifted masks detect horizontal transitions, the previous block contributes a carry bit, and previous-row masks detect vertical transitions. Mask the final partial block and pad the row so every vector load stays within its array. SSE2 is part of the x64 target and no AVX instruction is required. A 16 KiB input buffer replaces per-character standard I/O. Time O(N²), auxiliary storage O(N); early rejection remains.

Exact-source Accepted #11326995: 0.015 s / 92 KB. Saved G++ 13.2 sample, 2026-11-20: time rank 1/46, memory rank 1/46. Teaching sources remain unchanged.

`1497_implementation_optimized.cpp` and `1497_implementation_optimized.go`, specifically, test all four directions in one row-wise pass while retaining O(N) row state. Horizontal transitions rule out one horizontal direction; vertical transitions do the same for the vertical axis. Four flags track the remaining directions. The C++ file uses the SIMD row masks described above; Go uses its own row buffers. The simple C++/Go files retain the matrix and perform directional scans instead. Simple Java and Rust also use a stored-grid test; simple Python materializes transpose/reverse views. Language names alone therefore do not identify a one-pass algorithm or its memory bound.

## Language notes

The current exact-source audit qualifies simple Go, Java and Rust, so they are reused without duplicate files. Simple Python does not meet the current fast-set threshold; `1497_bitmask_optimized.py` supplies Python coverage while the readable stored-grid source remains. C++ coverage comes from its optimized file. Current admission and any markers follow the shared [rating criteria](../../RATING_CRITERIA.md), with time only below 1024 KB and the specified reference rule for small cohorts; there is no separate language-first-place target.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1497_bitmask_optimized.py`. Scan each binary row once. Byte searches test horizontal inversions; column bitmasks detect vertical inversions against earlier rows. The same four possible directions are checked in O(n²) time with O(n) row/bit state instead of a retained matrix. The standalone program flushes both output streams before os._exit(0), avoiding interpreter teardown after the complete answer has been written. This changes process shutdown, not the mathematical algorithm; the simple version remains available.

Accepted #11328775 (Python 3.12 x64): **0.093 s / 832 KB**. Archived comparison: `1497_implementation.py` (Python 3.12 x64) — 0.109 s / 4276 KB (#11287235).

Pending exact-source revalidation: `1497_bitmask_optimized.py` now names existing numeric constants required by the structural linter. Numeric values, branch conditions and algorithms are unchanged. Accepted #11328775 and the table measurements belong to the preceding source bytes. Coverage statements for that file describe that prior Accepted revision; this version needs a new Accepted before its measurements and coverage can be confirmed.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1497_implementation.cpp](1497_implementation.cpp) | G++ 13.2 x64 | implementation | O(N^2) | AC | 0.031 s | 868 KB | 11287233 |
| [1497_implementation.go](1497_implementation.go) | Go 1.14 x64 | implementation | O(N^2) | AC | 0.046 s | 2192 KB | 11287234 |
| [1497_implementation.java](1497_implementation.java) | Java 1.8 | implementation | O(N^2) | AC | 0.109 s | 2952 KB | 11287236 |
| [1497_implementation.py](1497_implementation.py) | Python 3.12 x64 | implementation | O(N^2) | AC | 0.109 s | 4276 KB | 11287235 |
| [1497_implementation.rs](1497_implementation.rs) | Rust 1.75 x64 | implementation | O(N^2) | AC | 0.031 s | 2116 KB | 11287237 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1497_implementation_optimized.cpp](1497_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N²) | AC | 0.015 s | 92 KB | 11326995 |
| [1497_implementation_optimized.go](1497_implementation_optimized.go) | Go 1.14 x64 | implementation | O(N²) | AC | 0.031 s | 904 KB | 11310460 |
| [1497_bitmask_optimized.py](1497_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(n²) time; O(n) row/bit state | AC | 0.078 s | 792 KB | 11333496 |
