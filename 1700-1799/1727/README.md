# 1727. Distinct integers with a prescribed digit sum

[Timus 1727](https://acm.timus.ru/problem.aspx?space=1&num=1727) · difficulty 202 · greedy

Original problem by Ivan Burmistrov, from the Ural Regional Team Programming Contest 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 0.5 seconds. Memory limit: 64 MB.

Find a set of distinct positive integers below 10⁵ whose digits add up
to n in total, or print −1 if there is none.

## Input

One line contains an integer n with 0 < n < 10⁵.

## Output

Print the count on the first line and the distinct numbers separated by spaces on the second. Any valid set works. If impossible, print −1.

## Checking

The checker reads a positive count followed by exactly that many distinct integers from 1 through 99999. It verifies the digit sum, ignoring order and line breaks. It rejects −1 because a construction always exists. Both {89,6} and {9,8,6} work for 23. Decimal tokens may have a leading plus sign and leading zeros. Embedded underscores are invalid.

## Examples

### Example 1

Input:

```
23
```

Output:

```
2
89 6
```

## Solution

Let `s(x)` be the decimal digit sum and `L=100000`. The readable
greedy bases first build `s(i)=s(i//10)+i%10` for every `i<L`, then scan
downward from `L−1`, taking each number if its digit sum fits the remaining
target. Each number is visited once, so chosen values are distinct and
in range. Time and auxiliary digit-table storage are `O(L)`; output is
stored separately in `O(q)` space for `q` chosen numbers.

Why does this greedy always finish? Every number in `[90000,99999]` has
digit sum at most 45, and the sum over that entire block is
`9·10000+4·45·1000=270000`. If the remainder were still at least 45 after
that block, every number in it would have fitted: subtracting 270000 from
the initial `n<100000` is impossible. Thus the remainder becomes less
than 45 before leaving the block. It never increases afterwards.
When the scan finally reaches the still-unused digits `9,8,…,1`, they
can greedily form every remainder from 0 to 45. At digit `d`, maintain
`remainder≤d(d+1)/2`; taking `d` when it fits preserves the corresponding
bound for `d−1`. The remainder ends at zero. Therefore −1 is never needed.

## Optimized solutions

While the remainder exceeds 45, take consecutive numbers starting at 99999 and compute each digit sum on demand. Every choice fits. The block bound above ensures that the loop stops before reaching the single digits. Jump directly to 9,8,…,1 and use the same remainder invariant. The two ranges are disjoint.

With D=5 decimal positions, the construction takes O(qD+D) time including formatting and stores O(q) numbers. It avoids the O(L) table and the scan over rejected candidates.

## Language notes

All five constructions use less measured memory. Java, Python and Rust also have lower recorded times, while C++ and Go tie their basic versions. Python computes digit sums from decimal strings. A single tick of difference does not establish a stable speedup.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1727_greedy.cpp](1727_greedy.cpp) | G++ 13.2 x64 | greedy | O(L) | AC | 0.015 s | 596 KB | 11308491 |
| [1727_greedy.go](1727_greedy.go) | Go 1.14 x64 | greedy | O(L) | AC | 0.031 s | 2268 KB | 11289382 |
| [1727_greedy.java](1727_greedy.java) | Java 1.8 | greedy | O(L) | AC | 0.125 s | 2196 KB | 11289385 |
| [1727_greedy.py](1727_greedy.py) | Python 3.12 x64 | greedy | O(L) | AC | 0.093 s | 1636 KB | 11289384 |
| [1727_greedy.rs](1727_greedy.rs) | Rust 1.75 x64 | greedy | O(L) | AC | 0.046 s | 1096 KB | 11289388 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1727_constructive_optimized.cpp](1727_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(qD + D) | AC | 0.015 s | 200 KB | 11308058 |
| [1727_constructive_optimized.go](1727_constructive_optimized.go) | Go 1.14 x64 | constructive | O(qD + D) | AC | 0.031 s | 1272 KB | 11308060 |
| [1727_constructive_optimized.java](1727_constructive_optimized.java) | Java 1.8 | constructive | O(qD + D) | AC | 0.109 s | 836 KB | 11308061 |
| [1727_constructive_optimized.py](1727_constructive_optimized.py) | Python 3.12 x64 | constructive | O(qD + D) | AC | 0.078 s | 932 KB | 11341585 |
| [1727_constructive_optimized.rs](1727_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(qD + D) | AC | 0.031 s | 256 KB | 11308062 |
