# 2111. Delivery cost that does not depend on the order

[Timus 2111](https://acm.timus.ru/problem.aspx?space=1&num=2111) · difficulty 74 · math

Original problem by Anna Khanova, from the University Academic Olympiad in Informatics 2019.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `2111_math_optimized.java` — #11335735, 0.109 s / 368 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

## Task

There is exactly one road from the capital to each of n cities, of length dᵢ kilometres; there are NO other roads. City i needs exactly dᵢ tons. The truck loads all cargo ONCE in the capital, then may visit cities in any order and leave some cargo on each visit, travelling only along roads. Carrying m tons over l kilometres costs m·l. Find the minimum total tax for completing every delivery. Limits:1 second,256 MB.

## Input

The first line contains integer n,1 ≤ n ≤ 10⁵. The second contains exactly n space-separated integers d₁,…,dₙ,1 ≤ dᵢ ≤ 10⁴, in city order. Each dᵢ is both a road length and that city's demand.

## Output

Print the minimum total tax as one integer on a single line.

## Checking

Local judging is exact: run_tests.same compares the COMPLETE actual and expected strings after rstrip(). Only whole-output trailing whitespace is ignored; leading/internal whitespace, a plus sign, leading zeroes, decimal notation and extra answers remain significant. There is no floating-point tolerance.

## Examples

### Example 1

Input:

```
4
1 2 1 2
```

Output:

```
36
```

## Solution

The star-shaped road network forces a return through the capital between different cities. With load L before visiting city i and delivering x tons there, the round trip costs (2 L−x)·dᵢ. The truck cannot deliver more than the city's total demand, so 0≤x≤dᵢ and this cost is at least (2 L−x)·x=L²−(L−x)². Summing these potential drops telescopes from S=Σdᵢ down to 0, so EVERY valid route, including split deliveries, costs at least S². Visiting each city once and delivering its full dᵢ attains equality. The last empty return costs 0 whether or not it is taken. Thus the minimum is exactly S² and every full-delivery order is optimal.

For the own example S=1+2+1+2=6 and the answer is 36.

Let I be input bytes. All programs perform O(I+n) work, or O(n) for ordinary bounded-width decimal input, and use only a running sum besides input/output storage. Streaming C++/Go/Java bases and ALL optimized versions use O(1) auxiliary space under the stated numeric bounds and fixed buffer sizes. Simple Rust retains its O(I) input String; simple Python retains split tokens and a slice of references, O(I+n) space, canonically O(n). The formula needs no distance array. S≤10⁹ and S²≤10¹⁸ fit signed 64-bit integers.

## Optimized solutions

**Historical measurements before the comment-only resubmission.** All versions use the SAME formula; the optimized ones change parsing and storage. The paired measurements before this comment-only resubmission were: C++0.015 s/104 KB versus simple 0.078 s/140 KB; Python 0.093 s/916 KB versus 0.093 s/7368 KB; Rust 0.031 s/216 KB versus 0.046 s/2140 KB; Java 0.125 s/388 KB (#11302204) versus 0.156 s/488 KB (#11303535); Go 0.046 s/996 KB (#11328908) versus 0.062 s/2776 KB (#11294777). These are separate observed judge runs, not a promise of repeatable speedup. Meaningful simple versions and substantive comments remain unchanged.

The shared [rating criteria](../../RATING_CRITERIA.md) apply: ordinary top 10 OR top 15%, tied ranks and upward-rounded percentages; exact-compiler 1–10 foreign rivals REPLACE ranks with reference 1/2/3,15% slack and at least one timer tick. Our memory<1024 KB waives memory; otherwise both metrics apply. Exclude our author and foreign times below 0.015 s before choosing a cohort; floor only our faster times. No separate first-place/30%-improvement/ID-date cutoff. All optimized versions here use<1024 KB and pass on TIME: C++1/226,Java 1/140,Python 2/139; Go has 4 EXACT rivals, THIRD#9163554 at 0.078 s/2368 KB gives time cap 0.093 s; Rust has 1 EXACT rival#11187852 at 0.031 s/2484 KB, time cap 0.046 s. Simple Python passes both 2/139; simple Rust 0.046 s/2140 KB passes time cap 0.046 s and memory cap 2856.60 KB. Simple Go passes time but 2776 KB exceeds 2723.20 KB; simple C++100/226 and Java 25/140 fail time and remain teaching versions. No qualitative ledger approval is needed.

## Language notes

C++ uses long long; Go/Rust int 64/i 64; Java long; Python exact integers. Java's simple StreamTokenizer temporarily represents only n≤100000 and dᵢ≤10000 as double, both exact, then casts before summing and multiplying in long. No cost is computed in floating point.

Optimized C++ reads 8192-byte fread blocks; optimized Java uses 4096-byte System.in blocks; optimized Go refills 8192 bytes above a bounded bufio reader, has a 128-byte inline token area and 64-byte reusable output capacity. Rust parses through stdin().lock().fill_buf()/consume() without retaining all input. All four readers handle split tokens and the last token at EOF. Go retains token bytes until conversion; C++, Java and Rust retain partially computed numeric values. Simple Go's bufio/Fscan and simple Java's buffered tokenizer also stream, unlike simple Rust and Python.

Optimized Python reads 16384-byte blocks and retains only that block's tokens and the unfinished token, not all distances. More generally its space is O(B+K), B=16384 and K=longest numeric token; under ordinary stated-width input K≤6, so bounded O(1). The unfinished token is joined to the next block before splitting; EOF yields it once. There is no per-city answer list. Maximum answer has 19 decimal digits and one newline. C++/Go/Java and optimized Rust iterate n distances; Python/Rust simple and Python optimized sum every token after the count, which is equivalent on the specified input with exactly n distances.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2111_math.cpp](2111_math.cpp) | G++ 13.2 x64 | math | O(I+n) | AC | 0.078 s | 140 KB | 11294774 |
| [2111_math.go](2111_math.go) | Go 1.14 x64 | math | O(I+n) | AC | 0.062 s | 2776 KB | 11294777 |
| [2111_math.java](2111_math.java) | Java 1.8 | math | O(I+n) | AC | 0.156 s | 488 KB | 11303535 |
| [2111_math.py](2111_math.py) | Python 3.12 x64 | math | O(I+n) | AC | 0.093 s | 7368 KB | 11294779 |
| [2111_math.rs](2111_math.rs) | Rust 1.75 x64 | math | O(I+n) | AC | 0.046 s | 2140 KB | 11294783 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2111_math_optimized.cpp](2111_math_optimized.cpp) | G++ 13.2 x64 | math | O(I+n) | AC | 0.015 s | 104 KB | 11303673 |
| [2111_math_optimized.py](2111_math_optimized.py) | Python 3.12 x64 | math | O(I+n) | AC | 0.093 s | 916 KB | 11303800 |
| [2111_math_optimized.rs](2111_math_optimized.rs) | Rust 1.75 x64 | math | O(I+n) | AC | 0.031 s | 216 KB | 11303801 |
| [2111_math_optimized.java](2111_math_optimized.java) | Java 1.8 | math | O(I+n) | AC | 0.109 s | 368 KB | 11335735 |
| [2111_math_parsing_implementation_optimized.go](2111_math_parsing_implementation_optimized.go) | Go 1.14 x64 | math, parsing, implementation | O(I+n) | AC | 0.046 s | 996 KB | 11328908 |
