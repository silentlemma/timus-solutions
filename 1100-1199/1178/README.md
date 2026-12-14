# 1178. Pairing up cities with straight roads that do not cross

[Timus 1178](https://acm.timus.ru/problem.aspx?space=1&num=1178) · difficulty 151 · geometry

Original problem by Pavel Atnashev, from the Third USU Personal Programming Contest, Ekaterinburg, February 16, 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There is an even number `N ≤ 10000` of cities at integer points with
coordinates up to `10⁹` in absolute value, no three on one line. Join
them in pairs by straight roads, each city in exactly one road, so that no
two roads cross.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`, then `N` lines, each with the two coordinates of a city.

## Output

Cities are numbered 1 through N in input order: city i is the ith coordinate pair. Output these original identifiers; sorting the cities does not renumber them.

`N/2` lines, each with the numbers of the two cities a road joins.

## Checking

Any plan is accepted if it pairs every city exactly once and no two roads
meet; the checker compares the roads whose x-ranges overlap.

The checker requires exactly N/2 road lines, with two ASCII decimal city indices on each line. Horizontal whitespace and trailing whitespace are allowed; merging roads onto one line or splitting one road across lines is rejected. It then verifies the permutation and nonintersection conditions.

## Examples

### Example 1

Input:

```
6
0 5
3 4
5 0
0 -5
-3 -4
-5 0
```

Output:

```
6 5
4 1
2 3
```

## Solution

Sort the cities by `x` and join the first with the second, the third
with the fourth, and so on. Each road then lies in its own vertical strip
between the `x` of its ends, and the strips of different roads overlap at
most in one border line. On that line each road has only an end, and the
ends are different cities, so the roads do not meet there. A road can be
vertical when its two cities share `x`, but then no other city lies on
that line, as no three cities are on one line. So no two roads meet.
`O(N log N)`.

Pitfalls:

- ties on `x` need no special care, though the solutions break them by
  `y` to make the output reproducible;
- coordinates reach `10⁹` and fit in 32-bit integers; the solution
  only compares them.

Every printed plan passed the checker on all tests, including ten
thousand cities on conics with many shared `x` values.

All versions retain O(N) city coordinates/indices or packed keys, plus sort workspace. Basic Java/Python/Rust retain full input O(I); output strings/lines can add O(N log(N+1)) characters. Optimized Java also retains output text and may allocate linear primitive-sort workspace; its typical sort is O(N log N), conservative worst case O(N²). Python retains one input line, O(N) fixed-width packed keys and linear sort workspace, emitting pairs directly. C++/Go sort stacks are logarithmic. Ordinary bounded coordinate/index widths give O(N log N) word time except the Java worst case; physical input/output costs are included separately.

## Optimized solutions

Java parses numbers through a 4096-byte buffer and packs each x coordinate and 14-bit city index into a long. Primitive sorting avoids boxed indices and a comparator; a later pass orders the at-most-two equal-x cities by y. Python reads one city per line and packs 31-bit x and y fields above the 14-bit index, sorting plain integers and emitting each pair without an output list. Both implement the same noncrossing adjacent-pair argument. The selected Java pair uses less time and memory; Python ties time with less memory. The slower duplicate Rust parser is preserved privately; its qualifying readable basic remains.

## Language notes

Qualification follows the shared [rating criteria](../../RATING_CRITERIA.md), using paired measurements from each source and runtime. A candidate strictly below 1024 KB is compared on time only. Basic versions remain for correctness and readability; an already qualifying basic covers its family without a duplicate. Different runtimes and single timer ticks do not establish causal algorithmic speedups.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1178_geometry.cpp](1178_geometry.cpp) | G++ 13.2 x64 | geometry | O(N log N) | AC | 0.015 s | 388 KB | 11283266 |
| [1178_geometry.go](1178_geometry.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.031 s | 1676 KB | 11283270 |
| [1178_geometry.java](1178_geometry.java) | Java 1.8 | geometry | O(N log N) | AC | 0.140 s | 6872 KB | 11283277 |
| [1178_geometry.py](1178_geometry.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.078 s | 3276 KB | 11283275 |
| [1178_geometry.rs](1178_geometry.rs) | Rust 1.75 x64 | geometry | O(N log N) | AC | 0.015 s | 764 KB | 11283279 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1178_geometry_optimized.java](1178_geometry_optimized.java) | Java 1.8 | geometry | O(N log N) typical; O(N²) worst-case sort | AC | 0.093 s | 1020 KB | 11305836 |
| [1178_geometry_optimized.py](1178_geometry_optimized.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.078 s | 1104 KB | 11305838 |
