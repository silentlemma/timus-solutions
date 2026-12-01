# 2167. Smallest XOR key that turns a number into a prime

[Timus 2167](https://acm.timus.ru/problem.aspx?space=1&num=2167) · difficulty 503 · bitmask, number_theory

Original problem by Vadim Barinov, from the Ural Team Programming Contest 2022.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

For each of T numbers a below 2²⁰ find the smallest non-negative key k
such that a XOR k is a prime. The limits are 2 seconds and 256 MB.

## Input

The first line contains integer T, 1≤T≤100000. Each of the following T lines contains one integer a, 0≤a≤1048575. Set U=2²⁰ and B=20.

## Output

Print T non-negative integers in the SAME ORDER as the input, one minimum XOR key per line. Do not print the resulting prime in place of the key.

## Checking

The manifest uses exact judging. The runner compares complete output strings after rstrip() on both; trailing whitespace is ignored, but leading whitespace, changed internal line breaks, leading zeroes, extra tokens and altered numeric spelling are not normalized. There is a unique smallest key for each query, so a different prime producing a larger key is rejected.

## Examples

### Example 1

Input:

```
3
17
18
0
```

Output:

```
0
1
2
```

## Solution

For a fixed a the key k = a XOR p is in one-to-one correspondence with
the prime p, so the task is to find the prime p that minimizes a XOR p.
Keys below 2²⁰ already reach every prime below 2²⁰, the prime 2 among
them, and a larger prime would need a key of at least 2²⁰, so only the
primes below 2²⁰ matter.

The XOR is smallest when p agrees with a on the highest possible bits.
Sieve the primes below 2²⁰ and build, for every j, a table telling
whether some prime starts with a given j-bit prefix; each table is the
OR of pairs of entries of the next one. A query then picks the bits of p
from the top: it keeps the bit of a when some prime has that longer
prefix, and takes the other bit otherwise. That is 20 steps per number
after O(2²⁰ log log 2²⁰) preparation.

The prefix-table construction uses 1+2+…+U=2U−1 Boolean cells, O(U) auxiliary storage, plus input/output storage. C++ and Java accumulate the output J bytes; Go streams it through bounded buffers; Python retains full input I bytes, token/output lists and formatting temporaries; Rust retains a complete input String and growing output. Thus peak storage is O(U+J) for basic C++/Java, O(U) plus bounded buffers for Go, and O(U+I+T+J) for Python/Rust. Boolean arrays/bytes are not assumed bit-packed; Python pair slices add transient O(U) bytes. Complete time for these five is O(I+J+U log log U+T B), with B=20.

The separate teaching 2167_number_theory.cpp uses a full U-byte composite sieve and tries keys 0,1,… until primality. Define Kᵢ=answer(aᵢ)+1, the number of primality lookups INCLUDING the successful one. XOR permutes [0,U); key aᵢ XOR 2<U reaches prime 2, so Kᵢ≤U without any exhaustive assumption. Time is O(I+J+U log log U+ΣKᵢ), space O(U) plus bounded I/O. Exhaustive independent min-plus XOR-distance calculation on THIS fixed U confirms max answer95, hence max Kᵢ96; this is finite-domain evidence, not a general prime-gap bound or a hardcoded stopping limit.

The own example uses17,18,0:17 is prime,18 XOR 1=19,0 XOR 2=2. For18, key0 is composite; for0, keys0 and1 are not prime, so outputs0,1,2 are minimal.

## Optimized solutions

Optimized C++ stores the prefix tree in 2U bits (262144 bytes). Leaves are the sieve: initialize odd candidates and prime2, remove1 and odd composites; the parity mask is not stored prime/answer data. Internal nodes OR their children. A query greedily keeps the input bit when that subtree contains a prime; otherwise the other child is forced. Leaf index minus U gives p, output a XOR p. Its 4096-byte input and8192-byte output blocks avoid retained input/output strings. Time O(I+J+U log log U+T B), storage O(U) bits plus fixed buffers.

Optimized Python builds the sieve and all tables at runtime. Each16-value block stores the minimum low-bit XOR for its eight odd-prime positions; all256 possible odd-occupancy patterns are computed by enumeration, and block0 is rebuilt to include prime2. A nonempty current block yields a key<16, beating every other block. Empty blocks use a greedy trie over the upper B−4=16 bits, then the chosen block supplies the low answer. Sentinel255 cannot be a valid within-block key. Worst-case query O(B), preprocessing O(U log log U) with fixed LOW_BITS=4; full time O(I+J+U log log U+T B). Peak O(U+I+T+J) includes sieve, odd copy, near answers, occupancy/trie, pattern dictionary, split tokens and joined output. Both streams are flushed before actual os._exit(0); this skips teardown after output, not mathematical work.

Optimized Rust builds a runtime odd-only composite sieve: U/2 bits (65536 bytes) in u64 words. It tests increasing keys with the SAME Kᵢ=answer+1, guaranteed Kᵢ≤U and independently verified fixed-domain max96. Its time is O(I+J+U log log U+ΣKᵢ), general bound O(I+J+U log log U+T U), and actual fixed-domain bound replaces T U by96T. Storage O(U) bits plus256-byte input/4096-byte output buffers and bounded digits, without full input/output strings. Existing CRT/POSIX bindings, short-write loop and SAFETY comments are preserved. Six teaching sources and all three distinct optimized programs remain.

Paired Accepted observations remain: Python optimized#11328685 0.312 s/13876 KB versus basic#11328350 0.64 s/16760 KB; Rust optimized#11328991 0.031 s/128 KB versus basic#11328351 0.046 s/4172 KB; C++ optimized#11315846 0.031 s/336 KB. These observations do not establish portable causal speedups. No source bytes or measurements are changed.

## Language notes

All families follow the shared [rating criteria](../../RATING_CRITERIA.md): ordinary top10 OR top15%, shared ties, percentages rounded up. With1–10 eligible foreign submissions on the EXACT compiler, reference first/second/third REPLACES ranks, allowing15% regression and at least one displayed time tick. Our memory<1024 KB is waived; otherwise BOTH metrics apply. Remove our author and foreign times<0.015 s before selecting cohorts; floor only our faster times. No first-place,30%-gain or no-rival shortcut.

Go has TWO exact1.14 rivals: SECOND#11080415 at1.015 s/6432 KB, limits1.16725 s/7396.80 KB; basic0.031 s/3080 KB passes BOTH. Java has ONE exact1.8 rival#11035774 at0.171 s/7152 KB, limits0.19665 s/8224.80 KB; basic0.171 s/4856 KB passes BOTH. Their existing basics close the fast sets without copies. Python has TEN exactCPython3.12 rivals (plus eight current-family PyPy rivals): THIRD#11122290 at0.39 s/25856 KB gives0.4485 s/29734.40 KB. Basic0.64 s/16760 KB FAILS time despite ordinary time rank9/19; optimized0.312 s/13876 KB passes BOTH. Rust has FOUR exact1.75 rivals: THIRD#10819085 at0.203 s/376 KB, limits0.23345 s/432.40 KB. Basic0.046 s/4172 KB FAILS memory; optimized0.031 s/128 KB passes time only. Thus the stale claim that all four non-C++ basics qualify is removed. C++ packed336 KB passes time2/77; prefix basic2268 KB fails time35/77 and memory29/77, scanner1136 KB fails time39/77 and memory15/77. Basic sources remain for teaching; no asterisk or qualitative-ledger changes are inferred.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2167_bitmask_number_theory.cpp](2167_bitmask_number_theory.cpp) | G++ 13.2 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.093 s | 2268 KB | 11328348 |
| [2167_bitmask_number_theory.go](2167_bitmask_number_theory.go) | Go 1.14 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.031 s | 3080 KB | 11295059 |
| [2167_bitmask_number_theory.java](2167_bitmask_number_theory.java) | Java 1.8 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.171 s | 4856 KB | 11328349 |
| [2167_bitmask_number_theory.py](2167_bitmask_number_theory.py) | Python 3.12 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.64 s | 16760 KB | 11328350 |
| [2167_bitmask_number_theory.rs](2167_bitmask_number_theory.rs) | Rust 1.75 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.046 s | 4172 KB | 11328351 |
| [2167_number_theory.cpp](2167_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(I+J+U log log U+sum(K_i)) | AC | 0.109 s | 1136 KB | 11315938 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2167_bitmask_number_theory_optimized.cpp](2167_bitmask_number_theory_optimized.cpp) | G++ 13.2 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.031 s | 336 KB | 11315846 |
| [2167_bitmask_number_theory_optimized.py](2167_bitmask_number_theory_optimized.py) | Python 3.12 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.312 s | 13876 KB | 11328685 |
| [2167_number_theory_optimized.rs](2167_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(I+J+U log log U+sum(K_i)) | AC | 0.031 s | 128 KB | 11328991 |
