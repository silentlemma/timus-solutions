# 1356. Something Easier

[Timus 1356](https://acm.timus.ru/problem.aspx?space=1&num=1356) · difficulty 298 · number_theory

Original problem by Aleksandr Bikbaev, from the School Championship, March 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

For each of T ≤ 20 numbers N, 2 ≤ N ≤ 10⁹, write N as a sum of as few
primes as possible and print those primes.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains the number of cases T (0 ≤ T ≤ 20). Each of the next T lines contains one integer N.

## Output

For each N, one line with the primes. Any sum with the fewest primes is
accepted.

## Checking

Custom checker (`judging: checker`): T nonempty answer lines in query order, each with the minimum number of prime terms summing to N. Different shortest decompositions and spacing are accepted; blank lines are ignored. T=0 has no answer lines.

## Examples

### Example 1

Input:

```
8
11
4
21
35
42
49
9
25
```

Output:

```
11
2 2
2 19
3 3 29
5 37
2 47
2 7
2 23
```

## Solution

- If N is prime, one prime is enough.
- If N is even, two primes are enough: Goldbach's conjecture is unproven
  but has been checked far beyond 10⁹. Try p = 2, 3, 4, … until p and
  N − p are both prime.
- If N is odd, a sum of two primes must contain 2, since two odd primes
  add up to an even number. So two primes work exactly when N − 2 is
  prime.
- Otherwise three primes are needed and enough: take the largest prime
  p ≤ N − 4. The rest N − p is even and at least 4, so it splits into
  two primes as above.

Miller–Rabin with fixed bases 2,3,5,7 is used for N ≤ 10⁹. The historical checks reported prime gaps below 300 and smallest Goldbach prime at most 919 over 200000 even numbers near 10⁹. This sample does not bound every query. Let g be the maximum number of candidates tested across all search branches of one query: O(Tg log N) modular operations, conservatively O(TN log N) worst case, treating bounded word multiplication/remainder as constant cost.

Primality state and at most three terms use O(1) words. Simple C++/Go stream output with bounded I/O buffers; Java retains O(T log N) output characters. Python/Rust retain input and answers, O(I+T log N) bytes for I input bytes. Optimized Go uses fixed 64-byte input and 1024-byte output arrays, O(1) storage under T≤20,N≤10⁹; at most 660 output bytes are needed. Full input processing adds O(I) work.

Pitfalls:

- an odd N never splits into two odd primes, so the case with 2 must
  be checked separately (`21 = 2 + 19` in the example);
- 4 = 2 + 2 is the only even split that uses 2 (test 03);
- the rest after the largest prime must be at least 4, since 2 is not
  a sum of two primes;
- T can be 0 (test 04).

The answers were checked to be primes with the right sum and the fewest
terms for every N up to 20 000 and for 2 000 random N up to 10⁹, and
the Miller–Rabin test was compared with trial division on 203 000
numbers. The tests are judged by a checker that accepts any shortest
sum.

## Optimized solutions

Go handles 4=2+2 directly. For larger even targets both primes must be odd, so it tests only odd candidates starting at 3. If an odd composite cannot use 2 plus a prime, start with 3 and split the even remainder N−3. This avoids a separate downward prime search. The bounded-domain existence argument and primality test remain the same.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Go** — less time, less memory.

## Language notes

These notes describe the simple implementations.

- The products in Miller–Rabin stay below 10¹⁸, so 64-bit integers are
  enough in every language.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1356_number_theory.cpp](1356_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(T·g·log N) | AC | 0.015 s | 192 KB | 11285274 |
| [1356_number_theory.go](1356_number_theory.go) | Go 1.14 x64 | number_theory | O(T·g·log N) | AC | 0.031 s | 1100 KB | 11285275 |
| [1356_number_theory.java](1356_number_theory.java) | Java 1.8 | number_theory | O(T·g·log N) | AC | 0.109 s | 516 KB | 11285277 |
| [1356_number_theory.py](1356_number_theory.py) | Python 3.12 x64 | number_theory | O(T·g·log N) | AC | 0.109 s | 664 KB | 11285276 |
| [1356_number_theory.rs](1356_number_theory.rs) | Rust 1.75 x64 | number_theory | O(T·g·log N) | AC | 0.015 s | 224 KB | 11285279 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1356_number_theory_optimized.go](1356_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(T·g·log N) | AC | 0.015 s | 308 KB | 11311220 |
