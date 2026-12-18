# 1303. Covering a Segment with the Fewest Intervals

[Timus 1303](https://acm.timus.ru/problem.aspx?space=1&num=1303) · difficulty 174 · greedy

Original problem from the Second Ural Team Student Programming Championship, Yekaterinburg, April 3–4, 1998.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given from 1 to 99 999 segments [Li, Ri] with integer ends
(−50 000 ≤ Li < Ri ≤ 50 000), choose as few of them as possible that
together cover [0, M], 1 ≤ M ≤ 5000. Print their number and the
chosen segments in increasing order of left ends, or `No solution`.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line gives the integer M. Each subsequent line gives L and R separated by one space. The pair 0 0 terminates the list of N segments.

## Output

Print the minimum count on its own line, then one original pair per line in increasing order of left endpoints, separated by a single space, without the terminator. If impossible, print only No solution.

## Checking

Any minimal cover is accepted. The checker verifies that the count is
the minimum, that every printed segment appears in the input (no more
often than there), that the left ends do not decrease, and that the
segments leave no point of [0, M] uncovered. When no cover exists, the
output must be `No solution`.

## Examples

### Example 1

Input:

```
6
-3 0
0 2
3 8
0 0
```

Output:

```
No solution
```

### Example 2

Input:

```
9
-2 0
-1 4
0 3
3 9
4 7
0 0
```

Output:

```
2
-1 4
3 9
```

## Solution

The classic greedy. Keep the right end c of the part [0, c] covered so
far, starting with c = 0. Among the segments with L ≤ c take the one
with the largest R. If even that R is not beyond c, a point just to the
right of c can never be covered: `No solution`. Otherwise take it and
set c = R. Stop when c ≥ M.

Replacing the next segment of an optimal chain by the farthest eligible one preserves coverage up to at least the old endpoint. Any newly redundant segments can be skipped. Already scanned segments cannot extend the new frontier. The sorted approach takes O(N log N) time and O(N) space, including selected pairs.

## Optimized solutions

For integer endpoints, discard R ≤ 0 or L ≥ M and group the rest by max(0,L). Each bucket needs only the greatest R and its original L. All its intervals become available together. Scan new buckets up to the current frontier just once. Every selected interval advances by at least one, so at most min(N,M) are selected. This costs O(N + M) time and O(M) space including results. C++, Go and Java use buffered byte readers, Python and the alternative Rust version read lines. Each of the four optimized versions improves both measured values.

## Language notes

The sorting versions retain N segments. Python and Rust also hold the full input, and Python and Java build output in memory. The Rust bucket algorithm saves memory but was one tick slower than sorting. It remains a second basic example of the time and space tradeoff.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1303_greedy.cpp](1303_greedy.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.125 s | 1336 KB | 11341331 |
| [1303_greedy.go](1303_greedy.go) | Go 1.14 x64 | greedy | O(N log N) | AC | 0.062 s | 8836 KB | 11341333 |
| [1303_greedy.java](1303_greedy.java) | Java 1.8 | greedy | O(N log N) | AC | 0.171 s | 8264 KB | 11341337 |
| [1303_greedy.py](1303_greedy.py) | Python 3.12 x64 | greedy | O(N log N) | AC | 0.265 s | 24904 KB | 11341338 |
| [1303_greedy.rs](1303_greedy.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.031 s | 3692 KB | 11341341 |
| [1303_greedy_implementation.rs](1303_greedy_implementation.rs) | Rust 1.75 x64 | greedy, implementation | O(N + M) | AC | 0.046 s | 248 KB | 11341346 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1303_greedy_optimized.cpp](1303_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N + M) | AC | 0.015 s | 176 KB | 11341350 |
| [1303_greedy_optimized.go](1303_greedy_optimized.go) | Go 1.14 x64 | greedy | O(N + M) | AC | 0.015 s | 1332 KB | 11341352 |
| [1303_greedy_optimized.java](1303_greedy_optimized.java) | Java 1.8 | greedy | O(N + M) | AC | 0.125 s | 904 KB | 11341355 |
| [1303_greedy_optimized.py](1303_greedy_optimized.py) | Python 3.12 x64 | greedy | O(N + M) | AC | 0.171 s | 1364 KB | 11341356 |
