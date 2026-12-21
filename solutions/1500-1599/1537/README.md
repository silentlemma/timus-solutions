# 1537. Counting nodes with a given label in a binary tree

[Timus 1537](https://acm.timus.ru/problem.aspx?space=1&num=1537) · difficulty 283 · dp

Original problem by Sergey Pupyrev, from the Eighth Ural State University Open Personal Contest, March 3, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Start an infinite rooted tree with label 2. A node labeled w has two distinct children labeled w + 1 and 2w. Count all nodes labeled K, modulo P, where 1 ≤ K ≤ 10⁷ and 1 ≤ P ≤ 10⁹. Even if the child labels coincide, both nodes are counted.

Time limit: 1 second. Memory limit: 64 MB.

## Input

One line contains two space-separated integers K and P.

## Output

Print the number of nodes labeled K modulo P.

## Checking

Repository tests compare the complete output after stripping trailing whitespace only. Print one integer. Leading whitespace, changed internal text and extra tokens remain significant.

## Examples

### Example 1

Input:

```
12 7
```

Output:

```
3
```

## Solution

Let f(w) count nodes labeled w. The root gives f(2)=1. For w>2 each node comes from a parent labeled w−1 or, for even w, w/2. Count both edges even when different parents can produce the same label. Thus f(2m+1)=f(2m), and g(m)=f(2m) satisfies g(1)=1 and g(m)=g(m−1)+g(⌊m/2⌋) for m≥2. For K=1 the answer is zero. Otherwise it is g(⌊K/2⌋) modulo P.

Only indices through ⌊K/4⌋ are needed again as halved arguments. The basic loop uses O(K) time and space. Reduce every sum modulo P, including the initial value for P=1. Two residues sum to at most 1,999,999,998. As a check, g(m) is half the number of partitions of 2m into powers of two for m≥1. For example, 4 has four such partitions but only two tree nodes, reached by doubling 2 or incrementing twice.

## Optimized solutions

Set T=⌊K/2⌋. The last possible read of g(j) is at 2j+1. The Go and Rust loops save only terms through ⌊T/2⌋ and reuse slots in a ring of ⌊T/4⌋+1 residues. A slot is read before it can be overwritten. Both time and space remain O(K).

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Go** — less time, less memory.
- **Rust** — less time, less memory.

## Language notes

The basic PyPy implementation evaluates the recurrence through T. The CPython alternative stops at H=⌊T/2⌋ and sums the remaining increments g(⌊m/2⌋) in pairs, correcting the two ends. It uses less memory but took longer. Both take O(K) time and space. Go and Rust store 32-bit residues and widen their sums.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1537_dp.cpp](1537_dp.cpp) | G++ 13.2 x64 | dp | O(K) | AC | 0.046 s | 9684 KB | 11287481 |
| [1537_dp.go](1537_dp.go) | Go 1.14 x64 | dp | O(K) | AC | 0.109 s | 11700 KB | 11287482 |
| [1537_dp.java](1537_dp.java) | Java 1.8 | dp | O(K) | AC | 0.140 s | 11368 KB | 11287485 |
| [1537_dp.py](1537_dp.py) | PyPy 3.10 x64 | dp | O(K) | AC | 0.203 s | 20812 KB | 11287484 |
| [1537_dp_math.py](1537_dp_math.py) | Python 3.12 x64 | dp | O(K) | AC | 0.656 s | 5276 KB | 11309315 |
| [1537_dp.rs](1537_dp.rs) | Rust 1.75 x64 | dp | O(K) | AC | 0.046 s | 9836 KB | 11287488 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1537_dp_optimized.go](1537_dp_optimized.go) | Go 1.14 x64 | dp | O(K) | AC | 0.078 s | 6252 KB | 11328276 |
| [1537_dp_optimized.rs](1537_dp_optimized.rs) | Rust 1.75 x64 | dp | O(K) | AC | 0.015 s | 4792 KB | 11325101 |
