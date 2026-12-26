# 2145. Counting assignments of problems that every student can solve

[Timus 2145](https://acm.timus.ru/problem.aspx?space=1&num=2145) · difficulty 375 · combinatorics, sorting

Original problem by Valentin Zuev, from the Ural Team Programming Contest 2019.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

n students have knowledge aᵢ and n problems have difficulty bⱼ; a student
can solve a problem when aᵢ ≥ bⱼ. Count, modulo p, the ways to give each
student exactly one problem, all different, so that every student can
solve theirs. The limits are 3 seconds and 256 MB.

## Input

Exactly FOUR input lines:integer n,1≤n≤100000; then n integer knowledge values aᵢ; then n integer difficulties bⱼ; then integer p. Every aᵢ,bⱼ is in 0..10⁹, and 1≤p≤10⁹. Students and problems are individually distinct even when their values are equal; count bijections, not just assignments of difficulty values.

## Output

The number of ways modulo p.

## Checking

Local exact judging compares COMPLETE strings after rstrip():only whitespace at the END of the whole output is ignored. Leading/internal spaces, a plus sign, leading decimal zeroes, fractional notation or extra tokens remain significant. Print one integer 0≤answer<p, including 0 for p=1. No floating tolerance.

## Examples

### Example 1

Input:

```
2
0 5
5 0
7
```

Output:

```
1
```

### Example 2

Input:

```
3
4 4 4
0 2 4
10
```

Output:

```
6
```

## Solution

Sort students in nondecreasing knowledge order; equal-knowledge students may appear in any order. Let cᵢ be the number of problems student i (starting at 0) can solve. Every problem assigned to an earlier student is also solvable by student i, because earlier knowledge is no greater, including ties. The i earlier students have already taken i distinct problems among these cᵢ. Thus student i has cᵢ − i choices, and the answer is the product of these factors. Once a factor is zero, the product stays zero.

Sort the problem difficulties too. A single cursor c advances while b[c] ≤ a[i]; its position is cᵢ. Because student knowledge is non-decreasing, c never moves backwards and advances at most n times in total. Thus the eligibility counts take linear time after sorting.

Own example 1 has exactly one bijection:the knowledge 0 student must receive difficulty 0, then knowledge 5 receives difficulty 5. In example 2 all three labeled students solve all three individually different problems, even with repeated knowledge, so 3!=6 modulo 10.

If cᵢ−i first ceases to be positive, it reaches 0 before becoming negative:cᵢ is non-decreasing and i grows by 1. Thus the base loops that continue with negative factors already have ways=0 and remain 0; they do not count negative choices. Conversely, when all factors are positive, nested eligibility sets give exactly that many extensions of EVERY partial assignment. No division, primality of p or factorial inverse is needed. A zero residue may occur even when matchings exist and p is composite; later multiplication still preserves zero.

Let I be input bytes. Seven sources have complete worst time O(I+n*log(n+1)). Java 8 uses primitive long[] Arrays.sort twice; its pinned dual-pivot recursion has no heap/depth fallback, so its table gives the CONSERVATIVE worst bound O(I+n²), not a claim that current tests attain it. Both scans after sorting are linear. Basic native arrays and their sort stack/scratch use O(n) space; Python retains complete token input and two sorted integer arrays with temporary slices/lists, O(I+n) peak under the fixed integer bounds. Rust also retains the complete String plus two vectors, O(I+n). Optimized Python map/islice removes the basic explicit slice lists but still retains full split-input tokens through the live iterator, O(I+n), not streaming O(n). C++/Go event buffers are counted below.

Values≤10⁹ encode into events≤2000000001, fitting 32 bits; at most 2 n≤200000 events exist. A modulo-reduced accumulator has magnitude<p, and each choice factor has magnitude≤n, so intermediate magnitude<10¹⁴ fits signed 64-bit; event-based versions multiply in uint64 while storing events in uint32. Java StreamTokenizer represents each≤10⁹ input token exactly before long arithmetic. All eight implementations, including five readable basic versions, are retained.

## Optimized solutions

C++ and Go optimized encode problems as 2b and students as 2a+1 in one array of 2n uint32 events. Equal-valued problems sort first, implementing b <= a. Each problem increases the free-choice count; a student multiplies by this count and stops on a zero result before decrementing, preventing unsigned underflow even for p=1. Modulo-zero stopping also works for composite p.

C++ uses a 16384-byte fread buffer. Go uses Scanner/ScanWords with a fixed 4096-byte buffer, direct decimal conversion, sorting of uint32 events and a 16-byte output buffer. Event storage is 8n bytes instead of 16n for two arrays of 64-bit values, plus buffers and sorting state.

Optimized Python keeps the two-array algorithm, builds sorted arrays using islice over a shared map iterator and stops once the product is zero modulo p. Its standalone guard flushes stdout and stderr before os._exit(0). This reduces teardown overhead without changing mathematical complexity. All readable basic versions remain. Java and Rust need no separate optimized copy.

## Language notes

Apply the shared [rating criteria](../../../docs/RATING_CRITERIA.md). C++ uses ordinary ranks; the small exact-compiler cohorts for Go, Java, Python and Rust use the designated third rival and tick-aware time limit. Memory strictly below 1024 KB is exempt; otherwise both metrics apply. Current basic Go, Java, Python and Rust already qualify. Basic C++ remains for study, while optimized C++ supplies qualifying coverage. Optimized Python also qualifies and records lower time and memory than basic Python. Current exact-source paired measurements appear in the tables below.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2145_combinatorics_sorting.cpp](2145_combinatorics_sorting.cpp) | G++ 13.2 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.203 s | 1748 KB | 11345832 |
| [2145_combinatorics_sorting.go](2145_combinatorics_sorting.go) | Go 1.14 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.218 s | 5708 KB | 11345837 |
| [2145_combinatorics_sorting.java](2145_combinatorics_sorting.java) | Java 1.8 | combinatorics, sorting | O(I+n²) | AC | 0.203 s | 2116 KB | 11345844 |
| [2145_combinatorics_sorting.py](2145_combinatorics_sorting.py) | Python 3.12 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.203 s | 21412 KB | 11345848 |
| [2145_combinatorics_sorting.rs](2145_combinatorics_sorting.rs) | Rust 1.75 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.046 s | 6348 KB | 11345850 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2145_combinatorics_sorting_optimized.cpp](2145_combinatorics_sorting_optimized.cpp) | G++ 13.2 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.031 s | 924 KB | 11310444 |
| [2145_combinatorics_sorting_optimized.go](2145_combinatorics_sorting_optimized.go) | Go 1.14 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.078 s | 1740 KB | 11310447 |
| [2145_combinatorics_sorting_optimized.py](2145_combinatorics_sorting_optimized.py) | Python 3.12 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.171 s | 20788 KB | 11345852 |
