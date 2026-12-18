# 1268. Little Chu

[Timus 1268](https://acm.timus.ru/problem.aspx?space=1&num=1268) · difficulty 722 · number_theory

Original problem by Pavel Atnashev, from the Ural State University Championship, October 25, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

For each of T primes N,1≤T≤6553 and 2<N<65536, choose integer 1≤K≤N. The residues K, K², K³,… modulo N must stay distinct as long as possible. Maximize their number before the first repeat, then choose the largest such K to delay that repeat in absolute time. Output one K per query.

Time limit: 0.25 seconds. Memory limit: 64 MB.

## Input

The first line is T,1≤T≤6553. Each of the next T lines contains one prime N,2<N<65536. Repeated primes are allowed; preserve query order.

## Output

K for each N, one per line.

## Checking

`tests/tests.json` uses exact `tokens`: exactly T decimal answers in query order. Whitespace and line breaks between them are ignored, but extra tokens, reordering or different numeral spelling fail. Although any primitive root attains N−1 distinct residues, the expected answer is the largest one.

## Examples

### Example 1

Input:

```
5
13
17
19
23
13
```

Output:

```
11
14
15
21
11
```

## Solution

The residues have the multiplicative order of K modulo the prime N. A primitive root has maximum orderN−1. For every distinct prime divisorq ofN−1, require g^((N−1)/q)≠1 mod N; these tests exclude every proper divisor ofN−1, so descending candidates give the largest primitive root. Repeated moduli reuse a cached answer.

Let U be distinct queried primes, kᵢ candidates tried for Nᵢ and ωᵢ distinct prime factors ofNᵢ−1. Factoring with the sieve takes O(log Nᵢ) divisions; each candidate needs up to ωᵢ binary powers, each O(log Nᵢ) bounded-word modular products. Total time is O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ), with I consumed bytes and L the actual sieve limit. Candidates are not assumed constant: kᵢ≤Nᵢ−2, and ωᵢ≤6 here because the product of the first seven primes exceeds 65535. Native and simple Python sieves use L=65536; fast Python sizes its odd sieve to max queried N. Its preliminary trial tests for primes up to√L add at most O(L^(3/4)), subsumed by the sieve bound.

Simple C++/Go keep full SPF and answer arrays O(L+B); simple Java also builds output O(T), Rust stores full tables, input and output O(L+I+T), Python retains split input, boxed SPF list, query/output lists and U cached answers O(I+L+T+U). Odd native fast versions keep L/2 factor bytes and L/2 unsigned 16-bit roots: O(L+B), plus Java output O(T) or Rust input O(I). Fast C++ has two 16384-byte I/O blocks. Older fast Python retains full input, integer queries, a temporary set and answer/output objects: O(I+L+T+U). Parsing Python keeps a two-byte unsigned-short array ofT queries, U cached strings and T output references/join, plus odd-factor bytes and 4096-byte token chunks: O(L+T+U+B), without whole-input storage. All preserve the mathematical root test.

Pitfalls: choose the largest root (14 for N=17, rather than 3); repeated queries must keep their original positions; include the factor 2 test even when the odd remainder is 1; modular products need sufficient integer width. At these limits, products of residues fit unsigned 32 bits, while ordinary signed implementations use wider arithmetic.

## Language notes

The simple programs use a full SPF sieve; the fast programs use the odd-only representations described above. Their answer caches and storage differ by language. The source-bound saved audit leaves Go numerically unknown, with a separate earlier qualitative batch review; the inherited Go marker does not establish numerical failure. The older fast Python 2368 KB misses required metrics; parsing Python 1824 KB passed its historical pair, requiring both metrics above 1024 KB. Shared [rating criteria](../../RATING_CRITERIA.md) apply; simple teaching files remain available.

The structural linter found an unnamed whitespace delimiter in `1268_number_theory_parsing_optimized.py`. It is now `SPACE_BYTE=ord(" ")`, still exactly 32; no algorithm, delimiter value or existing comment changed. Historical Accepted #11328772,0.125 s / 1824 KB, remains paired in the table, while this revised hash awaits fresh exact-source Accepted.

## Optimized solutions

`1268_number_theory_optimized.cpp`. Keep the odd-only factor sieve, prime-factor tests for a primitive root and cached answers. For residues a, b<p<65536, product=a*b fits 32 bits. Precompute floor(2^32/p); the high 32 bits of product times this reciprocal give a quotient at most one too small, so one conditional subtraction yields the EXACT remainder. Repeated modular products avoid division without floating point or probabilistic tests. Input/output use 16 KiB blocks; search criteria and asymptotic work are unchanged.

Exact-source Accepted #11326994: 0.015 s / 196 KB. Saved G++ 13.2 sample, 2026-11-20: time rank 1/43, memory rank 2/43. Teaching sources remain unchanged.

The optimized versions sieve only odd numbers and test the factor 2 separately. Cached answers avoid repeating the search for the same modulus.

Python 3.12 x 64, submission 11322010. Time 0.156 → 0.125 s, memory 4400 → 2368 KB.

Rust 1.75 x 64, submission 11322011. Time 0.031 → 0.031 s, memory 1420 → 312 KB.

Go 1.14 x 64, submission 11322012. Time 0.015 → 0.031 s, memory 2420 → 1004 KB.

G++ 13.2 x 64, submission 11326994. Compared with the retained simple version: time 0.031 → 0.015 s; memory 692 → 196 KB.

Java 1.8, submission 11322014. Time 0.109 → 0.078 s, memory 2928 → 920 KB.

**Timus submissions for the simple versions**

G++ 13.2 x 64 №11322241 · Go 1.14 x 64 №11322242 · Java 1.8 №11322243 · Python 3.12 x 64 №11322244 · Rust 1.75 x 64 №11322245.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1268_number_theory_parsing_optimized.py`. Stream prime queries into a compact unsigned-short array and cache answers on first use. This avoids a temporary set while preserving factorization and the root search. The standalone program flushes both output streams before os._exit(0), avoiding interpreter teardown after the complete answer has been written. This changes process shutdown, not the mathematical algorithm; the simple version remains available.

Accepted #11328772 (Python 3.12 x 64): **0.125 s / 1824 KB**. Archived comparison: `1268_number_theory_optimized.py` (Python 3.12 x 64) — 0.125 s / 2368 KB (#11322010).

## Solutions

The earlier qualitative approval of `1268_number_theory.go` has been individually revalidated against `1268_number_theory_optimized.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1268_number_theory.cpp](1268_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.031 s | 692 KB | 11322241 |
| [1268_number_theory.go](1268_number_theory.go) | Go 1.14 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.015 s | 2420 KB | 11322242 |
| [1268_number_theory.java](1268_number_theory.java) | Java 1.8 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.109 s | 2928 KB | 11322243 |
| [1268_number_theory.py](1268_number_theory.py) | Python 3.12 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.156 s | 4400 KB | 11322244 |
| [1268_number_theory.rs](1268_number_theory.rs) | Rust 1.75 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.031 s | 1420 KB | 11322245 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1268_number_theory_optimized.py](1268_number_theory_optimized.py) \* | Python 3.12 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.125 s | 2368 KB | 11322010 |
| [1268_number_theory_optimized.rs](1268_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.031 s | 312 KB | 11322011 |
| [1268_number_theory_optimized.go](1268_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.031 s | 1004 KB | 11322012 |
| [1268_number_theory_optimized.cpp](1268_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.015 s | 196 KB | 11326994 |
| [1268_number_theory_optimized.java](1268_number_theory_optimized.java) | Java 1.8 | number_theory | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.078 s | 920 KB | 11322014 |
| [1268_number_theory_parsing_optimized.py](1268_number_theory_parsing_optimized.py) | Python 3.12 x64 | number_theory, parsing | O(L log log L + I + T + Σᵤ kᵢ·ωᵢ·log Nᵢ) | AC | 0.109 s | 1884 KB | 11331092 |

\* The earlier Python version misses its required rating comparison. Go keeps an inherited marker with unknown numerical reference; its separate prior qualitative review is not a numerical failure.
