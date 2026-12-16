# 1133. Finding a term of a Fibonacci-like sequence from two other terms

[Timus 1133](https://acm.timus.ru/problem.aspx?space=1&num=1133) · difficulty 225 · number_theory

Original problem from the Central Russia regional quarterfinal, Rybinsk, October 17–18, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

An integer sequence, infinite both ways, satisfies
`F(k + 2) = F(k + 1) + F(k)` for every `k`. Given `F(i)` and `F(j)` for
`i ≠ j`, find `F(n)`. All indices are in `[−1000, 1000]`, and every term
from the smallest to the largest of `i, j, n` is within `±2·10⁹`.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Five integers: `i`, `F(i)`, `j`, `F(j)`, `n`.

## Output

`F(n)`.

## Checking

The checker compares the answer tokens in order, ignoring whitespace differences.

## Examples

### Example 1

Input:

```
4 13 0 2 -2
```

Output:

```
1
```

## Solution

Put the known terms in index order, `i < j`, and let `D=j−i`.
Let `H(0)=0, H(1)=1` be ordinary Fibonacci numbers. Repeated substitution
gives `F(j)=H(D−1)·F(i)+H(D)·F(i+1)`. Since `D≥1`, `H(D)>0`:
the next term is uniquely determined by exact integer division. Walk
forward using addition, or backward using `F(k−1)=F(k+1)−F(k)`, to reach
the requested index. This proves both existence-based reconstruction and
the returned value's uniqueness.

The new Python, Go and Java `math` files use arbitrary-precision integers
directly. They need no chosen prime, modular inverse, or proof that a
denominator is invertible. This is the preferred teaching version in
these three languages. If `W=max(i,j,n)−min(i,j,n)`, there are `O(W)`
big-integer operations; coefficients have `O(W)` bits. A conservative
bit-time bound is `O(W²)`, with `O(W)` auxiliary live bits under the fixed
input-value bound. It is not a constant-cost `O(W)` integer algorithm.

The retained fixed-width `number_theory` files compute the same expression
modulo the prime `P=4294967291`. It exceeds the `4·10⁹+1` possible answers;
the representative above `P/2` denotes a negative result. Every relevant
Fibonacci denominator, with index 1 through 2000, is nonzero modulo `P`
(checked by exact recurrence), so Fermat inversion is valid. Products of reduced residues fit unsigned 64 bits. This gives `O(W)` fixed-width time and constant numeric
storage, and avoids external big-integer libraries in C++ and Rust.

Read all five values as whitespace-separated tokens. Indices can be
reversed, negative, adjacent, or outside the two given positions; leading
zeros and negative terms cause no special arithmetic case. The all-zero
sequence remains valid even at the most distant indices. Exact arithmetic
and the modular implementations were compared on independent recurrences,
including long zero ranges and queries outside the given interval.

## Optimized solutions

Go uses the modular reconstruction with fixed-width words. Java retains exact BigInteger arithmetic and stops early if both known terms are zero. Since H(D) is positive, the unknown adjacent term must then be zero as well. Addition forward and subtraction backward force every term to be zero. For other queries the coefficient recurrence and division are unchanged.

## Language notes

The modular Go version matched the running time of the big-integer version and used less memory. The Java shortcut also recorded lower time and memory than both Java alternatives. In modular Java the product may exceed signed long, but fits 64 unsigned bits. Multiplication preserves those bits and remainderUnsigned reduces them correctly.

Modular Python multiplies the unreduced difference by the inverse before reducing. This intermediate can exceed 64 bits. Python integers handle it exactly and its size is bounded independently of W.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1133_number_theory.cpp](1133_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(W) | AC | 0.001 s | 112 KB | 11341837 |
| [1133_math.go](1133_math.go) | Go 1.14 x64 | math | O(W²) bit time | AC | 0.031 s | 1472 KB | 11341832 |
| [1133_math.java](1133_math.java) | Java 1.8 | math | O(W²) bit time | AC | 0.109 s | 788 KB | 11341834 |
| [1133_math.py](1133_math.py) | Python 3.12 x64 | math | O(W²) bit time | AC | 0.078 s | 432 KB | 11341835 |
| [1133_number_theory.rs](1133_number_theory.rs) | Rust 1.75 x64 | number_theory | O(W) | AC | 0.015 s | 216 KB | 11341842 |
| [1133_number_theory.java](1133_number_theory.java) | Java 1.8 | number_theory | O(W) | AC | 0.125 s | 1700 KB | 11341839 |
| [1133_number_theory.py](1133_number_theory.py) | Python 3.12 x64 | number_theory | O(W) | AC | 0.078 s | 460 KB | 11341840 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1133_number_theory_optimized.go](1133_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(W) | AC | 0.031 s | 1072 KB | 11341845 |
| [1133_math_optimized.java](1133_math_optimized.java) | Java 1.8 | math | O(W²) bit time | AC | 0.093 s | 524 KB | 11341843 |
