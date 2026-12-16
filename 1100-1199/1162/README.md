# 1162. Profitable Currency Exchanges

[Timus 1162](https://acm.timus.ru/problem.aspx?space=1&num=1162) · difficulty 185 · shortest_paths

Original problem by Nick Durov, from the Northern Subregion of the ACM ICPC Northeastern European Regional Contest 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `N ≤ 100` currencies and `M ≤ 100` exchange points, each
working between two currencies in both directions with its own rate and
commission per direction: exchanging `x` gives `(x − commission)·rate`,
and the amount may never become negative. Starting with `V` units of
currency `S`, decide whether some sequence of exchanges ends in currency
`S` with more than `V`.

Time limit: 1 second. Memory limit: 64 MB.

## Input

First N, M, S, V; then M lines in the order
A B R_AB C_AB R_BA C_BA. A,B are currency IDs in 1..N; R_AB,C_AB
are the A-to-B rate and fee, R_BA,C_BA the reverse. A fee is paid
in the source currency. Different exchange points may serve the
same pair.

`1 ≤ S ≤ N ≤ 100`, `1 ≤ M ≤ 100`, and `0 ≤ V ≤ 1000`.
Rates are in `[0.01, 100]` and commissions in `[0, 100]`, each with at most
two fractional digits. The number of fractional digits in `V` is not
restricted. For any exchange sequence using each exchange point at most
once, the ratio of the final amount to the initial amount is less than
`10000`.

## Output

`YES` or `NO`.

## Checking

Compare the single answer token. Tests cover a zero balance, parallel exchange points, a tiny profit and a distant profitable cycle. Generated rates never exceed 1.09, so even 100 distinct exchanges multiply capital by at most 1.09¹⁰⁰ < 10⁴.

## Examples

### Example 1

Input:

```
3 2 1 7.00
1 2 1.00 0.50 1.00 0.50
2 3 1.25 1.00 1.00 1.00
```

Output:

```
NO
```

### Example 2

Input:

```
3 2 1 20.00
1 2 1.00 0.50 1.00 0.50
2 3 1.25 1.00 1.00 1.00
```

Output:

```
YES
```

## Solution

Represent each currency as a vertex and each exchange direction as
an edge. A feasible exchange sends `x` to `(x−fee)·rate` with `x≥fee`.
The five readable bases use synchronous Bellman–Ford: `best[c]` is the
largest reachable amount after at most `j` exchanges, and pass `j+1`
reads only that array while updating a separate next array. Positive
rates make every suffix monotone, so keeping only the largest amount
per currency loses no feasible or better continuation. Keep unreachable
states distinct from a reachable zero.

Arithmetic is exact. Put `P=max(2, fractional digits in V)` and start
with denominator `D=10^P`. Store rates and fees as integer hundredths
`R,C`. For numerator `x`, skip if `x<C·D/100`; otherwise the next
numerator is `(x−C·D/100)·R` with denominator `100D`. Scale retained
amounts and the initial capital by 100 on every pass as well. No initial
precision is discarded and no epsilon or floating comparison is used.

Return YES as soon as the source amount exceeds its initial value. A
pass without improvements is a fixed point and proves NO. A strict
improvement on pass `N` exposes a gaining repeated-vertex cycle: if
every cycle in an improving walk failed to increase its entry amount,
deleting those cycles would preserve feasibility and could only help
the monotone suffix, yielding a simple walk of at most `N−1` edges.
A gaining cycle is an affine map `A·x−B`, `B≥0`; a strict gain at `x≥0`
implies `A>1`, so repetition grows capital without bound. Every exchange
point has a positive-rate reverse direction: eventually the return path
to `S` is affordable and profitable. Zero initial capital never grows.

## Optimized solutions

C++, Java and Rust group nine decimal digits per limb and reuse storage. C++ and Java also restrict the passes to the connected component of S. With K currencies there, K passes suffice by the same cycle argument. Go reads rates and fees as integer hundredths and reuses independent scratch integers. The recorded pairs show lower time and memory for C++, Java and Go, and lower memory at equal time for Rust. For timing comparisons, values below 0.015 s count as 0.015 s.

## Language notes

The C++ and Rust bases use digits in base 100. Go uses `big.Int`, Java uses `BigInteger`, and Python uses native integers. The basic CPython solution meets the rating target.

For I input bytes and P fractional places (at least two), each amount has O(P+N) digits. Each pass copies N states and scans 2M directions with bounded multipliers. Including decimal conversion, all versions take at most O(I + P² + N(N+M)(P+N)) digit operations and O(I + M + N(P+N)) space.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1162_shortest_paths.cpp](1162_shortest_paths.cpp) | G++ 13.2 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.046 s | 676 KB | 11308458 |
| [1162_shortest_paths.go](1162_shortest_paths.go) | Go 1.14 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.031 s | 5436 KB | 11308459 |
| [1162_shortest_paths.java](1162_shortest_paths.java) | Java 1.8 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.125 s | 4932 KB | 11308466 |
| [1162_shortest_paths.py](1162_shortest_paths.py) | Python 3.12 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.078 s | 708 KB | 11308471 |
| [1162_shortest_paths.rs](1162_shortest_paths.rs) | Rust 1.75 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.046 s | 300 KB | 11308481 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1162_shortest_paths_optimized.cpp](1162_shortest_paths_optimized.cpp) | G++ 13.2 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.001 s | 248 KB | 11326984 |
| [1162_shortest_paths_optimized.java](1162_shortest_paths_optimized.java) | Java 1.8 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.093 s | 524 KB | 11327477 |
| [1162_shortest_paths_optimized.rs](1162_shortest_paths_optimized.rs) | Rust 1.75 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.046 s | 128 KB | 11325629 |
| [1162_parsing_optimized.go](1162_parsing_optimized.go) | Go 1.14 x64 | parsing | O(I + P² + N(N+M)(P+N)) | AC | 0.015 s | 1180 KB | 11331010 |
