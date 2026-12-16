# 1208. The most legendary teams without a shared member

[Timus 1208](https://acm.timus.ru/problem.aspx?space=1&num=1208) · difficulty 210 · bitmask, dp

Original problem by Leonid Volkov, from the Ural State University Team Contest, March 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Choose the largest subset of `1 ≤ K ≤ 18` teams such that no person
belongs to two chosen teams. Each team contains three different names,
each at most 20 lowercase Latin letters; the same name can occur in
several teams. Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The first line contains the integer K (1 ≤ K ≤ 18). Each of the next K lines lists three distinct names for one team. Each name consists of 1 to 20 lowercase Latin letters.

## Output

The largest number of teams that can take part.

## Checking

The checker compares the answer tokens in order, ignoring whitespace differences.

## Examples

### Example 1

Input:

```
6
ada bob cyan
bob dana ember
dana finn gray
finn ada haze
elm fir oak
pine ash birch
```

Output:

```
4
```

## Solution

Two teams conflict if their member sets intersect. Store for each
team `i` a bit mask `clash[i]` of conflicting teams, including itself.
For a remaining set `S`, choose its lowest team `i`. Every feasible
selection either omits `i`, or includes it and omits all its conflicts:

`best(S) = max(best(S without i), 1 + best(S without clash[i]))`.

The two alternatives cover all possibilities, and the empty set has
answer zero. Both smaller masks are numerically smaller because they
clear `i`, so the native bases fill a table in increasing mask order.
Python evaluates the same recurrence lazily with `lru_cache`; it need
not visit every mask. Time is `O(2^K + K²)` with bounded name lengths,
and the table or memo uses up to `O(2^K)` space. Keep all five original
Accepted bases unchanged. Shared names in different columns still
conflict; an identical team listed twice cannot be selected twice.

The second Python approach splits the teams in half. Tabulate the left optimum for every subset. Enumerate independent right subsets, clearing incompatible left bits at each inclusion. At each leaf the table gives the best compatible completion. This takes O(K² + 2^(K/2)) time and O(K + 2^(K/2)) space. On PyPy it used less memory but took longer than memoization on CPython.

## Optimized solutions

The search keeps only compatible teams. Include a team and remove its conflicts, or exclude just that team. Both branches shrink the mask. Skip a node if taking all remaining teams would not beat the best answer. If no two remaining teams conflict, take them all. Trying a team with the largest conflict count first can improve pruning. Counting neighbours costs O(K) per node, so the worst-case time is O(K² + K·2^K) with O(K) space for masks and recursion under the name length limit.

## Language notes

C++, Go and Rust compare names in pairs of teams. Java combines the masks of teams owning each exact name. The search used less memory in all four languages. C++ tied on time and the other three ran faster. Rust has no comparable peer, so its assessment uses algorithm review.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1208_bitmask.cpp](1208_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(2^K + K^2) | AC | 0.015 s | 976 KB | 11283611 |
| [1208_bitmask.go](1208_bitmask.go) | Go 1.14 x64 | bitmask | O(2^K + K^2) | AC | 0.062 s | 3204 KB | 11283615 |
| [1208_bitmask.java](1208_bitmask.java) | Java 1.8 | bitmask | O(2^K + K^2) | AC | 0.109 s | 2688 KB | 11283617 |
| [1208_bitmask.py](1208_bitmask.py) | Python 3.12 x64 | bitmask | O(2^K + K^2) | AC | 0.078 s | 456 KB | 11283616 |
| [1208_bitmask.rs](1208_bitmask.rs) | Rust 1.75 x64 | bitmask | O(2^K + K^2) | AC | 0.046 s | 684 KB | 11283620 |
| [1208_bitmask_dp.py](1208_bitmask_dp.py) | PyPy 3.10 x64 | bitmask, dp | O(K^2 + 2^(K/2)) time, O(2^(K/2)+K) memory | AC | 0.125 s | 296 KB | 11309782 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1208_backtracking_bitmask_optimized.cpp](1208_backtracking_bitmask_optimized.cpp) | G++ 13.2 x64 | backtracking, bitmask | O(K 2^K + K^2) | AC | 0.015 s | 176 KB | 11308198 |
| [1208_backtracking_bitmask_optimized.go](1208_backtracking_bitmask_optimized.go) | Go 1.14 x64 | backtracking, bitmask | O(K 2^K + K^2) | AC | 0.031 s | 1104 KB | 11308199 |
| [1208_backtracking_bitmask_optimized.java](1208_backtracking_bitmask_optimized.java) | Java 1.8 | backtracking, bitmask | O(K 2^K + K^2) | AC | 0.093 s | 456 KB | 11326964 |
| [1208_backtracking_bitmask_optimized.rs](1208_backtracking_bitmask_optimized.rs) | Rust 1.75 x64 | backtracking, bitmask | O(K 2^K + K^2) | AC | 0.015 s | 236 KB | 11341770 |
