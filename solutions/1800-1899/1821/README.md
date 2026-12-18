# 1821. Comparing Times with Staggered Starts

[Timus 1821](https://acm.timus.ru/problem.aspx?space=1&num=1821) · difficulty 178 · sorting

Original problem by Alexander Ipatov and Alexey Samsonov, from the XII USU Open Personal Contest, March 19, 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

In an individual-start race the skiers start one by one, 30 seconds
apart. A board shows the skier with the best time among those who have
already finished. Given the skiers in start order with their race
times, list everyone who appeared on the board.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

n (1 ≤ n ≤ 100), then n lines: a nonempty surname (up to 20 English
letters, the first one capital and the rest lowercase) and a time
"mm:ss.d". All surnames are distinct. No two skiers finish at the same
moment and no two have equal times.

## Output

The number of skiers who led the race when they finished, then their
surnames in lexicographic order, one per line.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
4
Zulu 10:00.0
Maple 09:20.0
Oak 09:10.0
Ash 08:55.0
```

Output:

```
3
Ash
Maple
Oak
```

## Solution

Work in tenths of a second. Skier i (from 0) starts at 300·i and
finishes at 300·i plus the race time. Sort the skiers by finishing
moment and replay: a skier goes on the board when the race time beats
every time finished so far. Sort the collected surnames and print
them. `O(n log n)`.

In the own example, Maple finishes at 5900 tenths, Zulu at 6000, Oak at 6100 and Ash at 6250. Maple, Oak and Ash successively set best race times of 5600, 5500 and 5350; Zulu does not lead. Print Ash, Maple and Oak in alphabetical order.

Pitfalls:

- the order of finishing is not the order of starting, so sort by the
  finishing moment, not by the race time;
- the board is about the best time so far, not the earliest finisher;
- include the start offset when comparing finishes: in test 06, Late
  finishes at 6000 tenths and Early at 6601, so only Late leads;
- the answer is sorted by surname, not in the order the board changed.

## Optimized solutions

C++ reads names and time fields directly into a fixed array for 100 racers. Each name has 21 bytes including the terminator. Sorting pointers to the leading names saves memory at the same measured time. Java reads buffered lines and sorts comparable finish records directly. It improves both time and memory.

## Language notes

For maximum surname length L, both sorts together take O(n log(n+1) · L) time and O(nL) storage suffices. L ≤ 20. The latest possible finish is at most 59999 + 300 · 99 tenths, well within a signed 32-bit integer. Go, Python and Rust use the basic algorithm.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1821_sorting.cpp](1821_sorting.cpp) | G++ 13.2 x64 | sorting | O(n log n) | AC | 0.015 s | 448 KB | 11304255 |
| [1821_sorting.go](1821_sorting.go) | Go 1.14 x64 | sorting | O(n log n) | AC | 0.031 s | 1136 KB | 11290261 |
| [1821_sorting.java](1821_sorting.java) | Java 1.8 | sorting | O(n log n) | AC | 0.156 s | 3936 KB | 11290273 |
| [1821_sorting.py](1821_sorting.py) | Python 3.12 x64 | sorting | O(n log n) | AC | 0.093 s | 460 KB | 11290266 |
| [1821_sorting.rs](1821_sorting.rs) | Rust 1.75 x64 | sorting | O(n log n) | AC | 0.031 s | 228 KB | 11290275 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1821_sorting_optimized.cpp](1821_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(n log n) | AC | 0.015 s | 120 KB | 11307289 |
| [1821_sorting_optimized.java](1821_sorting_optimized.java) | Java 1.8 | sorting | O(n log n) | AC | 0.109 s | 664 KB | 11307294 |
