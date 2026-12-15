# 1012. Counting base-K numbers without two adjacent zeros, with long arithmetic

[Timus 1012](https://acm.timus.ru/problem.aspx?space=1&num=1012) · difficulty 181 · dp

Original problem: a harder version of [problem 1009](../1009/README.md).

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Count the `N`-digit numbers in base `K` (the first digit is not zero) whose
digits contain no two zeros in a row. `2 ≤ K ≤ 10`, `N ≥ 2`, `N + K ≤ 1800`.

Time limit: 0.5 seconds. Memory limit: 16 MB.

## Input

`N` and `K` in decimal notation, each on its own line.

## Output

The full count in decimal notation, without taking a modulus.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
4
2
```

Output:

```
5
```

### Example 2

Input:

```
3
10
```

Output:

```
891
```

## Solution

The recurrence is the one of [problem 1009](../1009/README.md): count valid
prefixes by their last digit, `zero` ending with `0` and `other` with a
nonzero digit:

- `zero' = other`;
- `other' = (zero + other) · (K - 1)`;

starting from `zero = 0`, `other = K - 1`, and the answer is `zero + other`
after `N` digits.

What changes is the size: the answer has up to
about 1 800 decimal digits, so it needs long arithmetic. Only two operations
are used — the sum of two long numbers and the product of a long number by a
small one — both linear in the length. Store a long number as an array of
"digits" in base `10^9`, least significant first: a digit times `K - 1` plus
a carry fits in 64 bits. `N` steps of `O(L)` work, where `L` is the length of
the answer in limbs: about `1800 · 200` operations.

Only the two current values are kept, so the memory is `O(L)` — keeping the
whole table of `N` long numbers would also fit, but there is no need.

Pitfalls:

- 64-bit integers overflow after about 20 digits: the small version's
  solution is wrong here;
- when printing base-`10^9` limbs, every limb but the most significant one
  must be padded with leading zeros to 9 digits.

## Optimized solutions

C++, Java and Rust fuse the sum and small multiplication in one pass over two arrays of 201 base-10⁹ limbs. Read both old limbs before overwriting either. With B = 10⁹ and incoming carry at most 17, the intermediate is at most 2(B−1)·9 + 17 = 18B−1, so a 64-bit value suffices and the next carry is also at most 17. All prefix counts are below Kᴺ ≤ 10ᴺ and N < 1800, so even 200 limbs suffice. The fixed arrays avoid per-step allocation. C++ and Rust save memory at equal time, while Java improves both metrics.

## Language notes

Go uses math/big, Python built-in integers and basic Java BigInteger. Basic C++ and Rust grow vectors of limbs. The O(N·L) bound includes arithmetic on L limbs and decimal conversion even with quadratic conversion, since L = O(N). Dynamic arithmetic needs O(L) live storage, fixed arrays reserve their full capacity. Add O(I) for versions retaining I input bytes.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1012_dp.cpp](1012_dp.cpp) | G++ 13.2 x64 | dp | O(N·L), L = length of the answer | AC | 0.015 s | 268 KB | 11278066 |
| [1012_dp.go](1012_dp.go) | Go 1.14 x64 | dp | O(N·L), L = length of the answer | AC | 0.015 s | 2056 KB | 11278067 |
| [1012_dp.java](1012_dp.java) | Java 1.8 | dp | O(N·L), L = length of the answer | AC | 0.125 s | 3860 KB | 11278076 |
| [1012_dp.py](1012_dp.py) | Python 3.12 x64 | dp | O(N·L), L = length of the answer | AC | 0.062 s | 340 KB | 11278071 |
| [1012_dp.rs](1012_dp.rs) | Rust 1.75 x64 | dp | O(N·L), L = length of the answer | AC | 0.015 s | 520 KB | 11278084 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1012_dp_optimized.cpp](1012_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N·L), L = length of the answer | AC | 0.015 s | 112 KB | 11307305 |
| [1012_dp_optimized.java](1012_dp_optimized.java) | Java 1.8 | dp | O(N·L), L = length of the answer | AC | 0.093 s | 424 KB | 11307307 |
| [1012_dp_optimized.rs](1012_dp_optimized.rs) | Rust 1.75 x64 | dp | O(N·L), L = length of the answer | AC | 0.015 s | 216 KB | 11307310 |
