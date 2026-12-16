# 1656. Arrange heights with central peaks in every row and column

[Timus 1656](https://acm.timus.ru/problem.aspx?space=1&num=1656) · difficulty 206 · constructive

Original problem by Vladimir Yakovlev (idea by Magaz Asanov), from the NEERC 2008 Eastern Subregional Quarterfinal.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Arrange n² soldiers of given heights in an n × n square so that in every
row and every column the tallest stands in the middle and heights never
grow from the middle towards either end.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains odd integer n, 3≤n≤9. Each of the next n² lines contains one integer height from 170 to 200 inclusive. Equal heights are allowed.

## Output

The square, n rows of n heights. Any valid arrangement is accepted.

## Checking

The repository uses `judging: checker`, accepting any arrangement with the exact input multiset and the required row/column inequalities. The checker splits output into exactly n² digit-only integer tokens and groups them in row-major order; it does not enforce physical line breaks. Leading zeros are accepted after integer conversion, but plus/minus signs and decimal points are rejected by the digit-only test. Empty, extra, missing or changed-height output fails. Equal heights and nonsymmetric mirror positions are legal: on each side separately, values must never increase with distance from that row/column centre. The reference-output argument is unused. The displayed arrangement is one example.

## Examples

### Example 1

Input:

```
3
178
170
177
171
176
172
175
173
174
```

Output:

```
173 177 172
176 178 175
171 174 170
```

## Solution

Rank the cells by the pair (nearer, farther) of their distances from the
centre row and the centre column, and give the tallest soldiers to the
lowest ranks. Along a row at distance a from the centre, a cell at
distance b has rank (b, a) while b < a and (a, b) from then on: either
way the rank grows as b grows, so on each side of the middle the heights
never increase outwards. Columns are the same by symmetry. Cells with
equal rank are mirror images, never on the same side of one line.
`O(n² log n)`; Go’s stable sort: `O(n² log² n)`.

Pitfalls:

- "never grow towards the ends" allows equal heights (test 02);
- many arrangements are valid, so a checker verifies the rules and the
  set of heights.

The checker compares the sorted height lists with multiplicities and tests adjacent heights on both sides of each row and column. Transitivity then gives every required inequality.

## Optimized solutions

Count the H=31 possible heights and consume the tallest remaining soldier at each step. C++ and Java enumerate the cells of each rank by reflection and transposition. Skip duplicate signs for zero offsets and duplicate transpositions for equal distances. Every cell appears once and the height pointer decreases at most H times, giving O(n²+H) time. Rust instead scans all n² cells for each of O(n²) ranks, taking O(n⁴+H) time. These variants store the grid and the histogram, O(n²+H) space with n≤9.

## Language notes

Go keeps the stable cell sort and uses specialized I/O. Python uses the direct sorting solution. The sorting versions use O(n²) space. C++ saved memory at equal time. Go, Java and Rust recorded lower time and memory. The small fixed grid makes the repeated Rust scans practical despite their higher asymptotic cost.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1656_constructive.cpp](1656_constructive.cpp) | G++ 13.2 x64 | constructive | O(n² log n) | AC | 0.001 s | 180 KB | 11308831 |
| [1656_constructive.go](1656_constructive.go) | Go 1.14 x64 | constructive | O(n² log² n) | AC | 0.031 s | 1152 KB | 11288581 |
| [1656_constructive.java](1656_constructive.java) | Java 1.8 | constructive | O(n² log n) | AC | 0.156 s | 4188 KB | 11288583 |
| [1656_constructive.py](1656_constructive.py) | Python 3.12 x64 | constructive | O(n² log n) | AC | 0.046 s | 436 KB | 11308832 |
| [1656_constructive.rs](1656_constructive.rs) | Rust 1.75 x64 | constructive | O(n² log n) | AC | 0.031 s | 220 KB | 11308833 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1656_constructive_optimized.cpp](1656_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(n²+H) | AC | 0.001 s | 108 KB | 11308068 |
| [1656_constructive_optimized.java](1656_constructive_optimized.java) | Java 1.8 | constructive | O(n²+H) | AC | 0.078 s | 472 KB | 11308073 |
| [1656_constructive_sorting_optimized.rs](1656_constructive_sorting_optimized.rs) | Rust 1.75 x64 | constructive, sorting | O(n⁴+H) time; O(n²+H) space | AC | 0.001 s | 44 KB | 11325532 |
| [1656_constructive_parsing_optimized.go](1656_constructive_parsing_optimized.go) | Go 1.14 x64 | constructive, parsing | O(n² log² n) | AC | 0.015 s | 980 KB | 11328887 |
