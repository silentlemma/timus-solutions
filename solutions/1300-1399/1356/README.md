# 1356. Something Easier

[Timus 1356](https://acm.timus.ru/problem.aspx?space=1&num=1356) · difficulty 298 · number_theory

Original problem by Aleksandr Bikbaev, from the School Championship, March 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

For each of T ≤ 20 numbers N, 2 ≤ N ≤ 10⁹, write N as a sum of as few
primes as possible and print those primes.

Time limit: 1 second. Memory limit: 64 MB.

## Input

T, then T lines with N.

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

Primality state and at most three terms use O(1) words. Simple C++/Go stream output with bounded I/O buffers; Java retains O(T log N) output characters. Python/Rust retain input and answers, O(I+T log N) bytes for I input bytes. Fast Go/Rust have fixed 64-byte input and 1024-byte output arrays, O(1) storage under T≤20,N≤10⁹; at most 660 output bytes fit. Full input processing adds O(I) work.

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

Go and Rust retain the primality test and minimum-term case distinction but change both searches: the base checks consecutive pair candidates and, when three terms are needed, searches down for the largest prime leaving at least four. Fast versions handle 4=2+2 separately, otherwise try only odd pair candidates starting at 3; when one and two terms fail for odd N, fix the first term at 3 and split even N−3≥4. Parity excludes any omitted pair containing 2 except N=4. The same bounded-domain Goldbach premise makes the remaining pair exist, so three terms are still minimal. Fixed byte buffers replace formatted temporary strings; Go completes short writes, Rust uses its C entry point and CRT/POSIX byte I/O.

The accepted Rust 1.75 x64 run takes 0.031 s versus 0.015 s for the base and uses 60 KB versus 224 KB.

Reuse the qualifying C++/Java/Python bases without identical copies. Shared [criteria](../../RATING_CRITERIA.md) exclude memory only strictly below 1024 KB, require both at exactly 1024 KB, exclude rival times below 0.015 s and floor only our time. C++ time1/49 and Java10/26 pass top ten. Python uses four exact CPython rivals: the third reference gives a 0.50255 s time limit, passed by #11285276, 0.109 s / 664 KB; its stale star is removed. Go and Rust use same-language older-compiler fallback cohorts, with all listed versions passing. No separate first-place or improvement admission rule applies.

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
| [1356_number_theory_optimized.rs](1356_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(T·g·log N) | AC | 0.031 s | 60 KB | 11311225 |
