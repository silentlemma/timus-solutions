# 1925. One Final Value to Match an Aggregate

[Timus 1925](https://acm.timus.ru/problem.aspx?space=1&num=1925) · difficulty 70 · math

Original problem by Pavel Ageev, from Ural Regional Team Programming Contest 2012.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A sequence of n past rounds is known. In round i, a displayed value bᵢ
had intended input bᵢ−2, but the actual input was gᵢ. The current round
displays k. Only the total over all n+1 rounds is checked: actual inputs
must sum to the sum of intended inputs. Choose a nonnegative integer
for the current round, or report that none exists. Past rounds need not
be individually correct. Limits: 1 second, 64 MB.

## Input

The first line contains n and k, with 1≤n,k≤100. Each of the next n lines contains one pair bᵢ,gᵢ; each value is in 0..100.

## Output

Print the required nonnegative integer, including zero if appropriate.
There is no upper bound of 100 on this output. If impossible, print
exactly `Big Bang!`, with its space, capitalization and exclamation mark.

## Checking

Compare whitespace-separated tokens exactly: either the integer or
the two tokens `Big` and `Bang!`.

## Examples

```
4 1
0 9
100 0
100 1
4 1
```

```
184
```

```
2 8
0 9
2 4
```

```
Big Bang!
```

## Solution

Let x be today's input. The check compares the sums over all n + 1
rounds: g₁ + … + gₙ + x = (b₁ − 2) + … + (bₙ − 2) + (k − 2). So
x = k − 2 + Σ(bᵢ − gᵢ − 2); if it is negative, no input works and the
answer is `Big Bang!`. Arithmetic takes O(n).

Storage facts for the retained implementations, including input and output: C++ (basic): `O(n)`; Go (basic): `O(n+B)`; Java/Rust/Python (basic): `O(I+n)`; C++/Java (separate retained alternative): `O(1)`; Python (separate retained alternative): `O(I+n)`. Here I is the input byte count, n the number of past rounds and B bounded I/O storage. Bounded canonical fields can make these input terms constant. The mathematical algorithm and the time bounds in the solution tables are unchanged.

Pitfalls:

- the running total may become negative in the middle and still end
  nonnegative, so decide only at the end;
- zero is a valid answer;
- every round, today's included, subtracts 2.

## Optimized solutions

optimized Python implementation. Keep current-2+sum(displayed-entered-2). Accumulate directly in a local loop instead of a separate helper and pair generator. Decide only after every pair: an intermediate negative value may recover; zero is valid. Print the final value or exactly Big Bang!. O(N) time and token storage under the bounded integer widths; O(1) arithmetic state. The teaching helper remains.

The Python alternative uses normal interpreter exit. Its local loop replaces a helper and pair generator; this does not guarantee a portable speed improvement. It supplies qualifying Python coverage under the shared policy, while the separate teaching helper remains.

The C++ alternative reads pairs with scanf and accumulates their contribution immediately instead of retaining history. This keeps only constant arithmetic and I/O state.

The Java alternative parses numbers manually in 1 KB blocks rather than with Scanner and accumulates each pair directly instead of retaining history.

Recorded comparisons: C++: equal time with less memory; Java: lower time and memory; Python: lower time and memory. These are paired judge observations, not a portable speed guarantee.

## Language notes

The aggregate equation determines exactly one candidate x. Since b,g<=100 and n,k<=100, every signed running value lies between -10201 and 9898;32-bit signed arithmetic is safe. The final answer can exceed 100 and zero is valid. Do not reject an intermediate negative prefix: the own example starts at-1, falls to-12, then recovers to 184. The second example has final-9 and is impossible. Separate totals of intended and actual inputs, or direct search over nonnegative current inputs, verify the equation without copying the running-balance implementation.

The basic Go version scans numeric fields as strings and converts them with decimal strconv.Atoi. This preserves decimal leading-zero input such as 0009 without fmt.Fscan inferring octal. Its readable history container and summation helper remain. Its exact current source is Accepted and qualifies, so the same file serves the basic and fast roles.

The [shared criteria](../../RATING_CRITERIA.md) use top ten or top 15% for ALL families. With 1–10 exact-compiler rivals, reference comparison REPLACES ranks: time may exceed the reference by 15% or one displayed tick, whichever allowance is larger; memory may exceed it by 15% when our usage is at least 1024 KB. Foreign times STRICTLY below 0.015 s are EXCLUDED before choosing/counting cohorts; only our smaller time is floored to 0.015 s. Ties share rank. Own memory STRICTLY below 1024 KB means time only. There is no separate first-place requirement or automatic empty-group pass. The qualification summary uses saved audit snapshots rather than live rankings.

Stored cases respect the original integer bounds and cover aggregate equality, a unique nonnegative candidate, zero and negative totals, extreme balances, reordered history and decimal input across a buffer boundary. The bundled token runner checks saved expected answers. For a separate independent validation, compute intended and actual totals separately or search the bounded nonnegative candidate range. Whitespace between Big and Bang! is flexible; capitalization, punctuation and numeric spelling are exact.

The readable basic implementations already provide source-verified qualifying coverage for Rust; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

The tables use L=I for the input byte count, so O(L+n) and O(I+n) denote the same bound.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1925_math.cpp](1925_math.cpp) | G++ 13.2 x64 | math | O(L+n) time; O(n) space | AC | 0.015 s | 428 KB | 11291544 |
| [1925_math.go](1925_math.go) | Go 1.14 x64 | math | O(L+n) time; O(n+B) space | AC | 0.031 s | 1080 KB | 11333022 |
| [1925_math.java](1925_math.java) | Java 1.8 | math | O(L+n) time; O(L+n) space | AC | 0.140 s | 1796 KB | 11291560 |
| [1925_math.py](1925_math.py) | Python 3.12 x64 | math | O(L+n) time; O(L+n) space | AC | 0.093 s | 504 KB | 11291556 |
| [1925_math.rs](1925_math.rs) | Rust 1.75 x64 | math | O(L+n) time; O(L+n) space | AC | 0.031 s | 236 KB | 11291566 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1925_math_optimized.cpp](1925_math_optimized.cpp) | G++ 13.2 x64 | math | O(L+n) time; O(1) space | AC | 0.015 s | 124 KB | 11303650 |
| [1925_math_optimized.java](1925_math_optimized.java) | Java 1.8 | math | O(L+n) time; O(1) space | AC | 0.078 s | 364 KB | 11303789 |
| [1925_math_optimized.py](1925_math_optimized.py) | Python 3.12 x64 | math | O(L+n) time; O(L+n) space | AC | 0.078 s | 436 KB | 11302116 |
