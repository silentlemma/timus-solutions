# 1491. Totals after inclusive range additions

[Timus 1491](https://acm.timus.ru/problem.aspx?space=1&num=1491) · difficulty 203 · prefix_sums

Original problem by Alexander Toropov, from the Thirteenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 14, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `2 ≤ N ≤ 100000` positions with initial total zero.
Operation 0 gives `c` coins to every position `a..b`, inclusive; then
there is one more operation for each `i = 1..N`. Every operation has
`1 ≤ a ≤ b ≤ N`, `1 ≤ c ≤ 10000`. Operation `i` excludes its own
position (`a_i > i` or `b_i < i`); operation 0 is unrestricted.
Find all final totals. No cost is subtracted from any position.
Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`, followed by the initial triple `a b c` and then the `N` further triples in order.

## Output

The `N` totals in position order, separated by spaces.

## Checking

The local checker normalizes line endings and ignores trailing whitespace. Leading spaces and extra tokens matter.

## Examples

### Example 1

Input:

```
3
2 3 4
2 2 7
1 1 5
1 2 1
```

Output:

```
6 12 4
```

### Example 2

Input:

```
5
1 5 2
2 4 7
3 5 3
1 2 8
1 3 1
2 4 4
```

Output:

```
11 22 17 16 5
```

## Solution

Use a zero-initialized difference array with `N + 2` cells.
For each of the `N + 1` operations, add `c` at `a` and subtract `c`
at `b + 1`. Take prefix sums at positions `1..N` to obtain the totals.

For one operation, its contribution to prefix `j` is `+c` once `j ≥ a`,
then `−c` once `j ≥ b + 1`: exactly `c` for `a ≤ j ≤ b` and zero outside.
Summing these identities proves the algorithm for all operations.
The extra cell at `N + 1` permits an interval ending at `N`; it is not
printed. The first operation must not be forgotten. The self-exclusion
restriction does not change these additions.

## Optimized solutions

A single operation contributes at most c in absolute value to each difference cell. Even during updates the magnitude cannot exceed the sum of all amounts, at most (N+1)·10000 ≤ 1000010000. Every running total sums a subset of the amounts. Both fit in signed 32 bits.

The smaller cells save space. C++ and Java parse bytes and buffer output manually in blocks of 4 and 16 KiB respectively. Java reserves eleven bytes before emitting a field, enough for ten digits and a separator. Go reduces its input buffer to 4 KiB. Python uses a packed array of signed integers, reads line by line and writes groups of 1024 totals. A complete group ends in a space if another total follows.

## Language notes

All versions take O(N) time and O(N) space. Rust meets the target with the basic version. The four alternatives use less measured memory. C++, Go and Python also have lower recorded times, while Java ties its basic version.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1491_prefix_sums.cpp](1491_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(N) | AC | 0.187 s | 980 KB | 11287189 |
| [1491_prefix_sums.go](1491_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(N) | AC | 0.031 s | 4540 KB | 11287190 |
| [1491_prefix_sums.java](1491_prefix_sums.java) | Java 1.8 | prefix_sums | O(N) | AC | 0.109 s | 8872 KB | 11287195 |
| [1491_prefix_sums.py](1491_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(N) | AC | 0.328 s | 35944 KB | 11287194 |
| [1491_prefix_sums.rs](1491_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(N) | AC | 0.046 s | 9428 KB | 11287196 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1491_prefix_sums_optimized.cpp](1491_prefix_sums_optimized.cpp) | G++ 13.2 x64 | prefix_sums | O(N) | AC | 0.031 s | 516 KB | 11341565 |
| [1491_prefix_sums_optimized.go](1491_prefix_sums_optimized.go) | Go 1.14 x64 | prefix_sums | O(N) | AC | 0.015 s | 2964 KB | 11341587 |
| [1491_prefix_sums_optimized.java](1491_prefix_sums_optimized.java) | Java 1.8 | prefix_sums | O(N) | AC | 0.109 s | 824 KB | 11341564 |
| [1491_prefix_sums_optimized.py](1491_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(N) | AC | 0.25 s | 1124 KB | 11341567 |
