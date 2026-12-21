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

The first line contains the dimensions `N M`. The second line contains `r₁ c₁` and the third contains `r₂ c₂`. Each pair gives a row and a column, both numbered from one.

## Output

The absolute difference of the visit indices.

## Checking

The checker splits the output on whitespace and compares one token as exact text. Extra leading zeros change the answer.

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

For a zero-based cell (r,c), let d=min(r,c,N−1−r,M−1−c). The rectangle after removing d layers has h=N−2d and w=M−2d, with NM−hw cells before it. Subtract d from r and c. Test the top, right, bottom and left edges in order. Their clockwise offsets are c, w−1+r, 2w+h−3−c and 2(h+w−2)−r. A single row or column uses c or r instead. Take the absolute difference of the indices. Time and space are O(1).

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — the two times tie after applying the 0.015 s comparison floor to the historical 0.001 s result. The optimized version uses less memory.
- **Go** — less time, less memory.
- **Java** — less time, less memory.
- **Python** — less time, less memory.

## Language notes

Rust includes the formula as a basic alternative because it uses less memory but took longer than simulation. For C++ the old simulation time falls below the clock tick and is compared at 0.015 s.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1377_simulation.cpp](1377_simulation.cpp) | G++ 13.2 x64 | simulation | O(N·M) | AC | 0.001 s | 256 KB | 11285700 |
| [1377_simulation.go](1377_simulation.go) | Go 1.14 x64 | simulation | O(N·M) | AC | 0.046 s | 1172 KB | 11285703 |
| [1377_simulation.java](1377_simulation.java) | Java 1.8 | simulation | O(N·M) | AC | 0.109 s | 1640 KB | 11285709 |
| [1377_simulation.py](1377_simulation.py) | Python 3.12 x64 | simulation | O(N·M) | AC | 0.093 s | 924 KB | 11285705 |
| [1377_simulation.rs](1377_simulation.rs) | Rust 1.75 x64 | simulation | O(N·M) | AC | 0.031 s | 272 KB | 11285712 |
| [1377_math.rs](1377_math.rs) | Rust 1.75 x64 | math | O(1) time and space | AC | 0.046 s | 52 KB | 11325548 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1377_math_optimized.cpp](1377_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 108 KB | 11308023 |
| [1377_math_optimized.go](1377_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1052 KB | 11308026 |
| [1377_math_optimized.java](1377_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 436 KB | 11308028 |
| [1377_math_optimized.py](1377_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 460 KB | 11308022 |
