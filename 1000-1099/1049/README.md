# 1049. The last digit of the number of divisors of a product

[Timus 1049](https://acm.timus.ru/problem.aspx?space=1&num=1049) · difficulty 249 · number_theory

Original problem by Stanislav Vasiliev, from the Ural State University Collegiate Programming Contest, March 25, 2000.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Ten integers `a1 … a10` are given, each from 1 to 10000. Find the last
digit of the number of positive divisors of the product `a1 · … · a10`.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

Ten integers, one per line.

## Output

One digit: the last digit of the number of divisors.

## Checking

The checker compares the answer tokens in order, ignoring whitespace differences.

## Examples

### Example 1

Input:

```
12
18
5
1
1
1
1
1
1
1
```

Output:

```
2
```

### Example 2

Input:

```
1
1
1
1
1
1
1
1
1
1
```

Output:

```
1
```

## Solution

If `P = p1^e1 · p2^e2 · … · pk^ek`, a divisor of `P` chooses each
exponent independently from `0` to `ei`, so `P` has
`(e1 + 1)(e2 + 1)…(ek + 1)` divisors.

The product itself can have 40 digits, but it is never needed: factor
each number by trial division up to its square root (at most 100 steps),
add the exponents of equal primes, and multiply the `(e + 1)` modulo 10.
`O(10 · √10000)`.

The simple programs retain O(D) prime/exponent records, where D is the
number of distinct factors across C=10 inputs, not a V=10000 exponent
array. Since the product of the six smallest primes is 30030, each input
contributes at most five distinct primes: D≤5C. C++ uses an ordered map;
the other bases use hash maps. Python/Rust also retain O(I) input storage,
where I is input length. These storage costs are separate from trial work.

Pitfalls:

- the exponents must be added over all ten numbers before the `+ 1`:
  `2 · 2` has 3 divisors, not `2 · 2`;
- a prime factor larger than the square root remains after the trial
  division and still counts;
- the last digit may be 0 (48 = `2^4 · 3` has 10 divisors).

## Optimized solutions

Java removes a trial factor from all ten residuals before using its exponent. When the next divisor squared exceeds the largest residual, all remaining factors above one are prime. Group equal residuals. Only a finalized factor may justify stopping on a zero last digit. With C = 10 and V = 10000 this takes O(C√V+C²) time and O(C) space.

All four variants combine exponents of equal primes before multiplying the incremented counts modulo ten. Go tests two and then only odd candidates for each number. Rust tries every integer starting at two. By the time a composite candidate is tested, its smaller prime factors have been removed from the residual. In either scan a residual above one is prime when the candidate squared exceeds it.

Go stores byte exponents and a list of the primes it touched. The largest exponent is 10 × 13 = 130. The six smallest primes have product 30030, so one input contributes at most five distinct primes. The arrays cost O(V) space and initialization, and factorization takes O(C√V) time.

CPython extracts powers of two from the lowest set bit, removes threes, then tries 6k±1. Its exponent dictionary needs O(C log V) entries at most.

## Language notes

The optimized Rust program reads each value through the C runtime and adds its prime exponents to a byte array. A single prime occurs at most 130 times across the ten factorizations. The program scans all V+1 counters, multiplying each incremented count into the answer modulo ten. This takes O(C√V+V) time and O(V) space. Rust matched the base time with less memory. Go and Java improved both measures. CPython was faster but used more memory than the basic implementation.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1049_number_theory.cpp](1049_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(10 · √10000) | AC | 0.015 s | 184 KB | 11278665 |
| [1049_number_theory.go](1049_number_theory.go) | Go 1.14 x64 | number_theory | O(10 · √10000) | AC | 0.031 s | 1108 KB | 11278667 |
| [1049_number_theory.java](1049_number_theory.java) | Java 1.8 | number_theory | O(10 · √10000) | AC | 0.140 s | 3880 KB | 11278675 |
| [1049_number_theory.py](1049_number_theory.py) | Python 3.12 x64 | number_theory | O(10 · √10000) | AC | 0.078 s | 456 KB | 11278673 |
| [1049_number_theory.rs](1049_number_theory.rs) | Rust 1.75 x64 | number_theory | O(10 · √10000) | AC | 0.015 s | 416 KB | 11278679 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1049_number_theory_optimized.go](1049_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(C sqrt(V)+V) time; O(V) space | AC | 0.015 s | 308 KB | 11328262 |
| [1049_number_theory_optimized.java](1049_number_theory_optimized.java) | Java 1.8 | number_theory | O(C sqrt(V)+C^2) time; O(C) space | AC | 0.078 s | 332 KB | 11342306 |
| [1049_number_theory_optimized.py](1049_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(C sqrt(V)) time; O(C log V) prime records | AC | 0.062 s | 556 KB | 11342247 |
| [1049_number_theory_optimized.rs](1049_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(10√M+M), M=10000 | AC | 0.015 s | 56 KB | 11342274 |
