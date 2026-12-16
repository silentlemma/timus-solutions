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

The first line contains the integer n (1 ≤ n ≤ 10⁵). The second contains n space-separated integers from 1 to 10⁹, the moisture levels from left to right.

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

All seven implementations store O(n) flowers, order indices or packed keys; the four scalar DP values use O(1) space, which does NOT make the whole program constant-space. Let I be input-text length and T the longest line. Simple Python and Rust retain the input, so their auxiliary bound is O(n+I). Optimized Python keeps the split tokens of the second line while building the key list, so its peak space is O(n+T). The tokens are released before sorting. Other implementations use O(n) auxiliary storage including sorting work. Time includes input parsing: O(I+n log n), with the qualification for Java below.

In the own example, moisture groups are {2,4}, {7}, {3,6}, {1}, {5}. Watering positions 2,4,7,6,3,1,5 takes 1+2+3+1+3+2+4=16 steps from position 1. Add 7 waterings to get 23 minutes; the two-endpoint DP verifies minimality.

## Optimized solutions

The C++ and Python alternatives pack moisture and zero-based position into one integer. Since n≤100000, the position fits in 17 low bits. Moisture fits in 30 bits, so 47 bits suffice. Sorting the keys orders equal-moisture groups by position and exposes their endpoints. The recurrence stays unchanged. Both implementations recorded less time and memory.

C++ also replaces formatted input with a decimal parser that reads blocks of 4096 bytes using fread.

Python reads the values from the second line. Setting the low 17 bits of the first key in a group gives an inclusive upper limit for that group. A singleton has only one destination. If the preceding group was also a singleton, one distance suffices. Otherwise take the cheaper arrival from the two previous endpoints.

## Language notes

Java uses 20 low bits for position and sorts a long array. For Java 8 the O(n log n) sorting time is typical. Use 64-bit totals because n waterings and up to n moves of length n−1 give an upper bound of n² minutes, up to 10¹⁰. Python integers grow as needed.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2072_sorting_dp.cpp](2072_sorting_dp.cpp) | G++ 13.2 x64 | sorting, dp | O(I+n log n) time; O(n) space | AC | 0.078 s | 960 KB | 11341886 |
| [2072_sorting_dp.go](2072_sorting_dp.go) | Go 1.14 x64 | sorting, dp | O(I+n log n) time; O(n) space | AC | 0.046 s | 4224 KB | 11341890 |
| [2072_sorting_dp.java](2072_sorting_dp.java) | Java 1.8 | sorting, dp | O(I+n log n) typical; O(n) space | AC | 0.14 s | 2132 KB | 11341893 |
| [2072_sorting_dp.py](2072_sorting_dp.py) | Python 3.12 x64 | sorting, dp | O(I+n log n) time; O(n+I) space | AC | 0.281 s | 21644 KB | 11341897 |
| [2072_sorting_dp.rs](2072_sorting_dp.rs) | Rust 1.75 x64 | sorting, dp | O(I+n log n) time; O(n+I) space | AC | 0.031 s | 3428 KB | 11341896 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2072_sorting_dp_optimized.cpp](2072_sorting_dp_optimized.cpp) | G++ 13.2 x64 | sorting, dp | O(I+n log n) time; O(n) space | AC | 0.015 s | 928 KB | 11341899 |
| [2072_sorting_dp_optimized.py](2072_sorting_dp_optimized.py) | Python 3.12 x64 | sorting, dp | O(I+n log n) time; O(n+T) space | AC | 0.218 s | 10928 KB | 11341853 |
