# 1528. Sequence

[Timus 1528](https://acm.timus.ru/problem.aspx?space=1&num=1528) · difficulty 272 · math

Original problem by Dmitry Gozman, from Dmitry Gozman Contest 1 at the Petrozavodsk Winter Training Camp, January 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

With f(1) = g(1) = 1,
f(n) = 1 + f(1)g(1) + … + f(n − 1)g(n − 1) and
g(n) = 1 + 2g(1) + … + 2g(n − 1) − g(n − 1)². For up to 5000 cases
(1 ≤ n ≤ 10000, 2 ≤ p ≤ 2·10⁹), print f(n) mod p.

Time limit: 3 seconds. Memory limit: 64 MB.

## Input

Pairs n and p, one per line, ending with 0 0.

## Output

f(n) mod p for each case.

## Checking

Repository tests compare the complete output after stripping trailing whitespace only. Print one decimal residue per query, in input order, and no answer for the 0 0 terminator. Leading whitespace, internal line changes and extra tokens are significant.

## Examples

### Example 1

Input:

```
3 5
6 11
8 16
0 0
```

Output:

```
1
5
0
```

## Solution

Induction gives g(n)=n: substituting g(i)=i in its recurrence yields 1+(n−1)n−(n−1)²=n. Subtract consecutive f recurrences to get f(n)=n·f(n−1), hence f(n)=n!. For n≥p the answer is zero because p is a factor; this does not require p to be prime. Otherwise the native teaching versions multiply factors modulo p, O(n) bounded-width arithmetic operations per case and O(Σn) overall. Pairing adjacent factors reduces the number of remainders in the native optimized versions. Their largest intermediate is below (2·10^9)·10000²=2·10^17 and fits signed 64 bits. Python instead reuses sparse exact factorial checkpoints across queries.

Python arithmetic is not unit-cost multiplication. Let N be the precomputation limit, Q the number of queries, and D(x) the number of fixed-size bigint limbs in x!; D(x)=O(x log x), with D=D(N). Under these bounds every individual factor and modulus fits a fixed number of machine words. The teaching file always precomputes through N=10000, saves every B=100th factorial, and has O(N·D) preprocessing word work and O((N/B+1)·D) stored limbs as conservative upper bounds. A nonzero-path query reduces a D(n)-limb checkpoint by a bounded-width modulus and performs fewer than B ordinary modular products: O(D(n)+B) word work.

The optimized file uses B=256 and chooses N as the largest queried n<p. A block product has at most O(B) limbs. Using schoolbook upper bounds, constructing each block costs O(B²) word work and multiplying it into the current checkpoint O(B·D); over N/B blocks this is O(N·(D+B)) preprocessing work. Faster bigint multiplication may improve this bound; an O(N) count of factor multiplications is not an O(N) time claim. Each query costs at most O(D(n)+B²) word work, including a cache-miss tail product; there are only 64 tail-cache entries, with verified n keys. Live arithmetic storage is O((N/B+1)·D + D + 64B) limbs. Both Python files also retain O(Q) answers or packed queries and O(I) input/token bytes; output is O(Q) characters because p is bounded. Native arithmetic state is O(1), but both Java versions build O(Q) output, simple Rust stores parsed cases/output, and optimized Rust retains O(I) input despite streaming its output. Native C++ and Go use bounded I/O buffers.

Pitfalls:

- the formulas look heavy, but g(n) = n and f(n) = n! (all tests);
- n ≥ p gives 0 at once (test 02, gen3);
- p reaches 2·10⁹, so the products need 64 bits (test 03, gen1);
- a prime p just above n is a good check: Wilson's theorem gives
  (p − 1)! ≡ −1 (test 05).

## Optimized solutions

After the same reduction to factorial modulo the requested modulus, native implementations multiply adjacent factors together before taking a remainder. The stated bounds keep this product within signed 64-bit arithmetic; neither primality nor modular inverses are assumed. Python builds exact sparse factorial checkpoints and short block products with compiled big-integer multiplication, reusing a tail only for repeated equal arguments. These products are computed from the input bounds, not stored answer constants. The write-up's simple factorial recurrence remains valid for both implementations.

- `1528_math_optimized.cpp`: 0.203 s / 112 KB; base `1528_math.cpp`: 0.328 s / 132 KB; relative change: time -38.1%, memory -15.2%.
- `1528_math_optimized.go`: 0.218 s / 916 KB; base `1528_math.go`: 0.343 s / 1224 KB; relative change: time -36.4%, memory -25.2%.
- `1528_math_optimized.java`: 0.375 s / 840 KB; base `1528_math.java`: 0.609 s / 904 KB; relative change: time -38.4%, memory -7.1%.
- `1528_math_optimized.py`: 0.359 s / 1388 KB; base `1528_math.py`: 0.359 s / 17900 KB; relative change: time -0.0%, memory -92.2%.
- `1528_math_optimized.rs`: 0.156 s / 444 KB; base `1528_math.rs`: 0.250 s / 520 KB; relative change: time -37.6%, memory -14.6%.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

Historical 1–2 November 2026 comparison under the superseded profile; names and ranks below are historical labels, not current admission decisions. Current cached coverage is verified for all five families, including the one-peer Go reference rule and older-version Rust fallback:

- C++: preferred teaching base `1528_math.cpp`; covering source `1528_math_optimized.cpp`; time/memory places 3/1, other-author entries 58/58.

- Go: preferred teaching base `1528_math.go`; covering source `1528_math.go`; time/memory places 1/1, other-author entries 0/0.

- Java: preferred teaching base `1528_math.java`; covering source `1528_math_optimized.java`; time/memory places 1/1, other-author entries 4/4.

- Python/PyPy: preferred teaching base `1528_math.py`; covering source `1528_math_optimized.py`; time/memory places 3/1, other-author entries 5/5.

- Rust: preferred teaching base `1528_math.rs`; covering source `1528_math.rs`; time/memory places 1/1, other-author entries 0/0.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1528_math.cpp](1528_math.cpp) | G++ 13.2 x64 | math | O(n) per case | AC | 0.328 s | 132 KB | 11287420 |
| [1528_math.go](1528_math.go) | Go 1.14 x64 | math | O(n) per case | AC | 0.343 s | 1224 KB | 11287421 |
| [1528_math.java](1528_math.java) | Java 1.8 | math | O(n) per case | AC | 0.609 s | 904 KB | 11287423 |
| [1528_math.py](1528_math.py) | Python 3.12 x64 | math | pre O(N*D); query O(D(n)+B), B=100 | AC | 0.359 s | 17900 KB | 11287422 |
| [1528_math.rs](1528_math.rs) | Rust 1.75 x64 | math | O(n) per case | AC | 0.250 s | 520 KB | 11287424 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1528_math_optimized.cpp](1528_math_optimized.cpp) | G++ 13.2 x64 | math | O(sum N) | AC | 0.203 s | 112 KB | 11309294 |
| [1528_math_optimized.go](1528_math_optimized.go) | Go 1.14 x64 | math | O(sum N) | AC | 0.218 s | 916 KB | 11309296 |
| [1528_math_optimized.java](1528_math_optimized.java) | Java 1.8 | math | O(sum N) | AC | 0.375 s | 840 KB | 11309295 |
| [1528_math_optimized.py](1528_math_optimized.py) | Python 3.12 x64 | math | pre O(N*(D+B)); query O(D(n)+B^2), B=256 | AC | 0.359 s | 1388 KB | 11309298 |
| [1528_math_optimized.rs](1528_math_optimized.rs) | Rust 1.75 x64 | math | O(sum N) | AC | 0.156 s | 444 KB | 11309297 |
