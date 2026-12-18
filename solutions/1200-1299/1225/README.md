# 1225. Rows of white, blue and red stripes

[Timus 1225](https://acm.timus.ru/problem.aspx?space=1&num=1225) · difficulty 35 · dp

Original problem from the Central Russia regional quarterfinal of the ACM ICPC 2002–2003, Rybinsk, October 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A row of `N ≤ 45` stripes is made of white, blue and red ones. No two
neighbouring stripes share a colour, and a blue stripe must stand between
a white and a red one. Count the possible rows.

Time limit: 1 second. Memory limit: 64 MB.

## Input

One positive integer `1 ≤ N ≤ 45`, the number of stripes.

## Output

The number of rows.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
6
```

Output:

```
16
```

## Solution

A blue stripe needs neighbours on both sides, so a row never ends in
blue; it ends in white or red. Let `f(n)` count the valid rows of length
`n`. Before a last white stripe there is either red, which closes a valid
row of length `n − 1` ending in red, or blue preceded by red, which
closes a valid row of length `n − 2` ending in red; the same holds for
red with the colours swapped. By symmetry half of the rows of each length
end in red, so `f(n) = f(n − 1) + f(n − 2)` with `f(1) = f(2) = 2`:
twice the Fibonacci numbers. `O(N)`.

The recurrence implementations retain two integer accumulators, `O(1)` arithmetic entries. Under N≤45 the largest answer 2269806340 fits their 64-bit types (Python integers are also bounded here). They do O(N) additions, plus reader/library buffers and output formatting. Rust reads one input line; Python temporarily allocates input text or bytes during integer conversion, while optimized Go retains its explicit input buffer, so add O(I) input space for I bytes rather than calling every reader constant-space. The generating-function Python source instead allocates O(N) bits for its numerator/division workspace and result, with at most 2945 numerator bits here; its one division is not constant work for unbounded N.

Pitfalls:

- a single stripe can be white or red but not blue, so `f(1) = 2`;
- for `N = 45` the count is 2,269,806,340, beyond 32-bit signed integers.

The formula was checked by brute force over all colourings up to 12
stripes, and every `N` from 1 to 45 was compared with a separately
written solution.

## Optimized solutions

**Python: generating function.** Alternative exact generating-function algorithm: valid flags number 2·Fib(N). With B=2^64, extract coefficient N−1 of 1/(1−x−x²) as floor(B^(N+1)/(B²−B−1)) mod B, then double it. For 1≤N≤45 the coefficients fit a base-B digit and the remaining positive tail is below one, so there is no carry. No floating point or embedded answers. One division on O(N)-bit integers (at most 2945-bit numerator), not constant-cost arithmetic for unbounded N. Keep the readable recurrence.

The optimized Java solution parses the number byte by byte from `System.in` instead of using `Scanner`.

Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule.

**Go.** Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a preallocated slice with capacity 24 bytes, holding one decimal answer and its newline for a single write. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

Recorded comparisons: Java: lower time and memory; Python: lower time at the cost of more memory; Go: lower time and memory. These are paired judge observations, not a portable speed guarantee.

## Language notes

The generating-function Python version and the iterative Python recurrence are different algorithms. Only the former needs arbitrary-precision division; the recurrence versions keep two accumulators. The Go and Java optimizations retain the recurrence and change parsing or output.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1225_dp.cpp](1225_dp.cpp) | G++ 13.2 x64 | dp | O(N) | AC | 0.015 s | 128 KB | 11283710 |
| [1225_dp.go](1225_dp.go) | Go 1.14 x64 | dp | O(N) | AC | 0.031 s | 1072 KB | 11283711 |
| [1225_dp.java](1225_dp.java) | Java 1.8 | dp | O(N) | AC | 0.125 s | 1576 KB | 11283713 |
| [1225_dp.py](1225_dp.py) | Python 3.12 x64 | dp | O(N) | AC | 0.093 s | 372 KB | 11283712 |
| [1225_dp.rs](1225_dp.rs) | Rust 1.75 x64 | dp | O(N) | AC | 0.015 s | 216 KB | 11283714 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1225_dp_optimized.java](1225_dp_optimized.java) | Java 1.8 | dp | O(N) | AC | 0.093 s | 316 KB | 11303728 |
| [1225_math_optimized.py](1225_math_optimized.py) | Python 3.12 x64 | math | One O(N)-bit integer division; O(N) bits | AC | 0.062 s | 660 KB | 11336122 |
| [1225_dp_optimized.go](1225_dp_optimized.go) | Go 1.14 x64 | dp | O(N) | AC | 0.015 s | 924 KB | 11330987 |
