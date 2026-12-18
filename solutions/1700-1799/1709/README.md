# 1709. A tree network at minimum change cost

[Timus 1709](https://acm.timus.ru/problem.aspx?space=1&num=1709) · difficulty 153 · dsu

Original problem by Alexander Ipatov, from the Thirteenth Ural Championship in Sports Programming, April 4, 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 1 second. Memory limit: 64 MB.

An airline flies between some pairs of n airports, given as a
symmetric 0/1 matrix. The new network must connect every airport to
every other, possibly with changes, and use as few flights as any
connected network can. Cancelling a flight costs d, opening one costs
a. Find the cheapest change and print it as a matrix with d for a
cancelled flight, a for a new one and 0 elsewhere.

## Input

The first line contains n (2 ≤ n ≤ 100); the second contains two integers d and a: the cancellation and addition prices (1 ≤ d, a ≤ 10⁶). The next n lines each contain n digits with no spaces. The matrix is symmetric with zero diagonal: entry 1 means an existing undirected flight, entry 0 means no flight.

## Output

Print the minimum total cost on the first line, followed by n rows of n characters. The symmetric change matrix uses `d` only for a cancelled existing flight, `a` only for an added missing flight, and `0` for no change, including its diagonal. Pay once per unordered airport pair, even though both symmetric cells are printed. The resulting network must be a spanning tree. Any minimum-cost plan is accepted.

## Checking

The manifest uses `judging: checker`. The checker reads exactly n+1 whitespace-separated tokens: an integer cost and n compact rows. It checks row lengths, alphabet, zero diagonal, symmetry, legal additions/cancellations, the price counted once per unordered pair, and a connected final graph with exactly n−1 edges. It compares the reported cost with the first integer in the reference output; it does not recompute the optimum independently and does not compare the reference matrix. Independent tests in `tests/test_oracle.py` enumerate all labelled spanning trees for stored fixtures with n≤6 and recompute every stored reference cost by component traversal. Regressions in `tests/test_checker.py` accept a different optimal plan and reject malformed candidates. The example is our own.

## Examples

### Example 1

Input:

```
4
5 2
0110
1010
1100
0000
```

Output:

```
7
000a
00d0
0d00
a000
```

## Solution

A connected network with the fewest flights is a spanning tree with
n − 1 flights. If the tree keeps k of the m old flights, the plan
cancels m − k and opens n − 1 − k, so more kept flights is cheaper
whatever d and a are. The kept flights form a forest inside the old
network, so k is at most n − c, where c is the number of its connected
parts, and a spanning forest reaches it.

So build a spanning forest with a disjoint-set union: an old flight
between two different trees is kept, any other is cancelled. Then
join the c trees with c − 1 new flights from airport 1 to one airport
of every other tree. The sum is d(m − n + c) + a(c − 1).

Pitfalls:

- the sum reaches 4851 · 10⁶ when all flights exist, which needs
  64 bits (test 04);
- a new flight between two trees never doubles an old one, as an old
  flight would have joined them already;
- the matrix rows are written without spaces.

The matrix scan and output each take Θ(n²) operations; there are O(n²) finds and at most n−1 successful unions. Every implementation uses path halving but no rank/size heuristic. A conservative general amortized bound is O(n² log n), rather than claiming the inverse-Ackermann bound for rank plus compression. With F actual parent-link traversals the direct bound is O(n²+F).

The teaching files retain the original matrix and an n×n plan, plus O(n) parents: O(n²) auxiliary storage. C++ uses byte strings; Go byte rows and strings; Java a char matrix, whole-input StringBuilder/tokenizer and a complete output StringBuilder; Python n² character references plus token and joined-output strings; Rust keeps the entire input backing its borrowed rows, an allocated byte plan and a complete output String. If I and B are physical input/output lengths, the whole-input versions use O(n²+I+B), not O(n) just because DSU is linear. Compact standard input and output have I,B=O(n²). C++ and Go stream the final rows through their output buffers.

The optimized C++ source streams each input row and retains the full plan: fixed 100×101=10100 plan bytes, 100 integer parents and a 101-byte row buffer, plus stdio buffers. Global zero initialization supplies every row terminator for `puts`, including n=100. It saves a second matrix and dynamic strings, not the output matrix itself. Generalized storage is O(n²); for these fixed arrays it is constant with respect to the actual n within the 100-airport limit.

## Optimized solutions

The optimized C++ solution reads the matrix one row at a time with
`scanf` into a buffer of 101 bytes and handles the flights of that row
at once, so the matrix itself is never stored; the plan is a global
array of 100 rows of 101 characters, since n ≤ 100, printed with `puts`.
It uses `stdio` instead of `iostream` and `std::string`.

### Measured gains

The compact C++ implementation has the same displayed Accepted time as the readable C++ implementation and a smaller measured memory footprint. Equal displayed times do not establish equal instruction costs. Both implementations are retained.

## Language notes

The current source-matched audit confirms all five language families under the shared [rating criteria](../../RATING_CRITERIA.md). The readable Go, Java, Python and Rust programs already meet the target and need no duplicate. C++ retains both the readable program and the compact implementation; their exact Accepted measurements are listed only in the tables.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1709_dsu.cpp](1709_dsu.cpp) | G++ 13.2 x64 | dsu | O(n² log n) time; O(n²) space | AC | 0.015 s | 460 KB | 11304077 |
| [1709_dsu.go](1709_dsu.go) | Go 1.14 x64 | dsu | O(n² log n) time; O(n²) space | AC | 0.031 s | 1188 KB | 11289190 |
| [1709_dsu.java](1709_dsu.java) | Java 1.8 | dsu | O(n² log n) time; O(n²) space | AC | 0.093 s | 796 KB | 11289192 |
| [1709_dsu.py](1709_dsu.py) | Python 3.12 x64 | dsu | O(n² log n) time; O(n²) space | AC | 0.078 s | 636 KB | 11304078 |
| [1709_dsu.rs](1709_dsu.rs) | Rust 1.75 x64 | dsu | O(n² log n) time; O(n²) space | AC | 0.015 s | 288 KB | 11289193 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1709_dsu_optimized.cpp](1709_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O(n² log n) time; O(n²) space | AC | 0.015 s | 132 KB | 11305852 |
