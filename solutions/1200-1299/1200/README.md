# 1200. How many horns and hooves to make

[Timus 1200](https://acm.timus.ru/problem.aspx?space=1&num=1200) · difficulty 257 · math

Original problem by Magaz Asanov, from the Ural State University Team Contest, March 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Each horn earns `A` roubles and each hoof `B` roubles, with
`-10000 ≤ A, B ≤ 10000` given to two decimals. At most `K ≤ 10000` items
in total can be sold, and racketeers take the square of the number of
items of each kind. Choose `x` horns and `y` hooves with `x + y ≤ K` to
maximise `A·x + B·y − x² − y²`; among the best plans take the fewest
horns, then the fewest hooves.

Time limit: 0.25 seconds. Memory limit: 64 MB.

## Input

The first line contains the two prices A and B, each given to two decimal places in −10000 ≤ A, B ≤ 10000. The next line contains the integer capacity K, 1 ≤ K ≤ 10000.

## Output

The best profit to two decimals, then `x` and `y`.

## Checking

Repository judging is `lines`: line order and exact token spelling within each line matter, while spaces within a line are normalized. The first line is the profit with two fractional digits; the second contains x and y. This checker compares expected text tokens, not numerical profits with a tolerance.

## Examples

### Example 1

Input:

```
7.40 9.60
6
```

Output:

```
33.20
2 4
```

## Solution

Convert the two prices to integer kopecks `a,b`. The objective is
`P(x,y)=a·x+b·y−100(x²+y²)`, with integer `x,y≥0` and `x+y≤K`.
Producing nothing is allowed, so the optimum is nonnegative.

The simple algorithm enumerates horns `x=0..K`. For fixed `x`, the hoof
profit is a concave parabola with real peak `b/200`, restricted to
`0≤y≤K−x`. Test the two neighboring integers after clamping to that range;
if the peak is negative, the best is zero. Every feasible `x` is examined
and its best `y` included, proving the global optimum. Visit `x` and the
two `y` candidates in increasing order and update only on strictly greater
profit: equal profit keeps fewer horns, then fewer hooves. All five
Accepted scans preserve this tie rule. Time `O(K)`, constant-size working
state apart from bounded input/output.

Exact cent scores avoid floating-point comparisons of profits. The projection and constant-size searches read decimal digits directly. The five
linear scans round each parsed two-decimal price times 100 to an integer. At
`|A|,|B|≤10000`, binary floating error is far below half a kopeck, so
that initial cent conversion is safe. Later calculations are integral.
For `K≤10000`, absolute intermediate expressions are at most `2·10¹⁰`,
and the maximum profit is at most `5·10⁹` kopecks; use signed 64-bit
arithmetic in native languages, not 32-bit scores.

## Optimized solutions

Java tests integer candidates near the independent peaks and on the axes. On the diagonal it clamps the quotient and its successor to [0,K], so it need not visit both endpoints explicitly. Rust includes both endpoints for x and tests the best feasible y for each candidate x. Profits are exact in kopecks, with ties broken by fewer horns and then fewer hooves.

Round each nonnegative independent peak to the closest integer, breaking ties downwards. If their sum exceeds K, any feasible plan with unused capacity can increase a coordinate below its rounded peak and strictly improve profit. On x+y=K the peak in x is (a−b+200K)/400. Clamp to [0,K] and use the smaller integer on a tie. The PyPy alternative applies this projection directly. Java and Rust evaluate a bounded set of candidates, including the boundary neighbours. Time and space are O(1) under the input bounds.

## Language notes

Java improved both measurements. Rust used less memory at the same time. The basic table includes the CPython scan and the PyPy projection. The projection used less memory and more time on these runs. Their different interpreters also affect this comparison.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1200_math.cpp](1200_math.cpp) | G++ 13.2 x64 | math | O(K) | AC | 0.015 s | 156 KB | 11283537 |
| [1200_math.go](1200_math.go) | Go 1.14 x64 | math | O(K) | AC | 0.031 s | 1096 KB | 11283538 |
| [1200_math.java](1200_math.java) | Java 1.8 | math | O(K) | AC | 0.140 s | 2096 KB | 11283540 |
| [1200_math.py](1200_math.py) | Python 3.12 x64 | math | O(K) | AC | 0.093 s | 488 KB | 11283539 |
| [1200_math.rs](1200_math.rs) | Rust 1.75 x64 | math | O(K) | AC | 0.046 s | 260 KB | 11283542 |
| [1200_math_geometry.py](1200_math_geometry.py) | PyPy 3.10 x64 | math, geometry | O(1) | AC | 0.125 s | 284 KB | 11309374 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1200_math_geometry_optimized.java](1200_math_geometry_optimized.java) | Java 1.8 | math, geometry | O(1) | AC | 0.109 s | 868 KB | 11308035 |
| [1200_math_optimized.rs](1200_math_optimized.rs) | Rust 1.75 x64 | math | O(1) time and space | AC | 0.046 s | 232 KB | 11342480 |
