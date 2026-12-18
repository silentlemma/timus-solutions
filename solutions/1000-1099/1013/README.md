# 1013. Counting base-K numbers without two adjacent zeros, modulo M

[Timus 1013](https://acm.timus.ru/problem.aspx?space=1&num=1013) · difficulty 198 · matrix

Original problem: the hardest version of [problems 1009](../1009/README.md) and [1012](../1012/README.md).

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Count, modulo `M`, the `N`-digit numbers in base `K` (the first digit is not
zero) whose digits contain no two zeros in a row. `2 ≤ N, K, M ≤ 10^18`.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

Decimal integers N, K and M, each on a separate line.

## Output

Print the count modulo M in decimal.

## Checking

Compare one integer token. Tests include the smallest length, a composite modulus sharing factors with K−1 and the largest legal inputs.

## Examples

### Example 1

Input:

```
5
2
1000
```

Output:

```
8
```

### Example 2

Input:

```
3
10
7
```

Output:

```
2
```

## Solution

The five simple sources retain the two-state matrix algorithm. After
the first nonzero digit, `(zero,other)=(0,K−1)`. Appending a digit gives
`zero'=other`, `other'=(K−1)(zero+other)`: a zero follows only a nonzero,
whereas every valid prefix permits any of `K−1` nonzero digits.
Thus raise `A=[[0,1],[c,c]]`, `c=(K−1) mod M`, to `N−1` by binary
exponentiation and apply it to `(0,c)`. Sum both final states modulo `M`.
This proves correctness without modular division, even for composite `M`.

There are at most 60 exponent bits, so there are `O(log N)` matrix steps
and a constant number of residues. C++/Rust widen products to 128 bits:
the sum of two products is below `2M²≤2·10³⁶<2¹²¹`. Go multiplies to a
high/low pair with `bits.Mul64` and obtains the remainder via `bits.Div64`;
the high word is smaller than `M`, meeting its precondition. Java/Python
use arbitrary-precision integers. Their arithmetic cost depends on
`log M`; “constant residues” does not mean constant bits. Input and the
exponent representation are accounted for separately from matrix state.

## Optimized solutions

Let F(0)=1 and F(1)=c. A valid number ends in a nonzero digit or in a nonzero digit followed by zero, giving F(n)=c(F(n−1)+F(n−2)) for n≥2. Java computes xᴺ modulo x²−cx−c by binary powering. Reducing x² to cx+c leaves ax+b, which gives aF(1)+bF(0) modulo M by the recurrence. The cross term comes from multiplying coefficient sums and subtracting the two diagonal products. This takes O(log N) modular steps with four multiplications per composition. Both recorded metrics decreased.

Rust keeps the same matrix and parses decimal digits directly. Its time was one tick lower with slightly higher memory. This single difference does not establish a stable speedup.

## Language notes

C++, Go and Python meet the target with the matrix implementation alone. Both methods work even when c is zero because neither needs an inverse.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1013_matrix.cpp](1013_matrix.cpp) | G++ 13.2 x64 | matrix | O(log N) | AC | 0.015 s | 136 KB | 11278088 |
| [1013_matrix.go](1013_matrix.go) | Go 1.14 x64 | matrix | O(log N) | AC | 0.031 s | 1072 KB | 11278089 |
| [1013_matrix.java](1013_matrix.java) | Java 1.8 | matrix | O(log N) | AC | 0.125 s | 1868 KB | 11278093 |
| [1013_matrix.py](1013_matrix.py) | Python 3.12 x64 | matrix | O(log N) | AC | 0.078 s | 400 KB | 11278091 |
| [1013_matrix.rs](1013_matrix.rs) | Rust 1.75 x64 | matrix | O(log N) | AC | 0.031 s | 200 KB | 11308297 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1013_dp_math_optimized.java](1013_dp_math_optimized.java) | Java 1.8 | dp, math | O(log N) modular steps; O(1) residues | AC | 0.109 s | 688 KB | 11326963 |
| [1013_matrix_optimized.rs](1013_matrix_optimized.rs) | Rust 1.75 x64 | matrix | O(log N) | AC | 0.015 s | 224 KB | 11328484 |
