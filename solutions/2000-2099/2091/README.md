# 2091. Two courses that split the programs most evenly

[Timus 2091](https://acm.timus.ru/problem.aspx?space=1&num=2091) · difficulty 271 · bitmask, bruteforce

Original problem by Dmitry Ivankov, from the Open Ural FU Personal Contest 2014.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

An n × m table says which of m courses each of n programs includes.
Choose two different courses A and B; they split the programs into four
groups: with both, with A only, with B only, with neither. Make the
largest group as small as possible and output its size and the two
courses. Any optimal pair is accepted. The limits are 1 second and
64 MB.

## Input

n and m, 4 ≤ n, m ≤ 100, then the n rows of m zeros and ones.

## Output

On the first line print the minimum possible largest-group size. On the second print two DISTINCT course numbers A and B, both in 1..m, using the original 1-based column numbering. Any optimal pair and either order are allowed.

## Checking

The checker reads three unsigned decimal tokens and compares the first with the trusted optimum. It verifies the group sizes for the two distinct course indices in range. Either order is valid.

## Examples

### Example 1

Input:

```
9 5
0 0 0 0 0
0 0 0 0 0
0 0 0 0 0
0 0 0 0 1
0 0 0 0 1
0 1 0 0 0
0 1 0 0 0
0 1 0 0 1
0 1 0 0 1
```

Output:

```
3
2 5
```

## Solution

There are fewer than 5000 pairs of courses, and the groups of a pair are
counted in one pass over the programs, with the group number
2·[A] + [B]. Trying every pair costs O(m² n), half a million steps.

In the own example courses 2 and 5 give both={8,9}, only 2={6,7}, only 5={4,5}, neither={1,2,3}. The largest group has 3 programs, attaining ceil(9/4), so the pair is optimal. Other columns are constant; repeated rows still count as different programs.

Let I be the number of input bytes and use the stated n,m ≤100 bounds. Every simple file stores all nm memberships: time O(I+nm²), space O(nm), plus O(I) retained input in Python/Rust. Fast native versions process each membership once, then at most 4950 pairs with two 64-bit intersections/popcounts: time O(I+nm+m²). Python masks have at most 100 bits, so the same bounded-domain time applies. Fast C++ and Go keep O(m) numerical state and fixed I/O buffers; Python/Rust also retain O(I) input. Java additionally allocates O(n) bucket heads, hence O(m+n) working space, not just O(m). Its sorted per-column bound ceil(max(c,n−c)/2) is safe because each side of that column is split into at most two groups; stable ascending order makes every break exclude only pairs unable to improve the current best.

## Optimized solutions

Store one membership mask per course. For counts a and b and intersection size t, the four sizes are t, a−t, b−t and n−a−b+t. Counting the set bits of an intersection replaces a scan of all programs for each pair.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — same time, less memory.
- **Go** — less time, less memory.
- **Java** — less time, less memory.
- **Python** — less time, less memory.
- **Rust** — same time, less memory.

## Language notes

The native versions need at most two 64-bit words per mask. Python uses one integer. Java also orders courses by the lower bound above and stops when the remaining pairs cannot improve the answer.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2091_bruteforce.cpp](2091_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(I+nm²) time; O(nm) space | AC | 0.015 s | 228 KB | 11308118 |
| [2091_bruteforce.go](2091_bruteforce.go) | Go 1.14 x64 | bruteforce | O(I+nm²) time; O(nm) space | AC | 0.031 s | 1200 KB | 11294643 |
| [2091_bruteforce.java](2091_bruteforce.java) | Java 1.8 | bruteforce | O(I+nm²) time; O(nm) space | AC | 0.125 s | 5664 KB | 11308125 |
| [2091_bruteforce.py](2091_bruteforce.py) | Python 3.12 x64 | bruteforce | O(I+nm²) time; O(I+nm) space | AC | 0.125 s | 676 KB | 11308827 |
| [2091_bruteforce.rs](2091_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(I+nm²) time; O(I+nm) space | AC | 0.015 s | 464 KB | 11308829 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2091_bitmask_optimized.cpp](2091_bitmask_optimized.cpp) | G++ 13.2 x64 | bitmask | O(I+nm+m²) time; O(m) words for n≤100 | AC | 0.015 s | 112 KB | 11308002 |
| [2091_bitmask_optimized.go](2091_bitmask_optimized.go) | Go 1.14 x64 | bitmask | O(I+nm+m²) time; O(m) words for n≤100 | AC | 0.015 s | 304 KB | 11309740 |
| [2091_bitmask_optimized.java](2091_bitmask_optimized.java) | Java 1.8 | bitmask | O(I+nm+m²) time; O(m+n) space | AC | 0.078 s | 468 KB | 11327755 |
| [2091_bitmask_optimized.py](2091_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(I+nm+m²) time; O(I+m) space for n≤100 | AC | 0.078 s | 592 KB | 11308000 |
| [2091_bitmask_optimized.rs](2091_bitmask_optimized.rs) | Rust 1.75 x64 | bitmask | O(I+nm+m²) time; O(I+m) space for n≤100 | AC | 0.015 s | 220 KB | 11308009 |
