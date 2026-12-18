# 1249. Are all dark regions rectangles?

[Timus 1249](https://acm.timus.ru/problem.aspx?space=1&num=1249) · difficulty 221 · implementation

Original problem by Nikita Shamgunov and Leonid Volkov, from the Ural State University Open Team Contest, March 15, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given an `N × M` binary image with at most 3000 rows and 3000 columns, decide whether every side-connected component of 1s is an axis-aligned filled rectangle. Cells touching only at a corner are not connected. Time limit: 2.5 seconds. Memory limit: 4 MB.

## Input

The first line gives the integers N and M. Each of the next N lines contains M space-separated zeros or ones.

## Output

Print `Yes` if every component is a filled rectangle; otherwise print `No`.

## Checking

Compare output tokens: `Yes` or `No`, with the indicated capitalization. Whitespace formatting is insignificant.

## Examples

### Example 1

Input:

```
2 3
1 1 1
1 0 1
```

Output:

```
No
```

### Example 2

Input:

```
3 4
1 1 0 1
1 1 0 1
0 0 0 1
```

Output:

```
Yes
```

## Solution

A 2 × 2 window with exactly three dark cells belongs to one component,
but that component cannot be a filled rectangle. Conversely, the boundary
of a side-connected component that does not fill a rectangle has an inward
corner, including around a hole. That corner gives a 2 × 2 window with
three dark cells. Thus it suffices to reject exactly these windows.

Keep adjacent rows and test each 2×2 window as its last cell arrives. Native readable versions test the cells explicitly; Python represents a row by an integer bitmask. Reading costs O(NM); row state is O(M) entries natively or O(M) bits in Python plus its current line. A maximum 3000×3000 byte-per-pixel image takes 9000000 bytes and exceeds 4 MiB; smaller images can fit, and even the maximum bit-packed bitmap can fit. Thus full-image storage is not unconditionally impossible: streaming avoids the worst unpacked-input storage. Corner-only contact does not connect components.

Equivalently, two maximal dark runs in adjacent rows that overlap must have the same endpoints. If they differ, a boundary column of the overlap next to an unmatched column forms a forbidden window with that neighbour. Thus every connected chain of overlapping runs stacks identical intervals and fills its bounding rectangle.

Basic Python aligns the four cells of each window by shifting a copy of each row right by one. XOR of the four masks selects odd counts, either one or three. A second mask requires two dark cells in one row or at least one in each row. Intersecting the masks leaves exactly three. The column test below uses fewer bitwise operations for the same condition.

## Optimized solutions

Let B mark columns dark in both rows (AND) and S those dark in just one (XOR). A forbidden window has one column of each type. The mask (B & (S >> 1)) | (S & (B >> 1)) checks both orders. Python processes a whole row as one integer after removing spaces. C++ checks 64 columns at once and carries two flags across word boundaries. Go reads chunks directly into byte rows and tests adjacent cells.

## Language notes

Reading still takes O(NM) time. C++ needs O(⌈M/64⌉) words, Python O(M) bits plus the current line and Go O(M) bytes plus a fixed buffer. The Go measurements tie on time and favour the buffered version on memory.

Both C++ and Python used less time and memory than their respective basic versions.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1249_implementation.cpp](1249_implementation.cpp) | G++ 13.2 x64 | implementation | O(N M) | AC | 0.562 s | 188 KB | 11331141 |
| [1249_implementation.go](1249_implementation.go) | Go 1.14 x64 | implementation | O(N M) | AC | 0.062 s | 1052 KB | 11331015 |
| [1249_implementation.java](1249_implementation.java) | Java 1.8 | implementation | O(N M) | AC | 0.125 s | 476 KB | 11331046 |
| [1249_implementation.py](1249_implementation.py) | Python 3.12 x64 | implementation | O(N M) | AC | 0.218 s | 1532 KB | 11283970 |
| [1249_implementation.rs](1249_implementation.rs) | Rust 1.75 x64 | implementation | O(N M) | AC | 0.046 s | 216 KB | 11331109 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1249_implementation_optimized.cpp](1249_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N M) | AC | 0.078 s | 132 KB | 11341743 |
| [1249_implementation_optimized.py](1249_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N M) | AC | 0.203 s | 1496 KB | 11341737 |
| [1249_implementation_parsing_optimized.go](1249_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(N M) time; O(M) row state + bounded input buffer | AC | 0.062 s | 816 KB | 11331016 |
