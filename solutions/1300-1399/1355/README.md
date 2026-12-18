# 1355. The longest chain of successive multiples

[Timus 1355](https://acm.timus.ru/problem.aspx?space=1&num=1355) · difficulty 212 · number_theory

Original problem by Aleksandr Bikbaev, from the School Championship, March 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Taverns are numbered by positive integers, and from tavern n one may go
only to a tavern whose number is a multiple of n. A walk starts at
tavern a and must end at tavern b, with a mug of ale in every tavern on
the way, a and b included. For each of T ≤ 20 pairs with
1 ≤ a, b ≤ 10⁹, print the largest number of mugs, or 0 if b cannot be
reached.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains the integer T (0 ≤ T ≤ 20). Each of the next T lines contains two integers a and b (1 ≤ a, b ≤ 10⁹).

## Output

T lines with the answers.

## Checking

The checker compares the answer tokens in order, ignoring whitespace differences.

## Examples

### Example 1

Input:

```
5
8 26
5 40
7 567
6 6
9 18
```

Output:

```
0
4
5
1
2
```

## Solution

Every number on the walk divides the next one, so b is reachable only
when a divides b. Then each step multiplies the number by some factor
greater than 1, and the product of all the factors is q = b / a. To
visit as many taverns as possible, each factor should be a single
prime, so the number of steps is Ω(q), the count of prime factors of q
with repetition. The answer is 1 + Ω(q), counting tavern a itself.

Trial division up to √q ≤ 31 623 finds Ω(q). `O(T · √Q)`.

Pitfalls:

- a = b gives one mug, not zero (example);
- b smaller than a, or not a multiple of it, gives 0 (test 04);
- T can be 0, and then no answers are printed (test 02);
- Both q = 2²⁹ and q = 3·2²⁸ reach the maximum of 29 steps and 30 mugs (test 03). A thirtieth step would require q ≥ 2³⁰ > 10⁹.

## Optimized solutions

Python takes the gcd of q with the product of primes up to 1000. This gives each small prime divisor once. Factor that gcd and remove all copies of each divisor from q. The remainder has at most two prime factors because 1000³ is already the input bound. A remainder of one adds nothing. A larger remainder up to 10⁶ is prime. Above that, a composite has a prime divisor between 1001 and 31622, so a gcd with the second prime product distinguishes one factor from two.

## Language notes

Let Q be the largest integral ratio, or 1 if none. Trial division costs O(T√Q). With fixed products from the adjacent Python sieve generator, factoring the square-free gcd requires trials only through P = 1000. Counting repetitions costs O(log Q) per pair. Python traded more memory for lower time. Rust kept trial division and used byte I/O with constant working space, reducing memory at equal time.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1355_number_theory.cpp](1355_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(T·√Q) | AC | 0.015 s | 132 KB | 11285268 |
| [1355_number_theory.go](1355_number_theory.go) | Go 1.14 x64 | number_theory | O(T·√Q) | AC | 0.015 s | 1100 KB | 11285270 |
| [1355_number_theory.java](1355_number_theory.java) | Java 1.8 | number_theory | O(T·√Q) | AC | 0.078 s | 448 KB | 11285272 |
| [1355_number_theory.py](1355_number_theory.py) | Python 3.12 x64 | number_theory | O(T·√Q) | AC | 0.109 s | 392 KB | 11285271 |
| [1355_number_theory.rs](1355_number_theory.rs) | Rust 1.75 x64 | number_theory | O(T·√Q) | AC | 0.015 s | 212 KB | 11285273 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1355_number_theory_math_optimized.py](1355_number_theory_math_optimized.py) | Python 3.12 x64 | number_theory, math | O(T*(P+log Q)) bounded arithmetic, P=1000 | AC | 0.078 s | 576 KB | 11341772 |
| [1355_number_theory_optimized.rs](1355_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(T·√Q) time, O(1) space | AC | 0.015 s | 44 KB | 11325504 |
