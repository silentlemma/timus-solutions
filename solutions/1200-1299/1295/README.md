# 1295. Trailing decimal zeros from modular powers

[Timus 1295](https://acm.timus.ru/problem.aspx?space=1&num=1295) · difficulty 151 · number_theory

Original problem by Den Raskovalov, from the Ninth Open Team Programming Contest for Schoolchildren, March 13, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

How many zeros does the decimal number 1ⁿ + 2ⁿ + 3ⁿ + 4ⁿ end with,
for 1 ≤ n ≤ 300 000?

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

One integer n, `1 ≤ n ≤ 300000`.

## Output

The number of trailing zeros.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
8
```

Output:

```
0
```

### Example 2

Input:

```
7
```

Output:

```
2
```

## Solution

The sum has more than 180 000 digits for the largest n, but its trailing
zeros are limited by the power of 2 in it. Let S = 1ⁿ + 2ⁿ + 3ⁿ + 4ⁿ.

- n = 1: S = 10, one zero.
- Even n: 1ⁿ + 3ⁿ ≡ 1 + 1 = 2 (mod 4), and 2ⁿ, 4ⁿ are multiples of 4,
  so S is divisible by 2 but not by 4.
- Odd n ≥ 3: 3ⁿ ≡ 3 (mod 8), so 1ⁿ + 3ⁿ ≡ 4 (mod 8), while 2ⁿ and 4ⁿ
  are multiples of 8; S is divisible by 4 but not by 8.

So S never ends in three zeros, and S mod 100 decides everything: 2
zeros if it is 0, 1 zero if it ends in 0, none otherwise. The four
powers modulo 100 come from fast exponentiation. `O(log n)`.

In fact the answer depends only on n mod 20: 0 when 4 divides n, 2
when n leaves 3 mod 4 or 5 mod 20, and 1 otherwise. The solutions
compute it directly rather than rely on this table.

Pitfalls:

- n leaving 1 mod 4 usually gives one zero, but n = 5, 25, … give two
  (tests 05 and 06);
- the full sum can be built with big integers, but it is never needed:
  only its last two digits matter.

The results were compared with the exact big-integer sum for every n
up to 3000.

For the direct formula, modulo 5 the sum is nonzero exactly when n is divisible by 4, so those cases have no trailing zero. An even n not divisible by 4 has exactly one factor two, so it has one zero. For odd n≥3, expanding 4=(5−1) and 3=(5−2) modulo 25 gives S≡5n(1+2^(n−1)). If n≡3 mod4 the parenthesis is zero modulo 5; if n≡1 mod4 it equals two modulo 5, requiring n≡0 mod5, or n≡5 mod20. Combined with the modulo-8 bound, these and only these odd cases have two zeros. n=1 separately gives one. Thus the closed formula follows, without an embedded answer sequence.

## Optimized solutions

Java replaces modular powers with the proved congruence formula: zero for n mod4=0, two for n mod4=3 or n mod20=5, otherwise one. Direct decimal input and constant answer bytes avoid Scanner and general formatting. Arithmetic and scalar storage are O(1), plus O(I) input scanning. The superseded buffered modular-power adapter is archived privately with its comments; the readable Scanner modular-power algorithm remains.

Python keeps the modulo-100 proof and computes the three built-in modular powers directly rather than iterating a generator over the bases. It flushes output before direct process exit. This retains O(log n) bounded modular work and O(1) numeric state, plus input handling; it does not construct huge powers or improve the asymptotic algorithm. Its selected CPython pair has lower time and higher memory than its basic, with both below the memory-waiver threshold. Go keeps modular exponentiation but replaces general fmt input/output with decimal conversion and a reusable output buffer, retaining the complete small input bytes. Its selected pair ties time and lowers memory. All measured costs refer to complete programs on their listed runtimes.

## Language notes

The cached numerical audit qualifies basic C++/Rust and the retained optimized Java/Go/CPython sources. Basic Go/Java/Python remain for readability without requiring their own fast ratings. The current implementation rows contain exact-source Accepted pairs; historical runtimes are not mixed with them. Qualification follows the shared [rating criteria](../../RATING_CRITERIA.md), using paired measurements from each source and runtime. A candidate strictly below 1024 KB is compared on time only. Basic versions remain for correctness and readability; an already qualifying basic covers its family without a duplicate. Different runtimes and single timer ticks do not establish causal algorithmic speedups.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1295_number_theory.cpp](1295_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(log n) | AC | 0.015 s | 128 KB | 11284634 |
| [1295_number_theory.go](1295_number_theory.go) | Go 1.14 x64 | number_theory | O(log n) | AC | 0.031 s | 1080 KB | 11284638 |
| [1295_number_theory.java](1295_number_theory.java) | Java 1.8 | number_theory | O(log n) | AC | 0.125 s | 1600 KB | 11284648 |
| [1295_number_theory.py](1295_number_theory.py) | Python 3.12 x64 | number_theory | O(log n) | AC | 0.093 s | 464 KB | 11284644 |
| [1295_number_theory.rs](1295_number_theory.rs) | Rust 1.75 x64 | number_theory | O(log n) | AC | 0.046 s | 240 KB | 11284651 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1295_math_optimized.java](1295_math_optimized.java) | Java 1.8 | math | O(1) arithmetic/storage + decimal input | AC | 0.078 s | 340 KB | 11327403 |
| [1295_number_theory_optimized.py](1295_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(log n) | AC | 0.062 s | 660 KB | 11327024 |
| [1295_number_theory_optimized.go](1295_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(log n) | AC | 0.031 s | 932 KB | 11331007 |

