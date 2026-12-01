# 1189. Pairs X + Y = N where Y is X with one digit struck out

[Timus 1189](https://acm.timus.ru/problem.aspx?space=1&num=1189) · difficulty 501 · math

Original problem by Vladimir Lelyukh and Roman Elizarov, from the ACM ICPC Northeastern European Regional Contest 2001–2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given `10 ≤ N ≤ 10⁹`, find all pairs `X + Y = N` where `X` has at least
two digits and no leading zero, and `Y` is `X` with one digit struck out,
written with one digit fewer than `X` (so it may start with zeros). Print
their number and the pairs in increasing order of `X`.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`.

## Output

First line: the number of distinct pairs. Then one line per pair
in increasing X order, exactly X + Y = N, with one ASCII space
on each side of + and =. X has no leading zero; Y is padded to
exactly digits(X)−1 digits, even when zero.

## Checking

The repository uses lines comparison: line order and tokens must
match the reference, while whitespace separators are normalized.
This alone does not enforce exactly one space. The required pair
format above still applies; the programs emit those literal spaces.

## Examples

### Example 1

Input:

```
100
```

Output:

```
3
91 + 9 = 100
95 + 5 = 100
100 + 00 = 100
```

## Solution

Strike the digit `d` at place `k` (counted from the right, starting at 0)
out of `X`. Write `X = (10a + d)·10ᵏ + b` with `b < 10ᵏ`; then
`Y = a·10ᵏ + b`, and

`X + Y = (11a + d)·10ᵏ + 2b = N`.

So `2b` is congruent to `N` modulo `10ᵏ`. Since `2b < 2·10ᵏ`, it is
either `N mod 10ᵏ` or that plus `10ᵏ`, and it must be even with
`b < 10ᵏ`. The rest, `(N − 2b)/10ᵏ`, is `11a + d`, which gives `a` and
`d` by division by 11; the remainder must be a real digit, not 10. Keep
`X` if it has at least two digits and starts with a non-zero digit, that
is, `a > 0` or `d > 0`. At most two candidates per place; including
output, `O((log N)^2)` in all.

Pitfalls:

- the same pair can come from striking different equal digits, as in
  `11 + 1 = 12`, so candidates go into a set;
- `Y` is printed with exactly one digit fewer than `X`, with leading
  zeros, as in `301 + 01`;
- the remainder `d` from the division by 11 can be 10, which is not a
  digit.

The answers were compared with a direct search over all `X` for every `N`
up to 1199 and for 150 random `N` up to 200000, and with a separately
written solution on every test.

## Optimized solutions

Go and Rust keep the same two carry cases per decimal place. N≤10⁹ has at most ten places, hence at most twenty generated candidates; insert them into a fixed sorted array, rejecting duplicates, instead of a map or BTreeSet. Compute the second field width by integer division and emit exactly digits(X)−1 digits for Y, including leading zeroes. In Go, the count and at most twenty pairs fit in 1024 bytes because each pair line uses at most 36 bytes. Go uses the standard handles directly with a fixed input block and emits decimal digits into that output buffer. Rust uses a C-runtime entry and buffered CRT character I/O, with fixed decimal digit arrays rather than format strings. Time remains O((log N)²), storage O(log N). All simple sources remain; C++/Java/Python reuse admitted bases.

The accepted Rust 1.75 x64 run takes 0.046 s versus 0.015 s for the base and uses 60 KB versus 236 KB.

The source-bound cache confirms C++/Java/Python bases and both
Python revisions. Below 1024 KB only time applies; Java at 1872 KB
passes both metrics. Rust base/optimized pass known same-language
fallback against two Rust 1.58 rivals. Go has no rival in any
compiler version, so its numerical ranking is unknown. The saved
optimized-Go model-assisted review with manual adjudication of
batch exceptions is separate from numerical rank and does not
claim an independent proof of every source. Output/Checking
clarification changes its statement binding, to renew in the
final audit. Retain the historical Go marker without calling it
a known failure. All simple sources and raw Accepted pairs remain;
qualifying bases need no copies. Use the shared
[rating criteria](../../RATING_CRITERIA.md).

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1189_math_optimized.py`. The standalone program flushes both output streams before os._exit(0), avoiding interpreter teardown after the complete answer has been written. This changes process shutdown, not the mathematical algorithm; the simple version remains available.

Accepted #11328517 (Python 3.12 x64): **0.078 s / 736 KB**. Archived comparison: `1189_math.py` (Python 3.12 x64) — 0.093 s / 448 KB (#11283427).

## Language notes

These notes describe the simple implementations.

- All languages print `Y` with a width taken from the length of `X` and
  zero padding.

## Solutions

The earlier qualitative approval of `1189_math_optimized.go` has been individually revalidated against `1189_math.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1189_math.cpp](1189_math.cpp) | G++ 13.2 x64 | math | O((log N)^2) | AC | 0.015 s | 188 KB | 11283417 |
| [1189_math.go](1189_math.go) | Go 1.14 x64 | math | O((log N)^2) | AC | 0.031 s | 1124 KB | 11283420 |
| [1189_math.java](1189_math.java) | Java 1.8 | math | O((log N)^2) | AC | 0.109 s | 1872 KB | 11283428 |
| [1189_math.py](1189_math.py) | Python 3.12 x64 | math | O((log N)^2) | AC | 0.093 s | 448 KB | 11283427 |
| [1189_math.rs](1189_math.rs) | Rust 1.75 x64 | math | O((log N)^2) | AC | 0.015 s | 236 KB | 11283431 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1189_math_optimized.rs](1189_math_optimized.rs) | Rust 1.75 x64 | math | O((log N)²) | AC | 0.046 s | 60 KB | 11315434 |
| [1189_math_optimized.go](1189_math_optimized.go) \* | Go 1.14 x64 | math | O((log N)²) | AC | 0.015 s | 312 KB | 11315840 |
| [1189_math_optimized.py](1189_math_optimized.py) | Python 3.12 x64 | math | O((log N)^2) | AC | 0.078 s | 736 KB | 11328517 |

\* Historical Go marker retained with unknown numerical rating; it does not prove failure.
