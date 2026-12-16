# 1658. Least integer from two digit sums

[Timus 1658](https://acm.timus.ru/problem.aspx?space=1&num=1658) · difficulty 203 · dp

Original problem by Vladimir Yakovlev (idea by Stanislav Vasilyev), from the NEERC 2008 Eastern Subregional Quarterfinal.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

For each of t queries, given the sum s₁ of the digits of a positive
integer and the sum s₂ of their squares, print the smallest such integer,
or `No solution` if there is none with at most 100 digits.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

The first line is the query count t, at most 10000. Each of the next t lines gives two integers s₁ and s₂, 1≤s₁,s₂≤10000. Each output query asks for a positive integer with at most K=100 decimal digits.

## Output

For each query print the smallest number or `No solution` on its own line.

## Checking

The checker compares tokens in order, ignoring whitespace layout. Leading zeros, wrong case or any other valid number fail. For example, 144 and 225 have the same sums, but 144 is smaller.

## Examples

### Example 1

Input:

```
5
9 33
4 8
2 3
3 5
8 16
```

Output:

```
144
22
No solution
12
2222
```

## Solution

The smallest number has the fewest digits, and among those it is the
smallest string. It never contains a zero: a zero adds a digit without
changing either sum, so it would not be shortest. With at most 100
digits the sums stay within 900 and 8100, so larger queries have no
answer.

The C++, Go, Java and Rust baselines store one byte per pair (s₁, s₂) up to 900 × 8100. Initialize (0, 0) to 0 and all other cells to 255. In increasing order of s₁, try each digit d from 1 to 9 that leaves both sums nonnegative. Read the byte at (s₁−d, s₂−d²) as an unsigned value and add one in a wider integer type. Store the smallest candidate only if it is at most 100. Unreachable states and longer minima keep 255. For example, (102, 104) needs a 2 and a hundred ones, so it has no answer within the limit.

For a feasible pair, the first digit is the smallest d after which
the rest still needs exactly one digit fewer, and so on. The digits come
out sorted, so each search can start from the previous digit.
`O(S₁ · S₂ · 9)` for the table, `O(100)` per query.

Teaching Python uses exact-length reachability bitsets, not the byte-valued minimum-count rectangle. reach[k][s₁] has bit s₂ set exactly when k digits from 1..9 realize both sums; initialize reach[0][0]=1. For each possible last digit d, shift reach[k−1][s₁−d] by d² and OR it into the destination. The previous length layer is already complete, proving the invariant. For a query, scan k=1..K for the first reachable length, then choose the smallest digit whose residual state is reachable with one fewer digit. Reordering does not alter either sum, so the minimum string is nondecreasing and the digit search need never move backwards.

Define D=9, S₁=9 K, S₂=81 K, T queries, I input bytes and B output bytes. Let R₀=Σ(k=0..K)(9 k+1) be the number of allocated teaching bitsets, and W₀ their maximum length in fixed-size internal integer limbs. A Python shift/OR or shift-based membership test is not constant-time: worst-case O(W₀). Thus teaching preprocessing is O(DR₀W₀), query work O(T(K+D)W₀), plus O(I+B). It retains O(R₀W₀) limb storage plus input/query/output records and strings. Here R₀=45551 and bit length≤8101; this is different from an explicit K·S₁·S₂ byte-cell table. The compiled teaching versions keep their rectangular byte table, O(D·S₁·S₂+TK) time and O(S₁·S₂) table bytes plus I/O storage.

## Optimized solutions

C++/Go/Java/Rust byte alternatives compress each digit-sum row using b=(s₂−s₁)/2. Parity is necessary because d²≡d mod 2. For sum s₁, balancing K slots (zero padding allowed for bounds) gives the smallest possible square sum; packing nines and one remainder gives the largest. Keep the whole interval between these bounds, including unreachable interior holes, which retain sentinel K+1=101. This is a bounding strip, not a list of only reachable states. Predecessor rows have smaller s₁, and intersecting the translated intervals preserves every valid digit transition. Removing padding zeros gives the same nonzero-digit problem. With C stored byte cells, construction takes O(DC), reconstruction O(TK); arrays of row bounds/offsets and I/O/output add storage beyond O(C).

Optimized Python instead indexes exact length k and extra=s₁−k, using b and a normalized bitset. The minimum b for that row is attained by balanced digit increments; lower[k][extra] stores it. Subtract this minimum from all bit positions, so transition shifts are previous_lower+d(d−1)/2−current_lower and are nonnegative: the current balanced minimum cannot exceed any valid predecessor plus appended digit. No feasible bit is discarded. Scan lengths starting at the exact integer bounds ceil(s₁/9) and ceil(s₁²/s₂), then greedily reconstruct with the same shifted-bit test. Duplicate queries reuse a cache.

Let R=Σ(k=0..K)(8 k+1)=40501 normalized bitsets, and W be the maximum limb length involved in their shifts/OR/membership operations. Worst-case preprocessing is O(DRW), query work O(T(K+D)W), plus O(I+B). Space is O(RW+R+TK+I+B), including lower bounds, cache/answer strings and retained input/output. The O(9 C+TK) byte-cell bound does not describe this Python program. Integer arithmetic is exact, but wide shifts are still proportional to integer length. No precomputed answer table is introduced. With D=9, the normalized bit length is at most 8K+1=801: for fixed increments x∈[0,8] of mean μ, the difference between maximum and minimum Σx² is at most k·μ·(8−μ)≤16k, and b=(Σx²+extra)/2. At k=100 and extra=400 this bound is attained. For internal limb width w bits, W≤ceil(801/w), versus W₀≤ceil(8101/w) for teaching bitsets.

## Language notes

All five compressed versions reduce both measured time and memory. The native versions need a byte per stored state plus row metadata in the compressed case. Input buffering and accumulated answers can add O(I+B) space. Python trades extra index arithmetic for shorter integers. Its bitset sizes count significant bits, excluding object overhead.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1658_dp.cpp](1658_dp.cpp) | G++ 13.2 x64 | dp | O(9 S₁ S₂ + TK) | AC | 0.125 s | 9572 KB | 11308834 |
| [1658_dp.go](1658_dp.go) | Go 1.14 x64 | dp | O(9 S₁ S₂ + TK) | AC | 0.203 s | 12960 KB | 11288594 |
| [1658_dp.java](1658_dp.java) | Java 1.8 | dp | O(9 S₁ S₂ + TK) | AC | 0.265 s | 14280 KB | 11308836 |
| [1658_dp.py](1658_dp.py) | Python 3.12 x64 | dp | O(9 R0 W0 + T(K+9)W0 + I+B) limb ops; O(R0 W0+TK+I+B) space | AC | 1.578 s | 23432 KB | 11288595 |
| [1658_dp.rs](1658_dp.rs) | Rust 1.75 x64 | dp | O(9 S₁ S₂ + TK) | AC | 0.156 s | 9532 KB | 11308837 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1658_dp_optimized.cpp](1658_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(9C+TK) | AC | 0.046 s | 3292 KB | 11308098 |
| [1658_dp_optimized.go](1658_dp_optimized.go) | Go 1.14 x64 | dp | O(9C+TK) | AC | 0.062 s | 4488 KB | 11308100 |
| [1658_dp_optimized.java](1658_dp_optimized.java) | Java 1.8 | dp | O(9C+TK) | AC | 0.156 s | 9148 KB | 11308105 |
| [1658_bitmask_dp_optimized.py](1658_bitmask_dp_optimized.py) | Python 3.12 x64 | bitmask, dp | O(9 R W + T(K+9)W + I+B) limb ops; O(RW+R+TK+I+B) space | AC | 1.031 s | 12680 KB | 11308153 |
| [1658_dp_optimized.rs](1658_dp_optimized.rs) | Rust 1.75 x64 | dp | O(9C+TK) | AC | 0.031 s | 2800 KB | 11308108 |
