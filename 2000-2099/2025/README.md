# 2025. Maximize pairs across groups

[Timus 2025](https://acm.timus.ru/problem.aspx?space=1&num=2025) · difficulty 60 · math

Original problem by Alexey Danilyuk, from the Ural Regional Team Programming Contest 2014.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Partition `n` distinct objects into between two and `k` nonempty groups.
Every object must belong to exactly one group. An unordered pair
contributes one if its two objects are in different groups, and zero
otherwise. Find the largest possible total number of contributing pairs.
Only the maximum count is required, not a partition.

There are `1 ≤ T ≤ 10` independent test cases. Each satisfies `2 ≤ k ≤ n
≤ 10000`. Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains `T`. Each of the next `T` lines contains `n` and `k`.

## Output

For each case, print one integer on a separate line, in the input order.

## Checking

Outputs are compared token by token.

## Examples

```
3
7 3
8 4
9 9
```

```
16
24
36
```

## Solution

Using all k groups is best: with fewer groups some group has at least
two objects, and splitting it adds pairs. With group sizes s₁, …, s_k
the number of pairs from different groups is (n² − Σ sᵢ²) / 2, so the
sum of squares should be as small as possible. That happens when the
sizes differ by at most one, since moving an object from a group of
size a to a group of size b ≤ a − 2 lowers the sum of squares. So
r = n mod k groups get q + 1 objects and the other k − r get
q = n div k, and the answer is (n² − (k − r)·q² − r·(q + 1)²) / 2.
`O(1)` per test.

For n=7, k=3, group sizes 3,2,2 give 3·2+3·2+2·2=16 pairs. For n=8, k=4, four size-2 groups give 24 pairs. Nine singleton groups give all C(9,2)=36 pairs.

Pitfalls:

- every pair counts once, hence the division by two;
- integer arithmetic only, no average in floating point.

## Optimized solutions

optimized Java implementation. Java keeps the balanced-group formula. Let q=N/K and r=N%K; r groups have q+1 people and K-r have q. The answer is (N*N-((K-r)*q*q+r*(q+1)*(q+1)))/2, computed in long. With N<=10000 it is at most 49995000, so the final int conversion is exact. Raw 128-byte input/output buffers replace the simple source's Scanner and StringBuilder with direct numeric parsing and output. At most ten answers use at most 90 bytes; the output helper also flushes safely if full. Time O(T), auxiliary space O(1), with O(1) arithmetic per test.

optimized C++ implementation. Keep the balanced-group sum-of-squares formula with exact long long arithmetic. Replace the simple version's std::cin with a 256-byte refillable input buffer plus a sentinel byte; tokens crossing a refill are still read fully. Collect answers in a fixed 128-byte output buffer and write once instead of writing each answer through std::cout. At most ten answers are needed, each at most 49995000, so at most 90 output bytes fit. O(1) arithmetic per test, O(T) total and fixed auxiliary storage. The simple mathematical version remains unchanged.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Go implementation. Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a reused output buffer. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

## Language notes

The simple Python source reads and splits the full input, keeps T answer strings and joins them, using O(T) auxiliary storage at bounded case width. The distinct alternative reads one case line and prints its answer immediately, using O(1) auxiliary storage apart from fixed runtime buffers. Its formula and I/O changes occur together; the paired runs on different interpreters do not isolate either cause.

No language needs anything special.

The simple CPython source supplies qualifying Python coverage under the shared rating policy. The distinct PyPy alternative subtracts within-group pairs using k·q·(q−1)/2+r·q; it is Accepted but remains starred because it misses the rating target. Different interpreters and I/O prevent attributing the measurements solely to the formula.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2025_math.cpp](2025_math.cpp) | G++ 13.2 x64 | math | O(T) | AC | 0.031 s | 444 KB | 11292869 |
| [2025_math.go](2025_math.go) | Go 1.14 x64 | math | O(T) | AC | 0.031 s | 1128 KB | 11292876 |
| [2025_math.java](2025_math.java) | Java 1.8 | math | O(T) | AC | 0.125 s | 1628 KB | 11303364 |
| [2025_math.py](2025_math.py) | Python 3.12 x64 | math | O(T) | AC | 0.078 s | 448 KB | 11292879 |
| [2025_math.rs](2025_math.rs) | Rust 1.75 x64 | math | O(T) | AC | 0.031 s | 228 KB | 11292891 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2025_math_optimized.cpp](2025_math_optimized.cpp) | G++ 13.2 x64 | math | O(T) | AC | 0.015 s | 76 KB | 11335689 |
| [2025_math_optimized.java](2025_math_optimized.java) | Java 1.8 | math | O(T) | AC | 0.093 s | 344 KB | 11327424 |
| [2025_math_optimized.py](2025_math_optimized.py) \* | PyPy 3.10 x64 | math | O(T) | AC | 0.140 s | 224 KB | 11324249 |
| [2025_math_optimized.go](2025_math_optimized.go) | Go 1.14 x64 | math | O(T) | AC | 0.015 s | 980 KB | 11328621 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
