# 1619. Big Brother

[Timus 1619](https://acm.timus.ru/problem.aspx?space=1&num=1619) · difficulty 717 · math

Original problem from the SPbSU ITMO Contest at the Petrozavodsk Training Camp, Winter 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

During a year the elder brother gets K one-euro coins and the younger
one gets M, one coin at a time, in a uniformly random order. The elder
gets angry if at some moment the younger has more money. For each of N
cases (N ≤ 2004, 0 ≤ K, M ≤ 10⁴) print the probability that he never
does, with an error of at most 10⁻⁶.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains the integer N, the number of cases, with N≤2004. Each of the next N lines contains two integers K,M with 0≤K,M≤10000, the elder’s and younger’s total numbers of one-euro coins.

## Output

The probabilities, one per line.

## Checking

Local `judging: float:1e-6` splits output on whitespace and requires exactly N tokens. Actual and expected numbers must be finite. Each pair is compared by |actual−expected|≤10⁻⁶·max(1,|expected|); valid reference probabilities are in [0,1], so here this is an absolute tolerance of 10⁻⁶. Equivalent decimal/scientific notation and different whitespace layouts are accepted; extra/missing tokens, NaN, infinity and excessive error are rejected. The checker does not require exactly eight decimal places or enforce a separate probability-range test. The required output format remains one probability per line.

## Examples

### Example 1

Input:

```
4
3 1
2 4
0 0
1 1
```

Output:

```
0.75
0
1
0.5
```

## Solution

The orders are lattice paths with K steps of one kind and M of the
other, C(K + M, M) of them. If M > K the younger ends ahead, so the
answer is 0. Otherwise the bad paths are those that at some moment have
the younger one coin ahead; reflecting its prefix through the first bad
moment turns it into a path with K + 1 and M − 1 coins, one to one, so
there are C(K + M, M − 1) bad paths. The probability is

1 − C(K + M, M − 1) / C(K + M, M) = 1 − M / (K + 1) = (K − M + 1) / (K + 1).

`O(1)` per case.

Pitfalls:

- equal amounts are fine: only being strictly ahead angers the elder,
  so K = M = 1 gives 1/2, not 0 (example);
- K = M = 0 gives 1, and M > K gives exactly 0 (test 03).

The formula matches counting all orders for every K, M ≤ 8.

## Optimized solutions

Every file uses the same ballot/reflection formula; no simulation, factorials or binomial coefficients are evaluated. The teaching files format nonzero probabilities with ten fractional digits using floating-point arithmetic. Optimized Go and Java instead compute floor((K−M+1)·10⁸/(K+1)) in 64-bit integers and emit eight zero-padded fractional digits, handling M>K as 0 and M=0 as 1 separately. For the proper-fraction branch 0<M≤K, the result is below 1 and truncation has absolute error strictly below 10⁻⁸, within the required 10⁻⁶. Products are at most 10001·10⁸ and fit signed 64-bit. Java replaces StreamTokenizer/String.format(Locale.ROOT) with direct buffered ASCII parsing and a reusable eight-character digit array; Go replaces fmt-based parsing/formatting with raw syscall buffers. Optimized Python is different: it skips the header line, parses each remaining nonblank K M line and writes a floating-point result rounded to eight places immediately, rather than retaining all split input and output strings. All files process valid declared cases; Python’s line format relies on one pair per input line.

Go submission 11321910 took 0.015 s and used 328 KB. The simple version took 0.015 s and used 1184 KB.

Java submission 11317935 took 0.062 s and used 500 KB. The simple version took 0.156 s and used 4196 KB.

Python submission 11317944 took 0.062 s and used 372 KB. The simple version took 0.062 s and used 800 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321893 · Rust 1.75 x64 №11321911 · Go 1.14 x64 №11322083 · Java 1.8 №11322084 · Python 3.12 x64 №11322085.

## Language notes

Per-case arithmetic is O(1), with O(N) total bounded-number work and output, plus parsing of I input bytes. Teaching C++/Go stream through fixed I/O buffers and use O(1) numeric state. Teaching Java accumulates O(N) output strings; teaching Python retains all input tokens and an O(N) answer list, O(I+N) space; teaching Rust retains the input String and output String, also O(I+N). Optimized Java still stores O(N) output in StringBuilder plus eight digit chars and a bounded BufferedInputStream. Optimized Python retains only its current line of length L and fixed runtime buffers, O(L) auxiliary input space; it does not accumulate N answers. Optimized Go has a 4096-byte input array and a fixed 2004×11=22044-byte output array regardless of current N. Each proper fraction uses exactly 11 bytes including newline; literal 0/1 use two, so the maximum declared batch fits.

Current cached numerical coverage is provided by C++/Python/Rust teaching files and optimized Java. The preserved Rust Accepted 0.001 s remains its measured value; current policy compares our times below 0.015 s as 0.015 s. Go has no eligible rivals after language fallback, so its numerical ranking is unknown, not a measured failure. Its exact-source optimized Accepted has a separate source-bound qualitative approval against C++; this does not invent a place. The retained Go marker is explained below. Apply the shared [rating criteria](../../RATING_CRITERIA.md), with time only for memory strictly below 1024 KB. All eight sources, meaningful comments and paired compiler/Accepted/time/memory values are unchanged. For M=0 there are no bad orders; the formula gives 1 without evaluating a binomial coefficient with lower index−1.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1619_math.cpp](1619_math.cpp) | G++ 13.2 x64 | math | O(N) | AC | 0.015 s | 124 KB | 11321893 |
| [1619_math.go](1619_math.go) | Go 1.14 x64 | math | O(N) | AC | 0.015 s | 1184 KB | 11322083 |
| [1619_math.java](1619_math.java) | Java 1.8 | math | O(N) | AC | 0.156 s | 4196 KB | 11322084 |
| [1619_math.py](1619_math.py) | Python 3.12 x64 | math | O(N) | AC | 0.062 s | 800 KB | 11322085 |
| [1619_math.rs](1619_math.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.001 s | 252 KB | 11321911 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1619_math_optimized.go](1619_math_optimized.go) \* | Go 1.14 x64 | math | O(N) | AC | 0.015 s | 328 KB | 11321910 |
| [1619_math_optimized.java](1619_math_optimized.java) | Java 1.8 | math | O(N) | AC | 0.062 s | 500 KB | 11317935 |
| [1619_math_optimized.py](1619_math_optimized.py) | Python 3.12 x64 | math | O(N) | AC | 0.062 s | 372 KB | 11317944 |

\* Retained Go marker: no eligible numerical reference exists, so ranking is unknown rather than a known performance failure. Its separate exact-source qualitative approval does not create a measured rank or automatically remove this marker.
