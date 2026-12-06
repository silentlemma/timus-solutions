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
answer is `Big Bang!`. Arithmetic takes O(n). The simple C++/Go/Java/Rust implementations retain O(n) history. Python instead consumes a lazy pair generator, but its whole-input split tokens still require O(L+n) storage, with L input bytes. Rust also retains the whole input String. Optimized C++/Java/Rust accumulate without history and use O(1) arithmetic/I/O state; optimized Python still retains all tokens. General input time is O(L+n).

Pitfalls:

- the running total may become negative in the middle and still end
  nonnegative, so decide only at the end;
- zero is a valid answer;
- every round, today's included, subtracts 2.

## Optimized solutions

optimized Python implementation. Keep current-2+sum(displayed-entered-2). Accumulate directly in a local loop instead of a separate helper and pair generator. Decide only after every pair: an intermediate negative value may recover; zero is valid. Print the final value or exactly Big Bang!. O(N) time and token storage under the bounded integer widths; O(1) arithmetic state. The teaching helper remains.

The Python alternative uses normal interpreter exit. Its local loop replaces a helper and pair generator; this does not guarantee a portable speed improvement. It supplies qualifying Python coverage under the shared policy, while the separate teaching helper remains.

optimized Rust implementation. Keep the balance equation current-2+sum(displayed-entered-2). Process every historical pair before deciding: an intermediate negative balance may recover later. Print the final integer including zero, or exactly Big Bang! only if it is negative. Time O(N), constant arithmetic state under the input limits. Read and add each pair directly, removing the stored history vector and decoded input. Auxiliary state O(1). The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

The C++ alternative reads pairs with scanf and accumulates their contribution immediately instead of retaining history. This keeps only constant arithmetic and I/O state.

The Java alternative parses numbers manually in 1 KB blocks rather than with Scanner and accumulates each pair directly instead of retaining history.

## Language notes

The aggregate equation determines exactly one candidate x. Since b,g<=100 and n,k<=100, every signed running value lies between -10201 and 9898;32-bit signed arithmetic is safe. The final answer can exceed 100 and zero is valid. Do not reject an intermediate negative prefix: the own example starts at-1, falls to-12, then recovers to 184. The second example has final-9 and is impossible. Separate totals of intended and actual inputs, or direct search over nonnegative current inputs, verify the equation without copying the running-balance implementation.

Basic C++/Go/Java/Rust retain n pairs; both Python versions use lazy int/pair iteration over an ALREADY MATERIALIZED whole-input split list, not streamed input. Rust base also keeps input String; Java Scanner has a conservative O(L) token-buffer upper bound. With L input bytes and B maximum numeric token, total space is C++O(n), revised GoO(n+B), basic Java/RustO(L+n), both PythonO(L+n). Optimized C++/Java/Rust use O(1) bounded buffers/state and O(L+n) time; Java input 1024 bytes, Rust getchar/putchar C entry, temporary digits 20. Return from Rust C main flushes C streams; no decoded input/output String or history is retained. Other sources use normal process exit. Basic helpers and substantive comments are preserved.

The basic Go version scans numeric fields as strings and converts them with decimal strconv.Atoi. This preserves decimal leading-zero input such as 0009 without fmt.Fscan inferring octal. Its readable history container and summation helper remain. Its exact current source is Accepted and qualifies, so the same file serves the basic and fast roles.

The [shared criteria](../../RATING_CRITERIA.md) use top ten or top 15% for ALL families. With 1..10 exact-compiler rivals, selected reference plus judge tick REPLACES ranks. Foreign times STRICTLY below 0.015 s are EXCLUDED before choosing/counting cohorts; only our smaller time is floored to 0.015 s. Ties share rank. Own memory STRICTLY below 1024 KB means time only. There is no separate first-place requirement,30% improvement admission or automatic empty-group pass. The qualification summary uses saved audit snapshots rather than live rankings.

All five language families have qualifying exact-source coverage. C++ and Rust have qualifying basic and distinct alternatives; Java and Python use their alternatives for speed while preserving readable bases. Go uses its basic source for both roles and passes the small exact-compiler comparison for both metrics. Rust has no current-compiler rivals, so its numerical admission explicitly falls back to older Rust versions under the shared rules. This fallback is not a qualitative approval or an exact-compiler small-cohort comparison.

Stored cases respect the original integer bounds and cover aggregate equality, a unique nonnegative candidate, zero and negative totals, extreme balances, reordered history and decimal input across a buffer boundary. The bundled token runner checks saved expected answers. For a separate independent validation, compute intended and actual totals separately or search the bounded nonnegative candidate range. Whitespace between Big and Bang! is flexible; capitalization, punctuation and numeric spelling are exact.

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
| [1925_math_optimized.rs](1925_math_optimized.rs) | Rust 1.75 x64 | math | O(L+n) time; O(1) space | AC | 0.062 s | 56 KB | 11324855 |
