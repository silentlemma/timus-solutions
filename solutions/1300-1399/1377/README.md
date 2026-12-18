# 1377. Distance between two cells along a rectangular spiral

[Timus 1377](https://acm.timus.ru/problem.aspx?space=1&num=1377) · difficulty 295 · simulation

Original problem by Stanislav Vasiliev, from the Ninth Ural Team Student Programming Championship, Yekaterinburg, April 19–24, 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Visit an `N × M` grid, `2 ≤ N,M ≤ 100`, starting at `(1,1)` and moving
right. Continue straight while the next cell is unvisited and in bounds;
otherwise turn clockwise. Two distinct cells are given by their row and
column, each within the grid. Find the absolute difference of their visit
indices. Time limit: 1 second. Memory limit: 64 MB.

## Input

`N M`, followed by `r₁ c₁` and `r₂ c₂`, all one-based.

## Output

The absolute difference of the visit indices.

## Checking

Integer answers are compared as whitespace-separated tokens.

## Examples

### Example 1

Input:

```
4 6
1 6
3 3
```

Output:

```
17
```

## Solution

Simulate the clockwise spiral. Mark an outer frame as visited, number
each grid cell when reached, and turn right when the next cell is already
visited. Each step visits one new cell; the frame prevents leaving the
grid. The answer is the absolute difference of the two numbers. Time and
space are `O(N·M)`. Either input cell may come first; thin rectangles and
the final single row or column need no separate simulation rule.

## Optimized solutions

`1377_math.rs`. Replace the simulated spiral grid by a closed-form index for each queried cell. Its layer is the minimum distance to a rectangle side; rows*columns minus the inner rectangle area counts earlier layers, and a side-specific perimeter offset gives its zero-based index. Handle one-row/one-column inner rectangles separately. The difference of the two indices is the required night difference. O(1) time/space replaces O(rows*columns); the different math algorithm has its own filename, and the simple simulation remains.

Compared with `1377_simulation.rs`: time 0.031 s → 0.046 s; memory 272 KB → 52 KB.

For a zero-based cell `(r,c)`, its layer is
`d = min(r,c,N−1−r,M−1−c)`. Remove the outer `d` layers: the remaining
rectangle has height `h=N−2d` and width `w=M−2d`, and exactly `N·M−h·w`
cells precede it. Translate the cell by subtracting `d`. Its offset on the
perimeter is `c` on the top edge, `w−1+r` on the right edge,
`w−1+h−1+w−1−c` on the bottom edge, and `2(h+w−2)−r` on the left edge,
testing the edges in that order. For a final single row or column use `c`
or `r` instead. This counts every cell once in spiral order; subtract the
two indices and take the absolute value. Time and extra space are `O(1)`.

Historical 1 November 2026 notes reported formula memory reductions of 57.8% in C++, 73.4% in Java and 50.2% in Python, and Go time 0.046 s → 0.015 s (67.4%). They described C++/Java meeting that snapshot's goal, Python third by time and first by memory under an earlier first-place target, and no Go rivals in that filtered sample. Their old Rust observation of 25% less memory and one timer tick, with no added file then, does not describe the current source. The current `1377_math.rs` is present with exact Accepted #11325548, 0.046 s / 52 KB, versus the retained base's 0.031 s / 272 KB. Current Python is qualifying and unstarred. Earlier layer-formula comparisons against a separately generated spiral, including final strips and small grids, remain historical checks.

## Language notes

The Java simulation uses Scanner, while `1377_math.java` uses StreamTokenizer over BufferedReader. The Rust simulation reads a full String through standard input; `1377_math.rs` starts at a C entry point and uses C-runtime character input/output, without that String or simulated grid.

Use shared [criteria](../../RATING_CRITERIA.md), without separate first-place or 30% improvement admission. Only memory strictly below 1024 KB excludes memory; exactly 1024 KB requires both. Exclude rival times below 0.015 s and floor only our own time, including the base C++ 0.001 s receipt. C++ time ranks 1/41 pass. Java math time 2/32 passes; its simulation fails both ranks 19/32 and 21/32. Python simulation/math time 6/26 and 4/26 pass without stars. Go has one exact-compiler rival giving limits 0.031 s / 1168.40 KB: math 0.015 s / 1052 KB passes both, simulation 0.046 s / 1172 KB fails both. Rust has one eligible older-compiler rival in the same-language fallback; both time ranks 2/2 pass, not an empty cohort or improvement admission. Preserve paired measurements and meaningful simulations.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1377_simulation.cpp](1377_simulation.cpp) | G++ 13.2 x64 | simulation | O(N·M) | AC | 0.001 s | 256 KB | 11285700 |
| [1377_simulation.go](1377_simulation.go) | Go 1.14 x64 | simulation | O(N·M) | AC | 0.046 s | 1172 KB | 11285703 |
| [1377_simulation.java](1377_simulation.java) | Java 1.8 | simulation | O(N·M) | AC | 0.109 s | 1640 KB | 11285709 |
| [1377_simulation.py](1377_simulation.py) | Python 3.12 x64 | simulation | O(N·M) | AC | 0.093 s | 924 KB | 11285705 |
| [1377_simulation.rs](1377_simulation.rs) | Rust 1.75 x64 | simulation | O(N·M) | AC | 0.031 s | 272 KB | 11285712 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1377_math.cpp](1377_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 108 KB | 11308023 |
| [1377_math.go](1377_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1052 KB | 11308026 |
| [1377_math.java](1377_math.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 436 KB | 11308028 |
| [1377_math.py](1377_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 460 KB | 11308022 |
| [1377_math.rs](1377_math.rs) | Rust 1.75 x64 | math | O(1) time and space | AC | 0.046 s | 52 KB | 11325548 |
