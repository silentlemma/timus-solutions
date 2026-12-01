# 2117. Sums of two square roots equal to a given root

[Timus 2117](https://acm.timus.ru/problem.aspx?space=1&num=2117) · difficulty 544 · number_theory

Original problem by Pavel Klimov, from the University Academic Olympiad in Informatics 2019.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

For an integer C count the pairs of non-negative integers A ≤ B with
√A + √B = √C. The limits are 1 second and 256 MB.

## Input

C, 0 ≤ C ≤ 10¹⁸.

## Output

The number of pairs.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
28
```

Output:

```
2
```

### Example 2

Input:

```
42
```

Output:

```
1
```

## Solution

Write C = s² q with q square-free. Squaring √A = √C − √B shows that √(BC)
is an integer, and from there that A and B are a² q and b² q with
a + b = s; conversely every such split works. So the answer is the
number of pairs a ≤ b with a + b = s, that is ⌊s/2⌋ + 1 (C = 0 has the
single pair 0, 0).

Find s, the root of the largest square dividing C. The simple sources test d while BOTH d≤10⁶ and d²≤R hold for the decreasing residual R. Each removed d² multiplies s by d; a remaining odd occurrence of d is removed without changing s. If the fixed cap is exhausted, all remaining prime factors exceed it and at most two remain, counting multiplicity. If d²>R stops the loop earlier, R is 1 or prime instead, possibly far BELOW the cap: C=6 leaves R=3 after removing 2. In either case a nontrivial residual square contributes its integer square root. This is why the final square test is sufficient; it does not require every possible residual prime to exceed 10⁶.

Let I be input bytes, D=1+min(10⁶,isqrt(C)), K=1+floor(cuberoot(C)), and L=1+floor(log2(max(1,C))). Conservative full time for the simple sources is O(I+D+L), including zero/one and repeated factor removal. The arithmetic keeps O(1) bounded words. Simple Python temporarily allocates its input line while parsing, O(W) peak bytes for maximum line length W; simple Rust retains the entire input String, O(I). C++/Go/Java have bounded input storage for the stated decimal field. With the canonical one integer of at most 19 digits, all simple variants use O(1) auxiliary space. The wheel variants take O(I+K+L) time and a constant number of bounded integers; Python open().read() temporarily allocates O(I) bytes while parsing. This is a fixed C≤10¹⁸ word model, not a unit-cost claim for unbounded integers.

In own example 1,28=2²·7, so s=2 and the two pairs are(0,28) and(7,7). Example 2 has 42=2·3·7 square-free, so s=1 and only(0,42) works. C=0 separately has the sole pair(0,0).

## Optimized solutions

`2117_number_theory_optimized.py`. Keep extracting the square part of C, but stop trial division when d³ exceeds the decreasing residual. Strip full prime exponents and multiply the square-root factor by d^(exponent//2). After testing 2 and 3, visit only 6k±1 candidates. The residual then has at most two prime factors with multiplicity, so one exact isqrt square test recovers its only possible square factor. Retain the C=0 answer and root//2+1 formula. At most O(C^(1/3)) trial divisions and a constant number of bounded integers; the old straightforward factor scan remains.

Compared with `2117_number_theory.py`: time 0.531 s → 0.218 s; memory 464 KB → 752 KB.

The new C++/Go versions keep square-part factorization and the answer floor(s/2)+1 for C=s²q, q square-free. For C>0, squaring √A = √C − √B gives 2√(BC) = B + C − A. The right side is even, since its square is divisible by four. Thus BC is a square. For B>0 the prime exponents of B and C have the same parity, so B=b²q and A=(s−b)²q. This gives the integer splits of s, including A=0.

A perfect square, including zero, returns immediately with s=sqrt(C). Otherwise remove square pairs and an odd remaining occurrence of2 and3, then only test divisors6k±1. Stop when d³ exceeds the shrinking residual R: every remaining prime factor is at least d, so R has at most two factors counted with multiplicity. It contributes another square factor exactly if R itself is a square. All square roots start from floating-point estimates and are corrected with exact integer products; values≤10^18 and the first failing cube fit64-bit unsigned arithmetic. Compared with scanning every integer to a fixed10^6 bound, the wheel removes most trial divisions and the adaptive residual often finishes much earlier. Worst time O(C^(1/3)) and extra space O(1). Go reads through standard handles into a 64-byte buffer. The answer is at most 500,000,001, so nine digits and a newline fit in its ten-byte output buffer. Simple trial-division sources remain; current coverage is stated separately below.

Current table pairs use their verified source evidence. The five revised simple sources and renewed native Rust have fresh Accepted receipts for their exact bytes. The unchanged C++ wheel retains its archived source confirmation. Earlier simple/native Rust observations, 0.062 s / 232 KB and 0.031 s / 72 KB, describe historical revisions. Simple versions remain available independently of their ranking.

### Accepted source update

`2117_number_theory_math_optimized.py`. Remove small prime factors, test perfect squares early and enumerate remaining candidates with a modulo-210 wheel only to the cube root of the reduced remainder. The remainder then has at most two prime factors; an exact square test recovers its square contribution. Integer arithmetic preserves the original pair-count formula. The standalone program flushes standard output before os._exit(0), avoiding interpreter teardown after the complete answer has been written. This changes process shutdown, not the mathematical algorithm; the simple version remains available.

Accepted #11328682 (Python 3.12 x64): **0.109 s / 976 KB**. Archived comparison: `2117_number_theory_optimized.py` (Python 3.12 x64) — 0.218 s / 752 KB (#11325465).

`2117_number_theory_parsing_optimized.rs`. Keep the exact square-part counting formula, twelve deterministic Miller-Rabin bases and batched Brent/Pollard splitting. Odd moduli use Montgomery arithmetic with radix 2^64, replacing division in repeated modular products with multiplication and shifts. Since the modulus is below 10^18 < 2^60, the reduction sum fits u128. Montgomery units are coprime to the modulus, so the batched gcd tests remain valid. Native bounded I/O and complete writes before _exit are retained. The change improves arithmetic constants; no deterministic worst-case Pollard time bound is claimed.

The renewed native Rust source has Accepted #11334128: 0.046 s / 64 KB and passes the shared criterion. Historical #11329541 remains 0.031 s / 72 KB; those earlier measurements are not assigned to the new Montgomery source.



## Language notes

The shared criteria apply to every language. For Rust the saved same-compiler reference permits 0.046 s, and the renewed native result meets it; its memory is below 1024 KB. A separate simple version needs correctness, not a second optimization. Go has no eligible foreign rivals and therefore uses the separate source-bound qualitative review instead of an invented numerical rank. Current paired measurements are recorded in the tables. [RATING_CRITERIA.md](../../RATING_CRITERIA.md).

The five simple source revisions only clarified the residual-exit explanation and preserve the arithmetic. The native optimized Rust additionally changes modular multiplication as described above; its safety comments and bounded I/O are preserved. Current source evidence is distinct from historical measurements.

The native Rust routine uses twelve prime bases and exact u128 modular products. [Sorenson–Webster, Theorem 1.1](https://arxiv.org/html/1509.00864v1) places the first composite passing all twelve above 10¹⁸; that supports primality correctness, not a worst-case Pollard timing bound. Batched Brent/Pollard splitting and retries remain heuristic in time. At most 59 prime factors fit C≤10¹⁸, so recursion/factor storage is O(L) words; canonical descriptor input/output buffers are 256 bytes each. Signed input accumulation fits i64; modular products fit u128.

C++/Go floating square-root estimates are corrected by exact products; roots≤10⁹ and their next square fit 64 bits. The first failed cube test also fits 64 bits. Go's 64-byte input and ten-byte output are sufficient: answer≤500000001 has at most 9 digits plus newline. Rust writes all native bytes before _exit; Python wheel programs flush standard output before os._exit(0), not both output streams. The mathematical answer and the choice of algorithm are unaffected by shutdown handling.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2117_number_theory.cpp](2117_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(I+D+L) | AC | 0.031 s | 116 KB | 11333982 |
| [2117_number_theory.go](2117_number_theory.go) | Go 1.14 x64 | number_theory | O(I+D+L) | AC | 0.046 s | 1116 KB | 11333397 |
| [2117_number_theory.java](2117_number_theory.java) | Java 1.8 | number_theory | O(I+D+L) | AC | 0.125 s | 1584 KB | 11333983 |
| [2117_number_theory.py](2117_number_theory.py) | Python 3.12 x64 | number_theory | O(I+D+L) | AC | 0.484 s | 484 KB | 11333514 |
| [2117_number_theory.rs](2117_number_theory.rs) | Rust 1.75 x64 | number_theory | O(I+D+L) | AC | 0.046 s | 216 KB | 11333990 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2117_number_theory_optimized.cpp](2117_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(I+K+L) | AC | 0.015 s | 112 KB | 11315748 |
| [2117_number_theory_optimized.go](2117_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(I+K+L) | AC | 0.046 s | 276 KB | 11315923 |
| [2117_number_theory_optimized.py](2117_number_theory_optimized.py) \* | Python 3.12 x64 | number_theory | O(I+K+L) | AC | 0.218 s | 752 KB | 11325465 |
| [2117_number_theory_math_optimized.py](2117_number_theory_math_optimized.py) | Python 3.12 x64 | number_theory, math | O(I+K+L) | AC | 0.109 s | 976 KB | 11328682 |
| [2117_number_theory_parsing_optimized.rs](2117_number_theory_parsing_optimized.rs) | Rust 1.75 x64 | number_theory, parsing | Heuristic factoring + O(I); O(L) words | AC | 0.046 s | 64 KB | 11334128 |

\* The older Python wheel fails the current time cap. Go has no numerical comparison cohort: its existing unknown-ranking marker is preserved, while a separate qualitative review can approve its algorithm. A star is not an Accepted verdict, and absence of fresh source evidence is tracked separately.
