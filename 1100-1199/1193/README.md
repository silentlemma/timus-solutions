# 1193. Starting a Queue Earlier

[Timus 1193](https://acm.timus.ru/problem.aspx?space=1&num=1193) · difficulty 181 · greedy

Original problem by Anatoly Uglov, from the Fifth Team Programming Championship for Schoolchildren, March 2, 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

All jobs begin preparation together. After T1 minutes a job joins a single queue in readiness order and needs T2 minutes of uninterrupted service. Its absolute deadline is T3 minutes after the planned start. Find the smallest advance of the common start that meets all deadlines.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The first line contains integer N (1 ≤ N ≤ 40). Each of the next N lines contains three integers T1 T2 T3 with 0 ≤ T1 ≤ T3 ≤ 600, 1 ≤ T2 ≤ 240. All T1 values are distinct.

## Output

The number of minutes, 0 if no shift is needed.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
3
5 4 10
0 8 8
3 5 15
```

Output:

```
7
```

### Example 2

Input:

```
2
4 3 7
1 2 4
```

Output:

```
0
```

## Solution

Sort by T1 and set finish = 0. Each job ends at max(finish,T1)+T2 because service waits for both preparation and the previous job. Advancing the start by s preserves the order and all waiting times, shifting every finish earlier by s. The least feasible s is the maximum of zero and every finish−T3. The first example finishes at 8, 13 and 17, so the last job needs seven minutes. Sorting takes O(N log(N+1)) time and records take O(N) space.

## Optimized solutions

C++ uses a fixed array for 40 records and O(log(N+1)) sort stack, reducing memory at the same time. Java indexes 601 slots by the distinct readiness times. A deadline fits in the low ten bits and the positive duration in the high bits makes zero an empty slot. Scanning occupied slots in index order visits the queue in O(N+601) time and O(601) space.

## Language notes

All finish times are bounded by 600 + 40·240 = 10200. Python and Rust also retain O(I) input bytes. The optimized Java implementation uses direct byte I/O and a fixed output buffer.

The recorded runs improve both time and memory in Java.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1193_greedy.cpp](1193_greedy.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.015 s | 192 KB | 11283459 |
| [1193_greedy.go](1193_greedy.go) | Go 1.14 x64 | greedy | O(N log N) | AC | 0.031 s | 1116 KB | 11283460 |
| [1193_greedy.java](1193_greedy.java) | Java 1.8 | greedy | O(N log N) | AC | 0.140 s | 3776 KB | 11283464 |
| [1193_greedy.py](1193_greedy.py) | Python 3.12 x64 | greedy | O(N log N) | AC | 0.078 s | 380 KB | 11283463 |
| [1193_greedy.rs](1193_greedy.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.015 s | 236 KB | 11283465 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1193_greedy_optimized.cpp](1193_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.015 s | 116 KB | 11307306 |
| [1193_greedy_sorting_optimized.java](1193_greedy_sorting_optimized.java) | Java 1.8 | greedy, sorting | O(N+601) time; 601 integer slots | AC | 0.078 s | 356 KB | 11341435 |
