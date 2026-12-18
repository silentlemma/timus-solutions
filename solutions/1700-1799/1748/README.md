# 1748. The Most Complex Number

[Timus 1748](https://acm.timus.ru/problem.aspx?space=1&num=1748) · difficulty 268 · number_theory

Original problem by Petr Lezhankin, from the Ufa SATU Contest at the Petrozavodsk summer training camp, August 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

The complexity of a number is the number of its divisors. For each
given n, find the most complex number from 1 to n, the smallest one if
several tie, and its complexity.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

The first line contains the number of queries t (1 ≤ t ≤ 100). Each of the next t lines contains one integer n (1 ≤ n ≤ 10¹⁸).

## Output

For each query in input order, print two space-separated integers on a separate line — the smallest number of maximum complexity in [1, n] and its divisor count.

## Checking

Compare exactly 2T tokens: each selected number and its divisor count, in query order. Whitespace is ignored; integer spelling and token count must match. There is no numerical tolerance or alternative tied answer: the smallest number is required.

## Examples

### Example 1

Input:

```
6
2
15
50
500
5000
50000
```

Output:

```
2 2
12 6
48 10
360 24
2520 48
45360 100
```

## Solution

The number of divisors of p₁^a₁ · p₂^a₂ · … is (a₁ + 1)(a₂ + 1)…, which
depends only on the exponents. Putting the largest exponents on the
smallest primes gives the smallest number with those exponents, so the
answer is always of the form 2^a · 3^b · 5^c · … with
a ≥ b ≥ c ≥ … on consecutive primes. There are only a few tens of
thousands of such numbers up to 10¹⁸, and positive exponents can use only the first 15 primes, through 47. Their product is 614889782588491410≤10¹⁸; multiplying by the next prime 53 gives 32589158477190044730>10¹⁸. The source arrays include 53, but the multiplication guard never admits it.

List them all by a search over the exponents, sort them, and walk up
keeping the best so far: a number replaces the best only with strictly
more divisors, which keeps the smallest on ties. Each query is then a
binary search for the last listed number not above n.
`O(K log K + t log K)` for the K = 32 749 listed numbers.

The simple versions retain K candidates, sorted values and prefix-best data: O(K) storage. C++/Go stream queries and answers; Java/Python/Rust also retain O(T) output or query data. Recursion in C++/Go/Java/Rust uses at most 16 active frames including the root; the Python base instead has an explicit pending stack bounded by K. Sorting scratch is no larger than O(K). If I is the physical input size, whole-input Python/Rust additionally use O(I), so their peak is O(I+K+T). Fixed library buffers and object/allocator overhead are separate. The bound assumes fixed-width arithmetic for n≤10¹⁸; a division guard precedes multiplication. The enumerated candidates have at most 103680 divisors, fitting the compact 32-bit counters; values need 64 bits. Python integers remain arbitrary precision.

The compact versions retain only the frontier and the T queries, plus bounded recursion and O(T) buffered output where used: O(R+T) algorithmic storage, or O(I+R+T) with whole-input Python/Rust. R means the largest frontier during enumeration, not just its final length. C++/Go/Rust keep typed record vectors; Java keeps separate long/int arrays, and Python two lists of integer objects. Array growth and shifts may need O(R) temporary space. C++ reserves a fixed 100-query array, and Java uses a fixed 4096-byte input buffer; compact Go still uses fmt scanning/printing. The compact time bound O(CR+T log R) includes shifting records at insertion; C still counts all generated candidates, even rejected ones. Historical paired measurements below are observations, not universal speed guarantees.

For n = 100 the answer is 60 = 2² · 3 · 5 with 3 · 2 · 2 = 12 divisors.

Pitfalls:

- multiplying near 10¹⁸ can overflow 64 bits; check the bound by
  division before multiplying;
- on ties the smaller number wins: 2 and 3 both have two divisors.

For a small independent check, start all divisor counts at zero. For each d increment the count of every multiple of d, then scan in increasing order and update the answer only on a strict count increase.

## Optimized solutions

Enumerate nonincreasing prime exponents only up to the largest requested bound. Maintain the nondominated frontier ordered by value, with strictly increasing divisor counts. A predecessor with at least as many divisors makes a new candidate useless; otherwise remove following records with no greater count. This preserves every possible best answer and keeps the smallest value on ties. Queries binary-search the compact frontier instead of storing and sorting all generated candidates and separate prefix-best arrays.

Here C counts generated exponent candidates, R is the largest frontier size and T the number of queries; frontier insertion may shift R entries.

## Language notes

In the recorded runs the optimized versions compared with their basic counterparts as follows.

- C++, Go, Rust — lower memory at the same time.
- Java, Python — lower time and memory.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1748_number_theory.cpp](1748_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(K log K + t log K) | AC | 0.015 s | 1904 KB | 11308921 |
| [1748_number_theory.go](1748_number_theory.go) | Go 1.14 x64 | number_theory | O(K log K + t log K) | AC | 0.031 s | 5404 KB | 11289533 |
| [1748_number_theory.java](1748_number_theory.java) | Java 1.8 | number_theory | O(K log K + t log K) | AC | 0.187 s | 8084 KB | 11289536 |
| [1748_number_theory.py](1748_number_theory.py) | Python 3.12 x64 | number_theory | O(K log K + t log K) | AC | 0.187 s | 6476 KB | 11308922 |
| [1748_number_theory.rs](1748_number_theory.rs) | Rust 1.75 x64 | number_theory | O(K log K + t log K) | AC | 0.031 s | 1368 KB | 11289537 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1748_number_theory_optimized.cpp](1748_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(CR+T log R) | AC | 0.015 s | 168 KB | 11309275 |
| [1748_number_theory_optimized.go](1748_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(CR+T log R) | AC | 0.031 s | 1136 KB | 11309278 |
| [1748_number_theory_optimized.java](1748_number_theory_optimized.java) | Java 1.8 | number_theory | O(CR+T log R) | AC | 0.109 s | 488 KB | 11309276 |
| [1748_number_theory_optimized.py](1748_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(CR+T log R) | AC | 0.093 s | 536 KB | 11309274 |
| [1748_number_theory_optimized.rs](1748_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(CR+T log R) | AC | 0.031 s | 224 KB | 11309279 |
