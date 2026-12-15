# 1650. Counting Days with a Unique Leading City

[Timus 1650](https://acm.timus.ru/problem.aspx?space=1&num=1650) · difficulty 174 · segment_tree

Original problem by Pavel Atnashev, from the NEERC 2008 Eastern Subregional Quarterfinal.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Each person has a fixed positive weight and belongs to one city. The weight of a city is the sum of its residents' weights. For each of m days, award a point only to a city strictly ahead of all others. Moves dated d take effect on the morning of d + 1. List all cities that score, in name order.

Time limit: 3 seconds. Memory limit: 64 MB.

## Input

n (1 ≤ n ≤ 10000), then n lines "name city fortune" (fortunes from 1 to
10¹¹). Then m and k (1 ≤ m ≤ 50000, 0 ≤ k ≤ 50000) and k lines "day name
destination" (1 ≤ day ≤ m − 1) in nondecreasing day order; several people may move on the same day, but
each person travels at most once a day. Names and cities are up to 20 Latin
letters, case-sensitive.

## Output

"city days" for every city that led on at least one day, in plain
character order (ABC…Zabc…z).

## Checking

Tests compare tokens in order. Case and the spelling of counts matter, while whitespace between tokens is flexible. A tie for first gives no points, so an empty answer is possible. An independent test sums fortunes from scratch each day for the fixed cases and checks small generated instances against the Python tree. It credits the day before applying all evening trips together. In the example the first and last days are ties, Alpha wins day 2 and Beta wins days 3 and 4.

## Examples

### Example 1

Input:

```
3
Ada Alpha 10
Ben Beta 10
Cyd Gamma 5
5 3
1 Cyd Alpha
2 Ada Beta
4 Ben Gamma
```

Output:

```
Alpha 1
Beta 2
```

## Solution

Give every city that ever appears an index and keep a segment tree over
the city totals. Each node stores the largest total below it, how many
leaves reach it, and one of those leaves, so the root tells at once
whether one city is strictly ahead and which. A trip is two point
updates: the fortune leaves one city and joins another.

Let p be the preceding distinct travel day, initially 0. Before the first move on day d, credit days p+1 through d inclusive to the unique leader, if any. Set p = d. Further moves on that day earn no additional credit. At the end, credit days p+1 through m in the same way. Totals can reach 10¹⁵ and fit in signed 64 bits.

Pitfalls:

- a tie at the top means nobody leads that day (test 03), so the input
  may produce no output at all;
- trips on day d still leave day d to the old city;
- the order is by character codes, so uppercase names come before all
  lowercase ones (test 05).

Let C be the number of distinct cities actually appearing, C0 the initial number, and I the raw input bytes. The teaching files collect all trips and then size their tree to C. Their expected time, including name sorting, is O(I+(n+k)log(C+1)), and storage is O(n+k+C) records plus retained input/name/output bytes. Positive total wealth ensures that unused zero-valued leaves cannot win. Fortune sums are at most 10^15, city IDs are below 60000, and every day count is at most 50000.

The streaming trees instead reserve S leaves, where S is the smallest power of two at least C0+k. Thus S≤65536, but it may be large even if repeated moves keep actual C small. Bottom-up initialization costs O(S); each move needs at most two O(log(S+1)) updates, even with early stopping. Including final sorting, expected time is O(I+n+S+k·log(S+1)+C·log(C+1)), storage O(n+C+S) records plus names/output. Using log C alone for these reserved trees hides both their build cost and their true height. Map bounds are expected, not deterministic worst-case hash bounds.

## Optimized solutions

C++, Go and Java stream trips through a tree of S leaves. Each node stores its maximum and the unique winning city, or −1 on a tie. Equal child maxima imply a tie. Otherwise the higher child supplies its winner, including any tie inside it. If both fields stay unchanged, all ancestors keep their values.

Python uses a lazy heap. The key is −wealth · 2¹⁶ + city, so the smallest key has the largest total. Discard stale roots until the total matches. Empty cities cannot win because total wealth is positive. Only cities with credited days are sorted. Every positive current total has an entry, and the frequency map counts cities even if a return trip recreates an old key. Rebuild above 3C + 1024 entries. Since the previous build at least 2C extra pushes were needed, enough to pay for a linear rebuild. Each stale entry is removed at most once. Expected amortized time including sorting is O(I + (n+k) log(C+1) + C log(C+1)), with O(n+C+1024) records plus names and output.

## Language notes

Rust keeps the offline tree and borrows names from the input. The streaming C++ and Java parsers read ASCII blocks. C++ compares full names on hash collisions. Go scans words and uses 32-bit winner and day arrays. Python reads lines, uses arbitrary precision for keys that can need 66 magnitude bits and finishes all direct writes before exiting. City IDs fit in 16 bits. ASCII order is the same in all five languages.

All four alternatives reduce both displayed time and memory compared with their offline counterparts. Rust already meets the target with the basic tree.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1650_segment_tree.cpp](1650_segment_tree.cpp) | G++ 13.2 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.125 s | 20700 KB | 11304018 |
| [1650_segment_tree.go](1650_segment_tree.go) | Go 1.14 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.171 s | 18416 KB | 11288517 |
| [1650_segment_tree.java](1650_segment_tree.java) | Java 1.8 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.203 s | 27324 KB | 11288519 |
| [1650_segment_tree.py](1650_segment_tree.py) | Python 3.12 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 1.062 s | 27776 KB | 11288518 |
| [1650_segment_tree.rs](1650_segment_tree.rs) | Rust 1.75 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.046 s | 13036 KB | 11304019 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1650_segment_tree_optimized.cpp](1650_segment_tree_optimized.cpp) | G++ 13.2 x64 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.031 s | 8976 KB | 11341416 |
| [1650_segment_tree_optimized.java](1650_segment_tree_optimized.java) | Java 1.8 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.187 s | 14476 KB | 11341419 |
| [1650_greedy_optimized.py](1650_greedy_optimized.py) | Python 3.12 x64 | greedy | Expected/amortized O(I+(n+k)log(C+1)+C log(C+1)); O(n+C+1024) records plus names/output | AC | 0.312 s | 12324 KB | 11341371 |
| [1650_segment_tree_parsing_optimized.go](1650_segment_tree_parsing_optimized.go) | Go 1.14 x64 | segment_tree, parsing | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.093 s | 15588 KB | 11328883 |
