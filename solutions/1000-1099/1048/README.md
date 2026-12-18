# 1048. Adding Two Numbers of Up to a Million Digits

[Timus 1048](https://acm.timus.ru/problem.aspx?space=1&num=1048) · difficulty 201 · implementation

Original problem by Stanislav Vasiliev and Alexander Klepinin, from the Ural State University Collegiate Programming Contest, March 25, 2000.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Two positive integers have `N` digits each (`1 ≤ N ≤ 10^6`, leading zeros
allowed), and their sum also fits in `N` digits. They are given in
columns: line `i` holds the `i`-th digit of each number. Print the sum as
exactly `N` digits.

Time limit: 2 seconds. Memory limit: 16 MB.

## Input

`N`, then `N` lines with two digits separated by a space.

## Output

The `N` digits of the sum on one line.

## Checking

Compare one token with all N digits, including leading zeros. Generated million-digit cases cover long carry chains, sparse operands and chains separated by columns that stop a carry.

## Examples

### Example 1

Input:

```
4
0 3
5 4
6 1
8 7
```

Output:

```
3985
```

### Example 2

Input:

```
3
0 0
4 5
5 5
```

Output:

```
100
```

## Solution

Add columns from right to left. For column sum `s` and incoming
carry `c`, write `(s + c) mod 10` and pass `(s + c) div 10` to the left.
Initially the carry is zero. Since `0 ≤ s ≤ 18`, every carry is 0 or 1
and the temporary value is at most 19. Inductively the processed suffix
contains exactly the low digits of its sum, with the remaining carry
passed left. The promise that the sum fits `N` digits makes the final
carry zero. Keep all `N` digits, including leading zeros; do not strip
them or output an extra carry digit.

## Optimized solutions

Rust reads buffered blocks, saving the first digit if a pair crosses a block boundary. It retains only the column sums and overwrites them with the result. Compared with retaining the full input, this used less memory at the same recorded time.

## Language notes

C++, Go and Java buffer input and reuse the column-sum array for output. Basic Rust also keeps the input. Python strips whitespace from the byte stream and separates the two operands before adding. Every version takes O(N) time and O(N) space.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1048_implementation.cpp](1048_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 1184 KB | 11278646 |
| [1048_implementation.go](1048_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.062 s | 1976 KB | 11278650 |
| [1048_implementation.java](1048_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.140 s | 2080 KB | 11278656 |
| [1048_implementation.py](1048_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.406 s | 10360 KB | 11278662 |
| [1048_implementation.rs](1048_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 10248 KB | 11278658 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1048_implementation_optimized.rs](1048_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 1156 KB | 11341563 |
