# 1497. Cutting a Square

[Timus 1497](https://acm.timus.ru/problem.aspx?space=1&num=1497) · difficulty 304 · implementation

Original problem by Alexander Toropov, from the Thirteenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 14, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

An N × N grid (3 ≤ N ≤ 1000) consists of two nonempty rigid pieces, black (1) and white (0). Cells of each colour are connected through shared sides. The pieces initially form the square on an infinite flat plane. Can they move continuously in this plane until arbitrarily far apart, without overlapping or lifting either piece? Print "Yes" or "No".

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains N. Each of the next N lines contains N digits, 0 for white and 1 for black, without separators.

## Output

"Yes" or "No".

## Checking

The exact checker normalizes line endings and strips trailing whitespace. Leading whitespace, internal spaces, case and extra text remain significant.

## Examples

### Example 1

Input:

```
4
1001
1001
1111
1111
```

Output:

```
Yes
```

### Example 2

Input:

```
6
110011
110011
100001
100001
111111
111111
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

Why does rotation not help? The shared sides form one path or cycle. Indeed, removing the edges between colours from the grid graph of cells gives precisely two connected components. Restoring any one joins them, so the cut is minimal. In the planar dual it is one simple cycle (at every face the colour changes an even number of times, and any simple dual cycle already separates cells). Splitting the outer face gives the path case.

Fix white. If black can start moving continuously, take nonidentity placements tending to the initial one. Divide their translation and angle by the norm of this triple and take a convergent subsequence. The resulting nonzero infinitesimal motion cannot point into white anywhere inside a shared edge, since that would produce overlap for small displacements. A translation therefore gives a free axis as above. Otherwise the velocity at p is a nonzero constant times p − c turned by 90° for some centre c. Traverse the interface with black on the left. The normal condition says that the dot product of p − c with the forward tangent has the same weak sign everywhere. Reverse traversal if necessary to make it nonnegative. Every rightward step must then start at or to the right of the centre, and every leftward step at or to its left. After a rightward step the next horizontal step cannot go left, even after any number of vertical steps, and conversely. Likewise for vertical steps. Thus opposing edges cannot lock all four directions.

The stored-grid simple versions take O(N²) time over at most four directional scans and O(N²) matrix storage. C++ keeps a cell matrix; Go and Java keep all row strings; Rust retains the full input text and O(N) borrowed row views, rather than copying a second matrix. Simple Python retains all rows, creates a reversed row-reference list and a transposed list of N strings, then scans these views; the transpose also costs O(N²) time and storage. Its `zip` column tuples are O(N) temporary references. Whole-input readers additionally retain I input bytes, and scan state costs O(1) except for the O(N) iterators and tuple entries in Python. This differs from the O(N) row state of the streaming optimized files.

Pitfalls:

- a piece enclosed by the other can never leave (test 03, gen2);
- a one-cell hook above a white cell blocks a downward slide. In tests 05, 07 and gen4 all four directions are blocked. In test 08 each row ends with all its black cells, so the piece can still slide right.
- a staircase cut slides apart along an axis, though its edges point
  two ways (test 04, gen1).

## Optimized solutions

Each change of colour across adjacent cells blocks one direction. Track all four flags in one pass. Go compares row buffers. C++ uses SSE2 to form 16-bit masks, carrying the last bit across blocks to test horizontal changes. Previous-row masks give the vertical tests. Padding makes the final load safe and masking excludes padding bits. Time is O(N²) with O(N) row storage.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Go** — less time, less memory.
- **Python** — less time, less memory.

## Language notes

Python searches each row for 01 and 10 and intersects its colour masks with the opposite colours seen in previous rows. This needs O(N) row and bit state and O(N²) time. Java and Rust retain the grid.

Optimized Python explicitly flushes the answer before calling `os._exit(0)`. This saves shutdown work but skips normal cleanup and exit handlers. The timing includes all changes together.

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
| [1497_implementation_optimized.cpp](1497_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N²) | AC | 0.015 s | 92 KB | 11344003 |
| [1497_implementation_optimized.go](1497_implementation_optimized.go) | Go 1.14 x64 | implementation | O(N²) | AC | 0.031 s | 908 KB | 11344062 |
| [1497_bitmask_optimized.py](1497_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(n²) time; O(n) row/bit state | AC | 0.078 s | 792 KB | 11333496 |
