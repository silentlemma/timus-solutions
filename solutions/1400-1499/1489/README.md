# 1489. Points on a Parallelepiped

[Timus 1489](https://acm.timus.ru/problem.aspx?space=1&num=1489) · difficulty 384 · geometry

Original problem by Vladislav Isenbaev and Alexander Toropov, from the Thirteenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 14, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A box A × B × C (1 ≤ A, B, C ≤ 1000) is cut out as a cross-shaped net:
a column of width A at x from C to C + A holding, from the bottom up,
faces of heights B, C, B and C, and two C × B flaps on either side of
the third face. Two different points of the net, with two decimals,
are marked. Find the distance between them once the box is folded,
within 10⁻⁶.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains integers A, B and C. The second and third lines contain the two distinct points as x y, with exactly two digits after each decimal point. Both points lie on the described net.

## Output

The distance.

## Checking

Repository tests compare numeric tokens with |actual-reference| <= 0.000001·max(1,|reference|), reject nonfinite values, and compare nonnumeric tokens exactly.

## Examples

### Example 1

Input:

```
3 4 2
3.00 8.00
3.00 2.00
```

Output:

```
2.0000000000000000
```

## Solution

Put the third face of the column on the floor: its corner (C, B + C)
goes to the origin, and a point (x, y) of it to (x − C, y − B − C, 0).
The four side faces fold up from it along shared edges, so a point keeps
its distance from that edge as its height:

- the left flap gives (0, y − B − C, C − x), the right flap
  (A, y − B − C, x − C − A);
- the face below the floor gives (x − C, 0, B + C − y), the one above it
  (x − C, B, y − 2B − C);
- the bottom face of the column folds via the face below the floor to
  become the lid: (x − C, B − y, C).

Points on a shared edge get the same position from either face. The
answer is the straight-line distance between the two positions.
Reading the coordinates in hundredths keeps the faces exact. `O(1)`.

Pitfalls:

- the distance is straight through the box, not along its surface
  (tests 01, 03);
- two different points of the net can be glued into one point of the
  box, and the answer is then 0 (tests 02, 05);
- the far ends of the column and of the flaps all become edges of the
  lid or of the side faces (tests 04, 05).

## Optimized solutions

Java parses signed coordinates directly into integer hundredths, padding zero or one fractional digit, and applies the same six face-folding formulas. Face selection, scaled coordinates and squared distance are exact integer operations; the squared distance fits in long. Square root, division by the coordinate scale and multiplication by the output scale use double. Math.round then produces integer units for a direct twelve-decimal formatter. Go likewise keeps face selection and squared-distance arithmetic exact in integer hundredths, then uses floating point for square root, output scaling and rounding before its fixed eight-decimal formatter. Its direct standard-handle reads and writes retry interrupted calls and complete partial writes. Python retains the geometric algorithm and flushes both output streams before os._exit to avoid interpreter teardown after the full answer is written. All implementations use constant space on the fixed input domain. The retained optimized runs improve time, or tie time with less memory, over their corresponding basic versions; individual runs do not establish repeatable gains.

## Language notes

Basic C++ and Rust already provide qualifying coverage. Python has a distinct qualifying optimization and keeps its readable base. Basic Java remains for teaching; its optimized implementation supplies qualifying coverage. Go has no eligible numerical peers and uses an explicit algorithm approval for the exact optimized source against the Accepted C++ reference. Its numerical rank stays unknown and is not invented. The table keeps each source's time and memory together. Apply the shared [rating criteria](../../../docs/RATING_CRITERIA.md), including sparse cohorts, the time tick and memory exemption strictly below 1024 KB.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1489_geometry.cpp](1489_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 208 KB | 11287173 |
| [1489_geometry.go](1489_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.046 s | 1120 KB | 11287175 |
| [1489_geometry.java](1489_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.125 s | 1892 KB | 11287179 |
| [1489_geometry.py](1489_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.093 s | 572 KB | 11287178 |
| [1489_geometry.rs](1489_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.015 s | 256 KB | 11287180 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1489_geometry_optimized.go](1489_geometry_optimized.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.046 s | 284 KB | 11311209 |
| [1489_geometry_optimized.java](1489_geometry_optimized.java) | Java 1.8 | geometry | O(1) | AC | 0.109 s | 384 KB | 11327529 |
| [1489_geometry_optimized.py](1489_geometry_optimized.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.078 s | 896 KB | 11328558 |
