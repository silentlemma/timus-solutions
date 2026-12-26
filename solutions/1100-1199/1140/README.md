# 1140. The shortest way back to the centre of a hexagonal grid after a walk

[Timus 1140](https://acm.timus.ru/problem.aspx?space=1&num=1140) · difficulty 383 · geometry

Original problem from the Central Russia regional quarterfinal, Rybinsk, October 17–18, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A walk starts at the central cell of a hexagonal grid. Three adjacent-cell directions are named X, Y and Z, with Y between X and Z. The walk has at most 32000 straight segments, each specified by a direction and a nonzero signed integer length. A negative length reverses the direction. Every visited cell stays within 100 steps of the centre. Construct a shortest route from the final cell back to the centre.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains integer n (1 ≤ n ≤ 32000). Each of the next n lines contains a direction X, Y or Z and a nonzero signed integer length, separated by one space.

## Output

Print the integer number of return segments m ≥ 0 on the first line. Print one segment per following line, as a direction and a nonzero signed integer length separated by one space.

## Checking

Any shortest route is accepted. The local semantic checker parses whitespace-separated tokens, checks the segment count, directions and nonzero lengths, verifies that the route reaches the centre and that its total length is the hexagonal distance. It tolerates alternative whitespace and does not enforce the required contest line layout. Submitted solutions still print the count and one segment per line as specified above.

## Examples

### Example 1

Input:

```
5
X 4
Z -2
Y -1
X -2
Z 1
```

Output:

```
2
X -1
Z 2
```

## Solution

On a hexagonal grid the middle direction is the sum of the other two: one
step along `Y` lands on the same cell as one step along `X` followed by
one along `Z`. So add up the lengths per direction and write the end of
the walk as `a·X + b·Z` with `a = X + Y` and `b = Z + Y`. A way back that
has signed length `−m` along `Y` needs `a − m` along `X` and `b − m` along `Z`,
backwards, and has `|a − m| + |m| + |b − m|` steps. A sum of distances
from `m` to the points `a`, `0` and `b` is smallest at their median, so
take `m` as the median of `a`, `0` and `b` and print the nonzero parts of
`X −(a − m)`, `Y −m`, `Z −(b − m)`. `O(n)`.

The median computation uses O(1) scalar state. Let I be the input bytes and B the input buffer size. C++, Java and both Go implementations stream records using O(B) auxiliary space for the bounded numeric tokens. Basic Python and the sole retained Rust version also retain O(I) input text or tokens. Optimized Python keeps one bounded input block and an unfinished token instead of the full input, using O(B) space under the stated numeric bounds. At most three return segments are emitted. Reading takes O(I) time; under ordinary bounded-width records this is O(n), as shown in the tables.

Pitfalls:

- when `a` and `b` have the same sign, part of the way goes along `Y`;
  when their signs differ, `m = 0` and `Y` is not used;
- segments of length zero are not allowed, so they are dropped, and the
  answer can be `0` segments;
- the input must contain at least one segment even when it ends at the
  centre (test 03); mode 1 of the generator uses a cancelling pair when
  a small requested size would otherwise produce an empty input route;
- several shortest routes may exist, any one is accepted.

The answers were checked by the checker on every test and on 1200 random
walks; the distance formula in the checker was compared with a
breadth-first search over all cells within 100 of the centre.

## Optimized solutions

The optimized Go implementation keeps the median construction. It stores the three directional totals in one three-element integer array, computes the median of a, 0 and b by clamping zero to the interval between a and b, and uses Scanner/ScanWords with direct conversion and a small byte output buffer. The optimized Python source reads os.read chunks while carrying only an unfinished token between them. It still accumulates the X, Y and Z totals in a dictionary, derives the two coordinates and sorts (a, 0, b) for the median. Byte keys and a flushed process exit reduce implementation overhead; the geometric algorithm is unchanged. Every output omits zero-length segments. The separate slower Rust streaming alternative remains in the private archive.

## Language notes

The readable basic implementations qualify in all five language families. The separate optimized Go and Python implementations retain the same recorded time as their basic counterparts while using less memory. Both retained optimized rows are compared using paired measurements from their exact Accepted sources. Apply the shared [rating criteria](../../../docs/RATING_CRITERIA.md), including sparse cohorts, the time tick and memory exemption strictly below 1024 KB.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1140_geometry.cpp](1140_geometry.cpp) | G++ 13.2 x64 | geometry | O(n) | AC | 0.015 s | 172 KB | 11345801 |
| [1140_geometry.go](1140_geometry.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.031 s | 1396 KB | 11345803 |
| [1140_geometry.java](1140_geometry.java) | Java 1.8 | geometry | O(n) | AC | 0.109 s | 772 KB | 11345802 |
| [1140_geometry.py](1140_geometry.py) | Python 3.12 x64 | geometry | O(n) | AC | 0.078 s | 920 KB | 11345804 |
| [1140_geometry.rs](1140_geometry.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.031 s | 348 KB | 11345805 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1140_geometry_optimized.go](1140_geometry_optimized.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.031 s | 908 KB | 11311067 |
| [1140_geometry_implementation_optimized.py](1140_geometry_implementation_optimized.py) | Python 3.12 x64 | geometry, implementation | O(n) | AC | 0.078 s | 804 KB | 11345807 |
