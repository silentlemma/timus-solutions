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

Sort the students by knowledge and hand out problems from the weakest
student up. Let cᵢ be the number of problems the i-th student (counting
from 0) can solve. Every problem that a weaker student can solve, the
i-th one can solve too, and the i weaker students have already taken i
different problems among the i-th student's cᵢ. Whatever they took, the
i-th student has exactly cᵢ − i choices, so the answer is the product of
cᵢ − i. Once a factor is 0 the product stays 0.

Own example 1 has exactly one bijection:the knowledge 0 student must receive difficulty 0, then knowledge 5 receives difficulty 5. In example 2 all three labeled students solve all three individually different problems, even with repeated knowledge, so 3!=6 modulo 10.

If cᵢ−i first ceases to be positive, it reaches 0 before becoming negative:cᵢ is non-decreasing and i grows by 1. Thus the base loops that continue with negative factors already have ways=0 and remain 0; they do not count negative choices. Conversely, when all factors are positive, nested eligibility sets give exactly that many extensions of EVERY partial assignment. No division, primality of p or factorial inverse is needed. A zero residue may occur even when matchings exist and p is composite; later multiplication still preserves zero.

Let I be input bytes. Seven sources have complete worst time O(I+n*log(n+1)). Java 8 uses primitive long[] Arrays.sort twice; its pinned dual-pivot recursion has no heap/depth fallback, so its table gives the CONSERVATIVE worst bound O(I+n²), not a claim that current tests attain it. Both scans after sorting are linear. Basic native arrays and their sort stack/scratch use O(n) space; Python retains complete token input and two sorted integer arrays with temporary slices/lists, O(I+n) peak under the fixed integer bounds. Rust also retains the complete String plus two vectors, O(I+n). Optimized Python map/islice removes the basic explicit slice lists but still retains full split-input tokens through the live iterator, O(I+n), not streaming O(n). C++/Go event buffers are counted below.

Values≤10⁹ encode into events≤2000000001, fitting 32 bits; at most 2 n≤200000 events exist. A modulo-reduced accumulator has magnitude<p, and each choice factor has magnitude≤n, so intermediate magnitude<10¹⁴ fits signed 64-bit; unsigned event versions use uint64. Java StreamTokenizer represents each≤10⁹ input token exactly before long arithmetic. All eight source files/comments and five simple versions remain unchanged.

## Optimized solutions

C++ and Go optimized encode each problem as 2 b and each student as 2 a+1 in ONE array of 2 n uint32 events, instead of two n-element 64-bit arrays. Equal-valued problems sort before students, implementing the inclusive comparison b≤a. A problem increments free choices; a student multiplies ways by free, tests ways==0 and BREAKS BEFORE decrementing free, so no unsigned underflow occurs when there is no choice or p=1. Modulo-zero early stopping also works for composite p.

C++ replaces scanf with its actual 16384-byte fread refill parser; Go replaces formatted Fscan with bufio.Scanner/ScanWords using a fixed 4096-byte buffer and direct decimal conversion, plus sort.Sort on its uint32 event type and a 16-byte output buffer. Their event payload is 8 n bytes rather than 16 n for basic arrays, plus the stated buffers/sort stack. Paired observations:C++#11328344 at 0.218 s/1740 KB →#11310444 at 0.031 s/924 KB; Go#11294962 at 0.203 s/5672 KB →#11310447 at 0.078 s/1740 KB. These are recorded runs, not a universal timing guarantee.

Python optimized#11328662 remains the TWO-ARRAY algorithm, not an event encoding. It builds sorted arrays with islice over the shared map iterator and stops when the product is 0 modulo p. After main prints, the standalone guard explicitly flushes BOTH stdout and stderr before os._exit(0). This changes process teardown, not the mathematical complexity; its saved pair is basic#11328346 at 0.218 s/21620 KB →optimized 0.203 s/20168 KB. The simple source remains available. Java and Rust use their readable two-array basics; there is no separate optimized source or duplicate requirement for those families.

## Language notes

The shared [rating criteria](../../RATING_CRITERIA.md) apply ordinary top 10 OR top 15% to all families, ties sharing ranks and rounded-up percentages. EXACT-compiler 1–10 foreign rivals REPLACE ranks with reference 1/2/3,15% slack and at least one displayed tick. OUR memory<1024 KB waives memory; otherwise BOTH metrics apply. Exclude our author and foreign times below 0.015 s BEFORE cohort selection; floor only our faster times. No separate first-place,30%-gain or ID/date admission rule.

C++ optimized 924 KB passes time 1/62; basic 1740 KB has time 48/62 and memory 24/62 and remains for teaching. Go has THREE exact 1.14 rivals:THIRD#10061216 at 1.812 s/9116 KB gives 2.08380 s/10483.40 KB; basic 0.203 s/5672 KB AND optimized 0.078 s/1740 KB pass BOTH. Java has NINE exact 1.8 rivals:THIRD#8715571 at 0.187 s/1900 KB gives 0.21505 s/2185.00 KB; basic 0.156 s/2112 KB passes BOTH, not admission by ordinary ranks.

Python has TEN exactCPython 3.12 rivals within 17 current-family records. THIRD#11122468 at 0.187 s/24744 KB gives 0.21505 s/28455.60 KB, REPLACING ranks even though the simple row ranks 9/18 in both. Basic 0.218 s FAILS time despite memory 21620 KB passing; optimized 0.203 s/20168 KB passes BOTH. The former unqualified simple-Python coverage claim is removed. Rust has THREE exact 1.75 rivals:THIRD#11232399 at 0.046 s/7528 KB gives 0.062 s/8657.20 KB; basic 0.046 s/6260 KB passes BOTH. Go/Java/Rust basics already cover their fast sets without copies; C++/Python have distinct qualifying optimized files. All paired Accepted IDs, time/memory/compiler entries are preserved. No stars or manual reviews change.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2145_combinatorics_sorting.cpp](2145_combinatorics_sorting.cpp) | G++ 13.2 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.218 s | 1740 KB | 11328344 |
| [2145_combinatorics_sorting.go](2145_combinatorics_sorting.go) | Go 1.14 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.203 s | 5672 KB | 11294962 |
| [2145_combinatorics_sorting.java](2145_combinatorics_sorting.java) | Java 1.8 | combinatorics, sorting | O(I+n²) | AC | 0.156 s | 2112 KB | 11328345 |
| [2145_combinatorics_sorting.py](2145_combinatorics_sorting.py) | Python 3.12 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.218 s | 21620 KB | 11328346 |
| [2145_combinatorics_sorting.rs](2145_combinatorics_sorting.rs) | Rust 1.75 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.046 s | 6260 KB | 11328347 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2145_combinatorics_sorting_optimized.cpp](2145_combinatorics_sorting_optimized.cpp) | G++ 13.2 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.031 s | 924 KB | 11310444 |
| [2145_combinatorics_sorting_optimized.go](2145_combinatorics_sorting_optimized.go) | Go 1.14 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.078 s | 1740 KB | 11310447 |
| [2145_combinatorics_sorting_optimized.py](2145_combinatorics_sorting_optimized.py) | Python 3.12 x64 | combinatorics, sorting | O(I+n*log(n+1)) | AC | 0.203 s | 20168 KB | 11328662 |
