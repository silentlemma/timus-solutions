# 1826. Minefield

[Timus 1826](https://acm.timus.ru/problem.aspx?space=1&num=1826) · difficulty 309 · greedy

Original problem by Dmitry Teryaev, from the XII USU Open Personal Contest, March 19, 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Each of n people has a travel time. Initially everyone and a single pass are at A. Two people take the pass to B in the time of the slower one. Unless everyone is now at B, one person at B must bring it back, taking their own time. Find the minimum total time to move everyone to B.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The first line contains n (2 ≤ n ≤ 100). Each of the next n lines gives one crossing time, a positive integer at most 600.

## Output

The least total time.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
5
4
1
7
2
9
```

Output:

```
21
```

## Solution

This is the bridge-and-torch puzzle. Sort the times a ≤ b ≤ … ≤ y ≤ z.
While more than three people wait, send the two slowest across in
one of two ways and keep the cheaper:

- the fastest escorts each of them: z + a + y + a = 2a + y + z;
- the two fastest cross, a returns, the two slowest cross together, b
  returns: b + a + z + b = a + 2b + z.

Either way the two fastest are back at the start and two fewer remain.
Three people take a + b + c (a escorts both), two take the slower
time.

To prove optimality, first ignore the order of the n − 1 forward pairs. Anyone in d pairs must return d − 1 times. Thus the cost is the sum of x + 2y over pairs x ≤ y, minus the sum of all individual times. Minimizing over all lists of pairs covering everyone gives a lower bound, even if some lists cannot be scheduled.

Keep one occurrence of each person other than a and b. Replace all their other occurrences by a or b, avoiding duplicates within a pair. This cannot increase cost, and some pair must now be (a,b) because n − 2 kept occurrences cannot fill n − 1 pairs. Replace b by a whenever b accompanies a slower person. Relative to a escorting everyone, each pair (x,y) of slower people requires one extra (a,b) and saves a + x − 2b. For k disjoint pairs, the largest possible smaller members are the second, fourth, …, 2k-th slowest, attained by pairing neighbours from the slow end. Their savings decrease, so take positive savings in order. The two schedules above realize this bound, with equal costs at a tie.

Sorting and a linear scan take O(n log n) time with a worst-case O(n log n) sort. Both Java 8 programs use the primitive array sort, averaging O(n log n) and allowing O(n²) in the worst case. Python takes O(n²) because each slice copies the remaining list. All five basic programs use O(n) peak space.

In the own example, sorted times are 1,2,4,7,9. Moving 7 and 9 together costs 1+2·2+9=14, versus 2·1+7+9=18 when escorting separately. The remaining three take 1+2+4=7: total 21.

Pitfalls:

- always escorting with the fastest is not optimal: 2,3,11,20 takes 38 that way, versus the optimum 31;
- always pairing the slow ones is not optimal either when the second
  fastest is slow;
- the choice is made again in every round;
- Python list slicing copies elements: test 07 has n = 100 and copies
  98 + 96 + … + 2 = 2450 elements, so sorting does not dominate its runtime.

The separate crossing test runs the Python program against an exact Dijkstra search on all 325 nondecreasing groups of 2 to 7 times from 1 to 4 and 200 random groups seeded with 1826. States track who reached B and which side holds the pass. It also checks all fixtures by enumerating the number of slow pairs using the cost formula above, without exploring the exponential state graph for large groups.

## Optimized solutions

Go sorts a fixed array of 16-bit times in place with heap sort. With fastest times a,b and slowest remaining times y,z, each step costs z+min(2a+y,a+2b) and removes the two slowest. Only the active length changes. Compact storage keeps the same O(n log n) time bound.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Go** — same time, less memory.
- **Java** — less time, less memory.

## Language notes

Java keeps the greedy step and replaces Scanner with a buffered byte reader to reduce parsing overhead. The remaining languages use their basic programs.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1826_greedy.cpp](1826_greedy.cpp) | G++ 13.2 x64 | greedy | O(n log n) | AC | 0.015 s | 176 KB | 11325582 |
| [1826_greedy.go](1826_greedy.go) | Go 1.14 x64 | greedy | O(n log n) | AC | 0.031 s | 1096 KB | 11290377 |
| [1826_greedy.java](1826_greedy.java) | Java 1.8 | greedy | O(n log n) avg, O(n²) worst | AC | 0.109 s | 1764 KB | 11290382 |
| [1826_greedy.py](1826_greedy.py) | Python 3.12 x64 | greedy | O(n^2) | AC | 0.078 s | 400 KB | 11325595 |
| [1826_greedy.rs](1826_greedy.rs) | Rust 1.75 x64 | greedy | O(n log n) | AC | 0.015 s | 236 KB | 11325608 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1826_greedy_optimized.go](1826_greedy_optimized.go) | Go 1.14 x64 | greedy | O(n log n) | AC | 0.031 s | 284 KB | 11311235 |
| [1826_greedy_optimized.java](1826_greedy_optimized.java) | Java 1.8 | greedy | O(n log n) avg, O(n²) worst | AC | 0.078 s | 516 KB | 11324789 |
