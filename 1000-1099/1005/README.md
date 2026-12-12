# 1005. Splitting weights into two piles

[Timus 1005](https://acm.timus.ru/problem.aspx?space=1&num=1005) · difficulty 78 · dp, bitmask, bruteforce, meet_in_middle

Original problem from the Ural State University Championship 1997.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given `n` positive integers `w1, ..., wn` (`1 ≤ n ≤ 20`,
`1 ≤ wi ≤ 100 000`), split them into two groups so that the difference
between the sums of the groups is as small as possible. Output that
difference. A group may be empty.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The number `n` and then the `n` weights, separated by whitespace.

## Output

One integer: the minimal possible difference.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
4
2 5 11 17
```

Output:

```
1
```

### Example 2

Input:

```
1
100000
```

Output:

```
100000
```

## Solution

If one group weighs `s`, the other weighs `total - s` and the difference is
`|total - 2s|`. So the task is to find the subset sum `s ≤ total / 2` closest
to `total / 2`.

**Subset sums (dp).** `reach[s]` tells whether some weights sum to exactly
`s`; start with `reach[0]` and add the weights one by one, going over `s`
downwards so that each weight is used at most once. Only sums up to
`total / 2 ≤ 1 000 000` matter, so this is at most `20 · 10^6` steps and
`O(total)` memory. The answer comes from the largest reachable `s ≤ total / 2`.

**Bitset (dp, bitmask).** The same table fits in one integer whose bit `s` is
`reach[s]`: adding a weight `x` is `reach |= reach << x`. In Python, with its
arbitrary-precision integers, this runs on whole machine words at a time and is
much faster than a loop over `s`. Let `S = total` and let `b` be the number
of bits per internal big-integer digit, rather than assuming 64. A shift
and OR scan `O(ceil(S / b))` such digits, giving `O(n·ceil(S/b))` digit
operations overall. The source retains bits up to the full sum `S` and
masks to `S / 2` only at the end. Its auxiliary storage is
`O(n + ceil(S/b))` internal digits/words, including weights and temporary
big integers. The boolean DP uses `O(n·S)` time and `O(n + S)` words.

Pitfalls:

- the total is up to `2 · 10^6`: `int` is enough, but a table over all sums up
  to `total` wastes memory; `total / 2` is enough;
- `n = 1`: the answer is the only weight.

Meet in the middle (Go, Java, Python, Rust): split weights into halves of at most ten and sort their subset sums, at most1024 per half. Walk one list upward and the other downward. Below half the total, discard the current left sum: smaller right sums cannot improve that pair. Above half, discard the current right sum by the symmetric argument. The bound concerns discarded pairs, not monotonic improvement of every successive difference. Stop at total mod2, the absolute lower bound. Sorting and scanning take O(n*2^(n/2)) usual time and O(2^(n/2)) storage. Go and Java use direct buffered parsing. The Java sorting caveat below supplies a conservative general bound.

For half-list size K = 2^ceil(n/2), the usual sorting-based analysis is O(K log K) time and O(K) storage. Java 8 Arrays.sort(int[]) uses primitive dual-pivot quicksort: O(K log K) describes its usual performance, while O(K²) is a conservative general upper bound. This does not claim that the quadratic worst case is attainable by these structured subset-sum lists.

The Java and Rust meet-in-the-middle implementations are useful lower-memory basic alternatives, but their recorded times exceed those of their DP counterparts. The optimized Go and Python implementations also use meet in the middle, trading a dependence on total weight for subset-list storage.

## Optimized solutions

All subsets (C++): with n<=20, enumerate subsets in Gray-code order so each next subset changes one weight and its sum updates in O(1). Keep the last weight in the other pile by complement symmetry, halving the enumeration. Time O(2^(n-1)); auxiliary storage O(n) for weights, without a subset-sum table.

The Java and Rust meet-in-the-middle implementations are useful lower-memory basic alternatives, but their recorded times exceed those of their DP counterparts. The optimized Go and Python implementations also use meet in the middle, trading a dependence on total weight for subset-list storage.

Recorded comparisons: C++: equal time with less memory; Go: lower time and memory; Python: equal time with less memory. These are paired judge observations, not a portable speed guarantee.

## Language notes

- The DP implementations in **C++**, **Go**, **Java** and **Rust** fill a boolean subset-sum table, about `2 · 10^7` simple steps. The additional basic Java and Rust versions instead use meet in the middle.
- **Python**: the big-integer bitset; a plain double loop over the weights and
  sums would be far too slow.

The separate Python meet-in-the-middle implementation also sorts both half-sum lists and scans them in opposite directions. Its arithmetic and storage differ from the readable big-integer bitset; both implementations are retained.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1005_dp.cpp](1005_dp.cpp) | G++ 13.2 x64 | dp | O(n·S) | AC | 0.015 s | 1124 KB | 11277610 |
| [1005_dp.go](1005_dp.go) | Go 1.14 x64 | dp | O(n·S) | AC | 0.062 s | 2000 KB | 11277623 |
| [1005_dp.java](1005_dp.java) | Java 1.8 | dp | O(n·S) | AC | 0.109 s | 1388 KB | 11303450 |
| [1005_dp.rs](1005_dp.rs) | Rust 1.75 x64 | dp | O(n·S) | AC | 0.031 s | 1144 KB | 11277646 |
| [1005_dp_bitmask.py](1005_dp_bitmask.py) | Python 3.12 x64 | dp, bitmask | O(n·ceil(S/b)) | AC | 0.093 s | 920 KB | 11277630 |
| [1005_meet_in_middle.java](1005_meet_in_middle.java) | Java 1.8 | meet_in_middle | usual O(K log K); conservative O(K²), K=2^ceil(n/2) | AC | 0.125 s | 464 KB | 11335755 |
| [1005_meet_in_middle.rs](1005_meet_in_middle.rs) | Rust 1.75 x64 | meet_in_middle | O(n·2^(n/2)) | AC | 0.062 s | 232 KB | 11335756 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1005_bruteforce_bitmask_optimized.cpp](1005_bruteforce_bitmask_optimized.cpp) | G++ 13.2 x64 | bruteforce, bitmask | O(2^(n-1)) | AC | 0.015 s | 200 KB | 11277615 |
| [1005_meet_in_middle_optimized.go](1005_meet_in_middle_optimized.go) | Go 1.14 x64 | meet_in_middle | O(n·2^(n/2)) | AC | 0.031 s | 916 KB | 11335754 |
| [1005_meet_in_middle_optimized.py](1005_meet_in_middle_optimized.py) | Python 3.12 x64 | meet_in_middle | O(n·2^(n/2)) | AC | 0.093 s | 584 KB | 11335758 |
