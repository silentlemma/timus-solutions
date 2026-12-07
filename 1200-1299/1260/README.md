# 1260. Rows with age gaps of at most two

[Timus 1260](https://acm.timus.ru/problem.aspx?space=1&num=1260) · difficulty 112 · dp

Original problem by Alexander Ipatov, from the Open Team Programming Contest for Schoolchildren of the Sverdlovsk Region, October 11, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

N students aged 1, 2, …, N years (1 ≤ N ≤ 55) sit in a row. The one
aged 1 sits at the left end, and the ages of any two neighbours differ by
at most 2. How many such rows are there?

Time limit: 1 second. Memory limit: 64 MB.

## Input

N.

## Output

The number of rows.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
7
```

Output:

```
14
```

## Solution

Let a(k) be the number of rows for the ages 1..k. Look at who sits
second:

- age 2: the rest is a row of 2..k starting with 2, the same problem
  shifted by one, a(k − 1) ways;
- age 3, then age 2: the next must be 4, and the rest is a row of 4..k
  starting with 4, a(k − 3) ways;
- age 3, but 2 later: the neighbours of 2 can only be 1, 3 and 4, and 1
  and 3 are already taken next to each other, so 2 sits at the right end
  next to 4. This forces the zigzag 1, 3, 5, … up the odd ages and back
  down the even ones to 4, 2: exactly one row.

So a(k) = a(k − 1) + a(k − 3) + 1, with a(1) = a(2) = 1 and a(3) = 2.
Running the rule backwards gives a(0) = 0 and a(−1) = −1, which lets the
loop start from k = 1 with no special cases. a(55) = 1 388 937 263
still fits in 32 bits, but C++, Go, Java and Rust use 64-bit integers,
and Python uses its arbitrary-precision integers. `O(N)`.

Pitfalls:

- the third case is easy to miss: for N = 5 it is the row 1, 3, 5, 4, 2
  (test 05);
- N = 1 and N = 2 both have a single row (tests 02, 03).

The recurrence was compared with listing all permutations for N up to
10.

## Optimized solutions

Optimized Java retains the recurrence and three long counters. Fixed input/output buffers and manual decimal parsing/formatting replace Scanner.nextInt() and println in the readable version. For 1 ≤ N ≤ 55 there are at most 54 recurrence steps: O(N) time and O(1) bounded-word auxiliary space.

optimized Python implementation keeps the same recurrence and rolling state (-1,0,1), not an eliminated DP table. Read the whole byte input and run the loop at module scope, then print, flush stdout and call os._exit(0). This skips interpreter shutdown without changing the answer or asymptotic arithmetic. There are three counters: O(1) bounded-word algorithmic state for N≤55, plus input storage O(I); no claim that a slot count means constant bits for unbounded N. Measured source/runtime pairs do not isolate which code change caused a gain. The simple source remains available.

optimized Rust implementation. Keep a(k)=a(k-1)+a(k-3)+1 and the same rolling initial state (-1,0,1). Three accumulators replace no additional table: each iteration simultaneously advances all three old values. Time O(N), three bounded integer slots. With N<=55 the counts fit signed 64 bits; a conservative bound a(N)<2^N suffices. Keep i64 accumulators and emit the final number directly; no decoded input or Rust output formatting is retained. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Go implementation. Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a reused output buffer. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

## Language notes

The source-matched audit qualifies C++ and optimized Java/Python. Both Go versions qualify: the readable version compares time and memory, while the optimized version is below the memory-waiver threshold and compares time only. Both Rust versions qualify. Readable Java/Python remain teaching alternatives. Apply the shared [rating criteria](../../RATING_CRITERIA.md).

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1260_dp.cpp](1260_dp.cpp) | G++ 13.2 x64 | dp | O(N) | AC | 0.015 s | 128 KB | 11284122 |
| [1260_dp.go](1260_dp.go) | Go 1.14 x64 | dp | O(N) | AC | 0.046 s | 1076 KB | 11284124 |
| [1260_dp.java](1260_dp.java) | Java 1.8 | dp | O(N) | AC | 0.093 s | 1568 KB | 11284130 |
| [1260_dp.py](1260_dp.py) | Python 3.12 x64 | dp | O(N) | AC | 0.109 s | 404 KB | 11284128 |
| [1260_dp.rs](1260_dp.rs) | Rust 1.75 x64 | dp | O(N) | AC | 0.015 s | 232 KB | 11284131 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1260_dp_optimized.java](1260_dp_optimized.java) | Java 1.8 | dp | O(N) time; O(1) auxiliary space | AC | 0.093 s | 308 KB | 11338284 |
| [1260_dp_optimized.py](1260_dp_optimized.py) | Python 3.12 x64 | dp | O(N) | AC | 0.078 s | 564 KB | 11327021 |
| [1260_dp_optimized.rs](1260_dp_optimized.rs) | Rust 1.75 x64 | dp | O(N) | AC | 0.031 s | 56 KB | 11325091 |
| [1260_dp_optimized.go](1260_dp_optimized.go) | Go 1.14 x64 | dp | O(N) | AC | 0.031 s | 932 KB | 11330999 |