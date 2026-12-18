# 2182. Bottles that multiply by the number of ones in their box number

[Timus 2182](https://acm.timus.ru/problem.aspx?space=1&num=2182) · difficulty 663 · dp, combinatorics

Original problem by Artyom Kutuzov, from the Ural Team Programming Contest 2024.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Bottles numbered 1 … 2ⁿ − 1 go into the boxes with the same numbers.
Putting a bottle into box k creates a new bottle numbered popcount(k),
the number of ones in the binary form of k, unless that equals k; the
new bottle goes into its box and does the same. For q boxes print how
many bottles end up in them. The limits are 1 second and 256 MB.

## Input

Three lines: integer n (1≤n≤60), integer q (1≤q≤100000), then q integer box labels aᵢ in [1,2ⁿ−1]. Labels may repeat. Only boxes in this range exist.

## Output

Print q counts on ONE line, in the SAME ORDER as the queried box labels, separated by single spaces.

## Checking

The manifest uses exact judging: run_tests.py compares complete output strings after rstrip() on both. Trailing whitespace is ignored, but leading whitespace, changed internal spaces/line breaks, leading zeroes and extra numbers are not normalized. Every count is uniquely determined.

## Examples

### Example 1

Input:

```
2
3
3 2 1
```

Output:

```
1 2 3
```

## Solution

Let M=2ⁿ−1 and L=min(60,M). Define c(k) ONLY for existing boxes1≤k≤M and C(n,k)=0 for k>n. A bottle arriving at j>1 creates one at popcount(j)<j, so every chain terminates at1; box1 creates no further bottle. For existing k, c(k)=1+Σc(j), summing ONLY existing j≠k with popcount(j)=k.

For1≤k≤L, separate the one original bottle of every source from its extra bottles: c(k)=1+C(n,k)−[k=1]+Σ(c(j)−1), where the correction sum is over k<j≤L with popcount(j)=k. Boxes above L, if they exist, hold one bottle. More sharply, no box above n gets extra bottles because every original label has at most n ones. Fill from L down to1; every correction uses a completed value. For n=1 only box1 exists; for n=2 only1,2,3 exist, so labels4…60 MUST NOT occur in the sum. The basic code already uses L, and zero C(n,k) handles k>n.

Each original bottle and its descendant chain visit any fixed box at most once, since labels strictly decrease before stopping at1. Hence1≤c(k)≤M<2⁶⁰ and c(1)=M. All counts fit signed and unsigned64-bit integers. Successive-binomial multiplication also fits signed64: its intermediate is k*C(n,k)≤60*C(60,30)=7095874893891685440<2⁶³. Exact division occurs after multiplication; never use floating binomials.

With I input bytes and J output bytes, basic implementations have conservative complete time O(I+J+n²+L²), treating bounded64-bit/popcount work as constant; n,L≤60 and lookup work is O(q). C++/Go/Java/Rust build an (n+1)² Pascal table and O(L) counts. Python instead calls exact math.comb and builds a temporary list of matching small labels; it has no Pascal matrix. Basic peak memory: C++ O(n²+L+J), Go O(n²+L) plus bounded scanners/writers, Java/Rust O(I+n²+L+J), Python O(I+L+q+J) plus bounded exact-combination work. Full input, token strings and output formatting count. With this fixed domain, these are constant-size preparation plus q-sized I/O, not constant total memory.

The own example n=2 queries boxes3,2,1. Original bottle3 creates2 then1; original2 creates1; original1 stops. Counts are1,2,3. It directly demonstrates why nonexistent box4 must be excluded.

## Optimized solutions

Compute C(n,k) successively with exact multiply/divide, initialize d(k)=1+C(n,k)−[k=1] for1≤k≤n, then in descending k>1 pass ONLY d(k)−1 to d(popcount(k)). The original source bottles were already included in the binomial baseline; forwarding the whole d(k) would double count. Since n≤2ⁿ−1, every index1…n exists, including n=1. Values above n stay one. Optimized C++ explicitly sets last=min(n,2ⁿ−1), which equals n here; Java/Python/Go/Rust use n directly.

Cache each small count as decimal text, then stream answers. C++ actually uses fixed61-count and61×21-character arrays and32768-byte input/output buffers; Go fixed61 arrays, a4096-byte input and buffered output; Rust fixed61 counts/strings and locked buffered streams. Java allocates n+1 counts/text arrays and buffered byte streams; Python uses n+1 counts/text entries, reads65536-byte blocks with an unfinished-token carry, and outputs batches of4096 references to cached strings. Include split-token temporaries and joined output batches, which are bounded because labels have at most19 digits. These optimized versions take O(I+J+n), with O(n) storage plus fixed buffers for dynamic arrays and actual fixed MAX_BITS=60 capacity for C++/Go/Rust; no query-sized retained input/output. All five basic programs and their meaningful comments remain unchanged.

## Language notes

All families use the shared [rating criteria](../../RATING_CRITERIA.md): ordinary top10 OR top15%, shared ties, percentage cutoff rounded up. Exact-compiler1–10 eligible foreign submissions REPLACE ranks with reference first/second/third,15% allowance and at least one displayed time tick. Our memory<1024 KB is waived; otherwise BOTH metrics apply. Exclude our author and foreign times<0.015 s before selecting cohorts; floor only our faster times. No first-place,30%-gain or missing-peer admission.

Current C++ optimized160 KB passes time3/48; basic668 KB fails time38/48 despite memory waiver. Go has ONE exact1.14 rival#11180413, limits0.17940 s/6895.40 KB: basic0.031 s/4308 KB passes BOTH, optimized0.046 s/924 KB passes time only. Java has TWO exact1.8 rivals, SECOND#10983873, limits0.93380 s/9609.40 KB: basic0.14 s/24916 KB fails memory, optimized0.14 s/500 KB passes time only. Python has NINE exactCPython3.12 rivals, THIRD#11065471, limits0.1610 s/14467.00 KB: basic0.109 s/12936 KB and optimized0.109 s/1876 KB both pass BOTH, so the base already covers the family. Rust has ONE exact1.75 rival#10883351, limits0.062 s/8960.80 KB: basic0.046 s/6904 KB passes BOTH, optimized0.031 s/212 KB passes time only. Distinct existing optimized versions remain; duplicate files are not required. Every Accepted ID/time/memory/compiler pairing is preserved, including Go/Rust optimized#11322385/#11322386, and no marker or qualitative-ledger change is needed. These are cached observations, not live ranks or portable speedup guarantees.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2182_dp_combinatorics.cpp](2182_dp_combinatorics.cpp) | G++ 13.2 x64 | dp, combinatorics | O(I+J+n^2+L^2) | AC | 0.125 s | 668 KB | 11321973 |
| [2182_dp_combinatorics.go](2182_dp_combinatorics.go) | Go 1.14 x64 | dp, combinatorics | O(I+J+n^2+L^2) | AC | 0.031 s | 4308 KB | 11321784 |
| [2182_dp_combinatorics.java](2182_dp_combinatorics.java) | Java 1.8 | dp, combinatorics | O(I+J+n^2+L^2) | AC | 0.14 s | 24916 KB | 11321975 |
| [2182_dp_combinatorics.py](2182_dp_combinatorics.py) | Python 3.12 x64 | dp, combinatorics | O(I+J+n^2+L^2) | AC | 0.109 s | 12936 KB | 11321977 |
| [2182_dp_combinatorics.rs](2182_dp_combinatorics.rs) | Rust 1.75 x64 | dp, combinatorics | O(I+J+n^2+L^2) | AC | 0.046 s | 6904 KB | 11321980 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2182_dp_combinatorics_optimized.java](2182_dp_combinatorics_optimized.java) | Java 1.8 | dp, combinatorics | O(I+J+n) | AC | 0.14 s | 500 KB | 11317427 |
| [2182_dp_combinatorics_optimized.py](2182_dp_combinatorics_optimized.py) | Python 3.12 x64 | dp, combinatorics | O(I+J+n) | AC | 0.109 s | 1876 KB | 11317438 |
| [2182_dp_combinatorics_optimized.cpp](2182_dp_combinatorics_optimized.cpp) | G++ 13.2 x64 | dp, combinatorics | O(I+J+n) | AC | 0.031 s | 160 KB | 11320975 |
| [2182_dp_combinatorics_optimized.go](2182_dp_combinatorics_optimized.go) | Go 1.14 x64 | dp, combinatorics | O(I+J+n) | AC | 0.046 s | 924 KB | 11322385 |
| [2182_dp_combinatorics_optimized.rs](2182_dp_combinatorics_optimized.rs) | Rust 1.75 x64 | dp, combinatorics | O(I+J+n) | AC | 0.031 s | 212 KB | 11322386 |
