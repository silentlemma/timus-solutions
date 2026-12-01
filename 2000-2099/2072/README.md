# 2072. Water by moisture, ending each group at one of its ends

[Timus 2072](https://acm.timus.ru/problem.aspx?space=1&num=2072) · difficulty 206 · sorting, dp

Original problem by Ilya Kuchumov, from the Ural Regional Team Programming Contest 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

n flowers stand in a row, one step apart, each with its own moisture level. A
gardener starts at the leftmost flower and must water all of them in
order of non-decreasing moisture; flowers of equal moisture may go in any
order. Watering a flower and a step to a neighbour take one minute each.
Find the shortest total time. The limits are 2 seconds and 64 MB.

## Input

n, 1 ≤ n ≤ 10⁵, then the n moisture values from left to right, each from
1 to 10⁹.

## Output

The smallest total time in minutes.

## Checking

The local exact comparator removes trailing whitespace from the complete actual and expected outputs with rstrip(), then compares them exactly. Leading and internal whitespace remain significant; it does not parse integers or normalize leading zeros.

## Examples

### Example 1

Input:

```
7
4 1 3 1 5 3 2
```

Output:

```
23
```

## Solution

Watering always takes n minutes, so only the walking matters. Sort the
flowers by moisture and split them into groups of equal moisture; the
groups must be done one after another. Inside a group the gardener must
visit every flower between its leftmost position l and its rightmost
position r, so the walk covers the whole segment [l; r], and the best
way is to go to one end and sweep to the other. It finishes at l or at
r, and nothing else about the past matters for the next group.

So two values are kept per group: the shortest time to finish it at l
and at r. Coming from position p, finishing at l costs |p − r| + (r − l)
(go to r first), and finishing at r costs |p − l| + (r − l). Each is
minimised over the two possible ends of the previous group, with the
start at position 1 before the first group. The answer is the smaller
final value plus n. Sorting dominates: O(n log n).

All seven implementations store O(n) flowers, order indices or packed keys; the four scalar DP values use O(1) space, which does NOT make the whole program constant-space. Let I be input-text length and T the longest line. Simple Python and Rust retain the input, so their auxiliary bound is O(n+I). Optimized Python keeps a current line and its split tokens while building the key list: peak O(n+T), even though deleting the generator releases them before sorting. Other implementations use O(n) auxiliary storage including sorting work. Time includes input parsing: O(I+n log n), with the qualification for Java below.

In the own example, moisture groups are {2,4}, {7}, {3,6}, {1}, {5}. Watering positions 2,4,7,6,3,1,5 takes 1+2+3+1+3+2+4=16 steps from position 1. Add 7 waterings to get 23 minutes; the two-endpoint DP verifies minimality.

## Optimized solutions

Keep the same two-endpoint DP after ordering by moisture and position. Pack both sort fields into one integer key using their stated bounds; numeric order is therefore exactly lexicographic order. Unpacking recovers the original position without collisions. Primitive keys replace tuples and object comparators, while the DP state transitions and the treatment of equal-moisture groups remain unchanged.

- `2072_sorting_dp_optimized.cpp`: 0.031 s / 924 KB; base `2072_sorting_dp.cpp`: 0.093 s / 956 KB; relative change: time -66.7%, memory -3.3%.
- `2072_sorting_dp_optimized.py`: 0.328 s / 12940 KB; base `2072_sorting_dp.py`: 0.343 s / 21636 KB; relative change: time -4.4%, memory -40.2%.

## Language notes

Java already packs moisture and position into a long using 20 low position bits; optimized C++ and Python use 17. Positions 0..n-1 fit 17 bits; moisture is at most 10^9, so the 17-bit keys fit 47 bits and Java 20-bit keys fit 50, safely inside 64 bits. Each packed key sorts exactly by (moisture, position). Python replaces the base tuple-key sort with these integers; its input generator is line-based, not constant-space. For Java 8 Arrays.sort(long[]), O(n log n) denotes usual sorting performance, not an asserted universal worst-case guarantee; the [Java 8 API documentation](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-long:A-) describes a dual-pivot quicksort and its performance on many data sets. Accumulated minutes need 64-bit arithmetic: n waterings plus at most n legs of n-1 steps gives the safe bound n^2<=10^10. Python integers are arbitrary precision.

Current admission and markers use the shared [rating criteria](../../RATING_CRITERIA.md): top ten OR top 15% for every required metric and every family. Below 1024 KB compare time alone; otherwise compare both. With 1–10 exact-compiler rivals, ranks are replaced by reference min(3,count), allowing 15% regression and at least one displayed tick for time; take the larger time cap, not their sum. Exclude FOREIGN submissions below 0.015 s before counting/selecting compiler cohorts and comparing memory; floor only OUR time at 0.015 s. Prefer current compilers and record same-language historical fallback if there are no rivals. Separate first-place and 30%-improvement admission routes are obsolete.

The 1–2 November 2026 rank bullets below are HISTORICAL. A slash separates time and memory ranks or rival counts, not a rank denominator. Current coverage uses the complete cached groups:

- C++: preferred teaching base `2072_sorting_dp.cpp`; covering source `2072_sorting_dp_optimized.cpp`; time/memory places 4/2, other-author entries 114/114.

- Go: preferred teaching base `2072_sorting_dp.go`; covering source `2072_sorting_dp.go`; time/memory places 1/1, other-author entries 1/1.

- Java: preferred teaching base `2072_sorting_dp.java`; covering source `2072_sorting_dp.java`; time/memory places 1/1, other-author entries 6/6.

- Python/PyPy: preferred teaching base `2072_sorting_dp.py`; covering source `2072_sorting_dp_optimized.py`; time/memory places 3/1, other-author entries 11/11.

- Rust: preferred teaching base `2072_sorting_dp.rs`; covering source `2072_sorting_dp.rs`; time/memory places 1/1, other-author entries 1/1.

C++ optimized 924 KB passes time 4/115; its 956 KB teaching base fails time 48/115. TWO exact Go 1.14 rivals select SECOND #10790375 (0.171 s /21520 KB), limits 0.19665 s /24748.00 KB; base 0.078 s /4292 KB requires and passes BOTH metrics. Java base 0.140 s /2072 KB passes BOTH ranks 1/58. NINE exact CPython 3.12 rivals select THIRD #11124269 (0.343 s /29908 KB), limits 0.39445 s /34394.20 KB: base 0.343 s /21636 KB and optimized 0.328 s /12940 KB both require and pass BOTH metrics. ONE exact Rust 1.75 rival #11239345 (0.125 s /19588 KB) gives limits 0.14375 s /22526.20 KB; base 0.015 s /3420 KB passes BOTH. Do not substitute tiny-cohort ranks for required exact-compiler comparisons. Suitable bases cover their families without copying. Keep all Accepted pairs; the small Python time difference is one displayed tick and does not isolate a speedup cause.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2072_sorting_dp.cpp](2072_sorting_dp.cpp) | G++ 13.2 x64 | sorting, dp | O(I+n log n) time; O(n) space | AC | 0.093 s | 956 KB | 11309226 |
| [2072_sorting_dp.go](2072_sorting_dp.go) | Go 1.14 x64 | sorting, dp | O(I+n log n) time; O(n) space | AC | 0.078 s | 4292 KB | 11294463 |
| [2072_sorting_dp.java](2072_sorting_dp.java) | Java 1.8 | sorting, dp | O(I+n log n) typical; O(n) space | AC | 0.140 s | 2072 KB | 11309227 |
| [2072_sorting_dp.py](2072_sorting_dp.py) | Python 3.12 x64 | sorting, dp | O(I+n log n) time; O(n+I) space | AC | 0.343 s | 21636 KB | 11309228 |
| [2072_sorting_dp.rs](2072_sorting_dp.rs) | Rust 1.75 x64 | sorting, dp | O(I+n log n) time; O(n+I) space | AC | 0.015 s | 3420 KB | 11309229 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2072_sorting_dp_optimized.cpp](2072_sorting_dp_optimized.cpp) | G++ 13.2 x64 | sorting, dp | O(I+n log n) time; O(n) space | AC | 0.031 s | 924 KB | 11308423 |
| [2072_sorting_dp_optimized.py](2072_sorting_dp_optimized.py) | Python 3.12 x64 | sorting, dp | O(I+n log n) time; O(n+T) space | AC | 0.328 s | 12940 KB | 11308422 |
