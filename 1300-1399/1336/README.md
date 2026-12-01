# 1336. Problem of Ben Betsalel

[Timus 1336](https://acm.timus.ru/problem.aspx?space=1&num=1336) · difficulty 123 · math

Original problem by Den Raskovalov, from the Tenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

Write a whole number n, 1 ≤ n ≤ 10⁹, as the ratio of a square to a cube:
find whole numbers m and k from 1 to 10¹⁰⁰ with m² = k³ · n. Any such
pair is accepted.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The number n.

## Output

m on the first line and k on the second.

## Checking

The checker accepts any m and k from 1 to 10¹⁰⁰ with m² = k³ · n.

## Examples

### Example 1

Input:

```
18
```

Output:

```
12
2
```

### Example 2

Input:

```
1
```

Output:

```
1
1
```

## Solution

Take k = n and m = n². Then m² = n⁴ = n³ · n. So a pair always exists,
which is also why the problem always has a solution. `O(1)`.

Pitfalls:

- m reaches 10¹⁸, which needs a 64-bit integer (test 03);
- the first sample shows a smaller pair; any correct one is accepted.

## Optimized solutions

The optimized Java solution reads n byte by byte from `System.in`
instead of creating a `Scanner`, whose regular expressions and locale
data are the main cost of a program that does one multiplication; n²
still fits in `long`, since it is at most 10¹⁸:
{1336_math_optimized.java}.

### Measured gains

Paired measurements describe each version, not a universal 30% gain
or a separate admission rule. Current Go changes from 0.031 s / 1068 KB
to 0.015 s / 792 KB: memory falls 25.84%, while the time difference is
one displayed tick, not portable speed evidence. Preserve meaningful
bases and each run's paired measurements.

- `1336_math_optimized.java`: time reduction +0.00%; memory reduction
  +77.24%; base: `1336_math.java`.

`1336_math_optimized.py`. Keep the exact construction m=n², k=n, because m²=n⁴=k³*n. It satisfies the allowed output bounds without factoring n. At n<=10^9 the largest emitted value is 10^18, safe even in signed i64. O(1) bounded arithmetic and storage. Use one print call with a newline separator instead of two calls; all calculations remain integer. The standalone judge program explicitly flushes stdout before os._exit(0), skipping normal interpreter finalization. Its own Accepted measures the memory gain. The exit change alone does not improve asymptotic complexity, and its runtime benefit is not a portable guarantee. The simple version remains unchanged.

Compared with `1336_math.py`: time 0.062 s → 0.109 s; memory 352 KB → 196 KB.

`1336_math_optimized.rs`. Keep the exact construction m=n², k=n, because m²=n⁴=k³*n. It satisfies the allowed output bounds without factoring n. At n<=10^9 the largest emitted value is 10^18, safe even in signed i64. O(1) bounded arithmetic and storage. Emit the two integers directly on separate lines, avoiding Rust formatting and the decoded input String. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

Compared with `1336_math.rs`: time 0.015 s → 0.031 s; memory 240 KB → 60 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1336_parsing_optimized.go`. Use direct typed conversion over a 256-byte refill buffer and compact output with complete writes. Signed integer conversion accumulates negative values directly, including the signed minimum; no reflection-based input or generic output dispatch is needed. Specialize token conversion and numeric output to the types actually used, removing unused generic branches while retaining the algorithm and comments.

Accepted #11329107 (Go 1.14 x64): **0.015 s / 792 KB**. Archived comparison: `1336_math.go` (Go 1.14 x64) — 0.031 s / 1068 KB (#11285034).

## Language notes

Use the shared [criteria](../../RATING_CRITERIA.md), with no separate
first-place target or improvement-only admission. Exclude rival times
below 0.015 s. Memory below 1024 KB activates time-only comparison.
Java optimized passes time rank 7/81; base CPython passes 1/45. PyPy
optimized has time rank 25/45, beyond ten and the top-15% cutoff 7:
its star remains despite memory rank 1/45. Go has two exact-version
rivals and uses the second reference: time limit 0.031 s, plus memory
limit 1150 KB for the 1068 KB base; optimized Go uses time only.

Rust has no eligible rival after same-language fallback, so numerical
qualification is unknown. The base Rust has an existing statement/source-
bound model-assisted batch approval with manual exception adjudication;
its binding remains unchanged. This does not approve the distinct fast
Rust source or create a numerical first place. Its lower memory alone
is not an admission rule.

Only buffer capacities in `1336_parsing_optimized.go` were named for strict lint; their values, algorithm and comments are unchanged. Accepted #11329107 describes the preceding exact bytes and paired metrics. The constant-only revision awaits its own Accepted in the next large batch.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1336_math.cpp](1336_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11285033 |
| [1336_math.go](1336_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1068 KB | 11285034 |
| [1336_math.java](1336_math.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 1564 KB | 11285036 |
| [1336_math.py](1336_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 352 KB | 11285035 |
| [1336_math.rs](1336_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 240 KB | 11285038 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1336_math_optimized.java](1336_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 356 KB | 11304378 |
| [1336_math_optimized.py](1336_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.109 s | 196 KB | 11324908 |
| [1336_math_optimized.rs](1336_math_optimized.rs) \* | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 60 KB | 11324871 |
| [1336_parsing_optimized.go](1336_parsing_optimized.go) | Go 1.14 x64 | parsing | O(1) | AC | 0.015 s | 856 KB | 11331001 |

\* PyPy misses the known time target; optimized Rust has no numerical reference or its own bound qualitative approval. The existing qualitative approval applies to the preserved simple Rust only.
