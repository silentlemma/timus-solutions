# 2070. Prime powers with a prime number of divisors

[Timus 2070](https://acm.timus.ru/problem.aspx?space=1&num=2070) · difficulty 235 · number_theory

Original problem by Alexey Danilyuk, from the Ural Regional Team Programming Contest 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

One person calls an integer interesting when it is prime, another when
its number of positive divisors is prime. An integer is satisfying when
both agree, either way. Count the satisfying integers in [L; R]. The
limits are 2 seconds and 64 MB.

## Input

The only input line contains the integers L and R, 2 ≤ L ≤ R ≤ 10¹².

## Output

The number of satisfying integers in [L; R].

## Checking

The local checker normalizes line endings and ignores trailing whitespace. Leading spaces and extra tokens matter.

## Examples

### Example 1

Input:

```
8 18
```

Output:

```
9
```

### Example 2

Input:

```
25 25
```

Output:

```
0
```

### Example 3

Input:

```
60 150
```

Output:

```
88
```

## Solution

A prime has 2 divisors, and 2 is prime, so both call every prime
interesting. A composite number is satisfying unless its number of
divisors is prime. For x = p₁^a₁ · … · pₛ^aₛ that number is
(a₁ + 1) · … · (aₛ + 1), and a product is prime only when it has a
single factor. So the unsatisfying numbers are exactly the powers p^k
of a prime with k ≥ 2 and k + 1 prime, and the answer is
R − L + 1 minus their count in [L; R].

Since p^k ≤ 10¹² with k ≥ 2, every such p is at most 10⁶. A sieve up to
10⁶ gives the primes, and for each prime p with p² ≤ R the powers
p², p³, … up to R are walked, counting those at least L whose exponent
plus one is prime. Primes above 10⁴ only have the square, so the walk
is short; the total work is dominated by the sieve, O(N log log N) with
N = 10⁶.

The preceding power walk describes the simple C++, Go, Java and Rust versions. Simple Python instead counts prime squares at once: subtract the sum of composite flags in the sieve slice [isqrt(L-1)+1, isqrt(R)] from its length. It then enumerates powers starting at p^3 for prime bases up to a conservative cube-root bound, retaining only exponents whose successor is prime. Cubes themselves have four divisors and contribute nothing. Slice copies and the full sieve still use O(N) bytes; this is a distinct implementation of the same complement proof.

Use unit-cost arithmetic for the bounded integers. The simple fixed sieve has N=10^6 entries and O(N log log N) time. C++ packs its flags into O(N) bits; Go, Java, Rust and Python use O(N) bytes, including Python slice temporaries. If I is input-text length, the two Rust versions also retain O(I) input text, and Python holds an input line of at most I bytes; their bounds include I.

In own example 1, only 9=3^2 and 16=2^4 are excluded from 8..18, leaving 9. Example 2 is 25=5^2 alone, so the answer is 0. In example 3 the excluded values are 64=2^6,81=3^4 and 121=11^2;91 integers minus 3 gives 88.

## Optimized solutions

Separate prime squares from higher qualifying even powers. Count primes up to the required square root with a quotient-value prime-count DP, whose states are the distinct integer quotients. Only the higher powers need an explicit sieve, and their prime bases are at most the fourth root of R. Count each qualifying exponent as in the simple number-theoretic proof and subtract prefix counts for the requested interval. Integer root corrections avoid floating-point boundary errors.

Here M=floor(sqrt(R)), F=1000 is the FIXED higher-power sieve limit, and P is the number of prime bases at most F. For n ≥ 2, prime_count(n) uses two arrays of floor(sqrt(n))+1 counts, each of length at most floor(sqrt(M))+1; the two calls run sequentially. The DP uses O(sqrt(M)+F) slots, or O(sqrt(M)+F+I) including retained Rust text/Python input lines. A conservative complete bound is O(M^(3/4)+F log log F+P log R+I) time. Split primes at M^(1/4): at most O(M^(1/4)) iterations touch O(sqrt(M)) states each, and the remaining large-state work is bounded by sum M/p^2=O(M^(3/4)); descending small-state updates preserve the previous-prime layer. Squares are counted by two prime-count calls; higher even powers start at four and are advanced by p^2. Counts and exponents fit small integers, while powers and the interval answer need 64-bit integers.

Initially g(v) = v − 1 counts the numbers from 2 to v. Before processing p it counts primes below p and survivors with no smaller prime divisor. Thus g(p) > g(p−1) detects a prime. For v ≥ p² in descending order subtract g(⌊v/p⌋) − g(p−1) from g(v). These are the surviving cofactors at least p, so exactly the composites with least prime factor p disappear. Descending order reads the old counts. After p reaches ⌊√n⌋, every composite has disappeared and g(n) = π(n). For n < 2 the answer is zero.

## Language notes

Java alone uses a byte sieve on odd numbers up to M. It counts prime squares directly, then enumerates higher even powers for bases up to floor(√M). Corrected roots and division before multiplication keep interval boundaries exact. This takes O(M log log M + √M log R) time and O(M) bytes.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2070_number_theory.cpp](2070_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(N log log N+I) time; O(N) bits | AC | 0.015 s | 284 KB | 11309222 |
| [2070_number_theory.go](2070_number_theory.go) | Go 1.14 x64 | number_theory | O(N log log N+I) time; O(N) bytes | AC | 0.031 s | 2136 KB | 11294446 |
| [2070_number_theory.java](2070_number_theory.java) | Java 1.8 | number_theory | O(N log log N+I) time; O(N) bytes | AC | 0.140 s | 2584 KB | 11309223 |
| [2070_number_theory.py](2070_number_theory.py) | Python 3.12 x64 | number_theory | O(N log log N+I) time; O(N+I) space | AC | 0.109 s | 2772 KB | 11309224 |
| [2070_number_theory.rs](2070_number_theory.rs) | Rust 1.75 x64 | number_theory | O(N log log N+I) time; O(N+I) space | AC | 0.046 s | 1200 KB | 11309225 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2070_number_theory_dp_optimized.cpp](2070_number_theory_dp_optimized.cpp) | G++ 13.2 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F) space | AC | 0.015 s | 172 KB | 11308159 |
| [2070_number_theory_dp_optimized.go](2070_number_theory_dp_optimized.go) | Go 1.14 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F) space | AC | 0.031 s | 1116 KB | 11308162 |
| [2070_number_theory_dp_optimized.py](2070_number_theory_dp_optimized.py) | Python 3.12 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F+I) space | AC | 0.093 s | 940 KB | 11308156 |
| [2070_number_theory_dp_optimized.rs](2070_number_theory_dp_optimized.rs) | Rust 1.75 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F+I) space | AC | 0.046 s | 228 KB | 11308166 |
| [2070_number_theory_optimized.java](2070_number_theory_optimized.java) | Java 1.8 | number_theory | O(M log log M+sqrt(M) log R) time; O(M) bytes | AC | 0.109 s | 892 KB | 11327837 |
