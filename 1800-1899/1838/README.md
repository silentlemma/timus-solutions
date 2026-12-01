# 1838. Samurai's Stroke

[Timus 1838](https://acm.timus.ru/problem.aspx?space=1&num=1838) · difficulty 720 · math

Original problem by Denis Dublennykh, from the Fifteenth Ural Championship in Sports Programming, April 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A bamboo stalk of length l lies on n supports. It is cut at one point
into two parts, and a part falls unless its centre of mass lies between
two supports under it. Find the total length of the points where a cut
makes at least one part fall, rounded up.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

Integer length l and integer count n (3≤l≤10⁹, 2≤n≤10⁵), then n distinct integer coordinates 0<s₁<…<sₙ<l. The initial stalk is stable: 2s₁≤l≤2sₙ.

## Output

The total length of the points where a part falls, rounded up.

## Checking

Repository tests compare whitespace-separated tokens exactly. The answer is one integer token; decimal notation such as 8.0, extra tokens or a different integer fails. Whitespace around that token may vary. All interval endpoints are integral, so the requested ceiling needs no floating-point tolerance.

## Examples

### Example 1

Input:

```
12 4
1 4 8 11
```

Output:

```
8
```

## Solution

Cut at x between supports sᵢ and sᵢ₊₁. The left part [0, x] rests on
s₁, …, sᵢ and stands when its centre x/2 lies in [s₁, sᵢ]; the right
part [x, l] rests on sᵢ₊₁, …, sₙ and stands when (x + l)/2 lies in
[sᵢ₊₁, sₙ]. So on this gap both stand for x in

[max(sᵢ, 2s₁, 2sᵢ₊₁ − l), min(sᵢ₊₁, 2sₙ − l, 2sᵢ)],

and a cut left of s₁ or right of sₙ always drops a part. Summing the
safe lengths over the n − 1 gaps and subtracting from l gives the
answer. Every bound is an integer, so the rounding never changes it.
`O(n)`.

Every submitted version stores O(n) support values or input tokens. Both Python versions retain the whole split input, and simple Rust retains its input String and parsed vector, adding O(I) peak input storage for I bytes. The compact Rust parser is streaming but still builds a support Vec; compact Python keeps bytes tokens and converts them on demand instead of a full extra integer list. Reading costs O(I), while gap processing is O(n) worst case and O(1) extra work after support storage. Canonical bounded integer input has I=O(n).

In the own example only (4,8) is safe. There x/2 lies within [1,4] and (x+12)/2 within [8,11]. Its length is 4, so the unsafe total is 12−4=8.

Pitfalls:

- a part needs two supports under it, so a cut before the second
  support always drops the left part;
- single points, such as cuts right at a support, have no length and do
  not matter;
- 2sₙ stays below 2·10⁹ and fits in signed 32-bit integers.

Current validation uses an exact equilibrium oracle: split the cut axis at support coordinates and at 2s or 2s−l, then evaluate both parts at each open-interval midpoint. Membership and equilibrium cannot change inside one interval. Because these event points are integers, small stalks can also be checked exactly at every unit-cell midpoint, rather than by an approximate fine grid.

## Optimized solutions

Both parts can be stable only inside [L,H]=[2s₁,2sₙ−l]. If L≥H, safe length is zero. Otherwise each remaining support gap is clipped by the same centre-of-mass inequalities as in the simple proof. Once its left support reaches H, every later gap contributes zero. This skips useless gap calculations, not input: every implementation first reads all n supports or tokens.

C++ uses upper_bound, Go sort.Search for the first support strictly greater than L, and Rust partition_point followed by saturating_sub(1). They start with the gap containing L. Since L=2s₁>s₁, the predecessor in C++/Go is valid whenever a next support exists; a search returning the end simply gives no contributing gap. Java and Python scan from the start, test right>L, and stop at left≥H. There is no binary search in those two files. Worst-case total time remains O(n), including input; locating the starting gap adds O(log n) only in C++/Go/Rust.

Selected runs are Python 0.156 s/10892 KB→0.156 s/8196 KB, Rust 0.015 s/2664 KB→0.015 s/596 KB, Go 0.078 s/3336 KB→0.031 s/1320 KB, C++ 0.093 s/968 KB→0.015 s/520 KB and Java 0.109 s/1268 KB→0.125 s/828 KB. Python/Rust tie in displayed time; Java is smaller but slower. Keep all simple versions; these pairs do not prove every compact port is faster.

## Language notes

Simple C++/Go/Java use 64-bit support arrays and standard scanf/Fscan/StreamTokenizer. Simple Rust parses the entire String into i64 values; simple Python builds an integer list and a support slice. Compact C++/Java use 8192-byte input buffers and 32-bit support arrays; compact Go uses bufio.Reader.ReadByte and []int32, Rust a buffered byte iterator and Vec<i32>. Compact Python retains raw bytes tokens, without a separate complete integer array. These representation/parser changes matter even though all algorithms still store O(n) input. Values, doubled supports and differences stay strictly between −2·10⁹ and 2·10⁹, and accumulated disjoint safe length is at most l, so 32-bit compact arithmetic is safe.

Apply the common [rating criteria](../../RATING_CRITERIA.md), including time alone below 1024 KB. The cached C++ cohort has 25 current rivals; compact time 1/26 at 520 KB passes, teaching time 21/26 at 968 KB does not reach the fast target but is retained. Java has two exact rivals: second reference 6770902 at 0.452 s/8028 KB gives time limit 0.51980 s and memory 9232.20 KB when applicable; both teaching 0.109 s/1268 KB and compact 0.125 s/828 KB pass, the latter by time alone.

CPython has five exact rivals; third reference 11125255 at 0.343 s/25376 KB gives caps 0.39445 s and 29182.40 KB. Both Python runs pass both metrics under that reference rule. Rust has no current rivals and falls back to one Rust 1.45 entry: ordinary time/memory ranks 1/2 let the 2664 KB teaching version pass both, and the 596 KB compact version needs time alone. This fallback is not the exact-compiler small-cohort override.

Go has no eligible foreign submission even across compiler versions, so its numerical rank is unknown. Its historical compact marker remains; a separate individual algorithm review against the Accepted C++ compact reference closes qualitative coverage without a numerical place. All sources, Accepted IDs and measurements are preserved.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1838_math.cpp](1838_math.cpp) | G++ 13.2 x64 | math | O(n) | AC | 0.093 s | 968 KB | 11321963 |
| [1838_math.go](1838_math.go) | Go 1.14 x64 | math | O(n) | AC | 0.078 s | 3336 KB | 11322291 |
| [1838_math.java](1838_math.java) | Java 1.8 | math | O(n) | AC | 0.109 s | 1268 KB | 11321964 |
| [1838_math.py](1838_math.py) | Python 3.12 x64 | math | O(n) | AC | 0.156 s | 10892 KB | 11321965 |
| [1838_math.rs](1838_math.rs) | Rust 1.75 x64 | math | O(n) | AC | 0.015 s | 2664 KB | 11321966 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1838_math_optimized.py](1838_math_optimized.py) | Python 3.12 x64 | math | O(n) | AC | 0.156 s | 8196 KB | 11319948 |
| [1838_math_optimized.rs](1838_math_optimized.rs) | Rust 1.75 x64 | math | O(n) | AC | 0.015 s | 596 KB | 11319998 |
| [1838_math_optimized.go](1838_math_optimized.go) \* | Go 1.14 x64 | math | O(n) | AC | 0.031 s | 1320 KB | 11320023 |
| [1838_math_optimized.cpp](1838_math_optimized.cpp) | G++ 13.2 x64 | math | O(n) | AC | 0.015 s | 520 KB | 11320066 |
| [1838_math_optimized.java](1838_math_optimized.java) | Java 1.8 | math | O(n) | AC | 0.125 s | 828 KB | 11322007 |

\* Accepted compact Go with unknown numerical rank because no eligible rivals exist. The historical marker remains; a separate source-bound review closes qualitative coverage.
