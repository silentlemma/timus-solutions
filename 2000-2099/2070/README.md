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

L and R, 2 ≤ L ≤ R ≤ 10¹².

## Output

The number of satisfying integers in [L; R].

## Checking

The local exact comparator removes trailing whitespace from the complete actual and expected outputs with rstrip(), then compares them exactly. Leading and internal whitespace remain significant; it does not parse integers or normalize leading zeros.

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

`2070_number_theory_optimized.java`. Keep the prime-power complement proof. An odd-only byte sieve up to M=floor(sqrt(R)) counts prime squares; only bases up to floor(sqrt(M)) need higher even powers whose exponent plus one is prime. Correct integer square roots and division guards preserve boundary and overflow behavior. Byte flags trade more sieve storage than bit packing for simpler marking and scans; bytewise integer input and direct decimal output remove generic parsing. O(M log log M+sqrt(M) log R) conservative time, O(M) bytes. The quotient-value prime-count DP remains a separate alternative; every simple source is preserved.

Exact-source Java 1.8 #11327837 remains 0.109 s /892 KB. Its saved time rank 2/53 passes the shared criteria with memory ignored below 1024 KB; the row has NO asterisk. The separate quotient-DP Java receipt #11308164 is 0.125 s /492 KB: time 15/53 misses both top ten and ceil(15% of 53)=8, so THAT row keeps its existing asterisk. The preserved simple Java receipt #11309223 is 0.140 s /2584 KB, time 16/53 and memory 17/53, and does not cover the current target. Keep each receipt pair and all teaching sources unchanged; one displayed tick does not isolate a speedup.

- `2070_number_theory_optimized.java`: 0.109 s / 892 KB; retained teaching base `2070_number_theory.java` (Java 1.8): 0.14 s / 2584 KB.

Separate prime squares from higher qualifying even powers. Count primes up to the required square root with a quotient-value prime-count DP, whose states are the distinct integer quotients. Only the higher powers need an explicit sieve, and their prime bases lie below the fourth root. Count each qualifying exponent as in the simple number-theoretic proof and subtract prefix counts for the requested interval. Integer root corrections avoid floating-point boundary errors.

Here M=floor(sqrt(R)), F=1000 is the FIXED higher-power sieve limit, and P is the number of prime bases at most F. Each prime_count call stores two arrays of floor(sqrt(M))+1 counts; the two calls run sequentially. The DP uses O(sqrt(M)+F) slots, or O(sqrt(M)+F+I) including retained Rust text/Python input lines. A conservative complete bound is O(M^(3/4)+F log log F+P log R+I) time. Split primes at M^(1/4): at most O(M^(1/4)) iterations touch O(sqrt(M)) states each, and the remaining large-state work is bounded by sum M/p^2=O(M^(3/4)); descending small-state updates preserve the previous-prime layer. No DP array has M entries. Squares are counted by two prime-count calls; higher even powers start at four and are advanced by p^2. Counts and exponents fit small integers, while powers and the interval answer need 64-bit integers.

- `2070_number_theory_dp.cpp`: 0.015 s / 172 KB; base `2070_number_theory.cpp`: 0.015 s / 284 KB; relative change: time -0.0%, memory -39.4%.
- `2070_number_theory_dp.go`: 0.031 s / 1116 KB; base `2070_number_theory.go`: 0.031 s / 2136 KB; relative change: time -0.0%, memory -47.8%.
- `2070_number_theory_dp.java`: 0.125 s / 492 KB; base `2070_number_theory.java`: 0.140 s / 2584 KB; relative change: time -10.7%, memory -81.0%.
- `2070_number_theory_dp.py`: 0.093 s / 940 KB; base `2070_number_theory.py`: 0.109 s / 2772 KB; relative change: time -14.7%, memory -66.1%.
- `2070_number_theory_dp.rs`: 0.046 s / 228 KB; base `2070_number_theory.rs`: 0.046 s / 1200 KB; relative change: time -0.0%, memory -81.0%.

## Language notes

Current admission and markers use the shared [rating criteria](../../RATING_CRITERIA.md): top ten OR top 15% for every required metric and every family. Below 1024 KB compare time alone; otherwise compare both. With 1–10 exact-compiler rivals, ranks are replaced by reference min(3,count), allowing 15% regression and at least one displayed tick for time; take the larger time cap, not their sum. Exclude FOREIGN submissions below 0.015 s before counting/selecting compiler cohorts and comparing memory; floor only OUR time at 0.015 s. Prefer current compilers and record same-language historical fallback if there are no rivals. Separate first-place and 30%-improvement admission routes are obsolete.

The rank bullets from 1–2 November 2026 below are HISTORICAL; their slashes separate time/memory ranks or rival counts, not a rank denominator. Their old Java and empty-Rust coverage claims do not establish current admission.

- C++: preferred teaching base `2070_number_theory.cpp`; covering source `2070_number_theory.cpp`; time/memory places 1/1, other-author entries 76/76.

- Go: preferred teaching base `2070_number_theory.go`; covering source `2070_number_theory.go`; time/memory places 1/1, other-author entries 1/1.

- Java: preferred teaching base `2070_number_theory.java`; covering source `2070_number_theory.java`; time/memory places 1/1, other-author entries 3/3.

- Python/PyPy: preferred teaching base `2070_number_theory.py`; covering source `2070_number_theory.py`; time/memory places 1/1, other-author entries 13/13.

- Rust: preferred teaching base `2070_number_theory.rs`; covering source `2070_number_theory.rs`; time/memory places 1/1, other-author entries 0/0.

Current coverage: C++ base 284 KB and DP 172 KB pass time 1/77. ONE EXACT Go 1.14 rival #10947887 (0.062 s /10876 KB) gives limits 0.078 s /12507.40 KB; BOTH base 0.031 s /2136 KB and DP 0.031 s /1116 KB require and pass BOTH metrics. Java is covered by 892 KB #11327837, while DP 492 KB remains a measured miss as above. Python base 2772 KB passes BOTH time 1/20 and memory 2/20; DP 940 KB passes TIME ONLY 1/20. Rust has ZERO exact 1.75 rivals and ONE historical 1.58 rival: explicitly use the same-language fallback, with ordinary ranks 1/2. Base 0.046 s /1200 KB passes BOTH; DP 0.046 s /228 KB passes TIME ONLY. Do not apply the exact-compiler sparse override to a different version or call the old empty cohort a measured first place. Already suitable bases need no duplicate.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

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
| [2070_number_theory_dp.cpp](2070_number_theory_dp.cpp) | G++ 13.2 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F) space | AC | 0.015 s | 172 KB | 11308159 |
| [2070_number_theory_dp.go](2070_number_theory_dp.go) | Go 1.14 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F) space | AC | 0.031 s | 1116 KB | 11308162 |
| [2070_number_theory_dp.java](2070_number_theory_dp.java) \* | Java 1.8 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F) space | AC | 0.125 s | 492 KB | 11308164 |
| [2070_number_theory_dp.py](2070_number_theory_dp.py) | Python 3.12 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F+I) space | AC | 0.093 s | 940 KB | 11308156 |
| [2070_number_theory_dp.rs](2070_number_theory_dp.rs) | Rust 1.75 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F+I) space | AC | 0.046 s | 228 KB | 11308166 |
| [2070_number_theory_optimized.java](2070_number_theory_optimized.java) | Java 1.8 | number_theory | O(M log log M+sqrt(M) log R) time; O(M) bytes | AC | 0.109 s | 892 KB | 11327837 |

\* Accepted; this Java quotient-DP version misses the shared rating target: time 15/53 exceeds top ten and the top-15% cutoff 8. Its 492 KB memory is ignored below 1024 KB. The distinct 892 KB Java sieve version passes; this retained alternative may be optimized further.
