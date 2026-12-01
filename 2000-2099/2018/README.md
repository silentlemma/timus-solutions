# 2018. Counting Sequences with Bounded Runs

[Timus 2018](https://acm.timus.ru/problem.aspx?space=1&num=2018) · difficulty 102 · dp, prefix_sums

Original problem by Olga Soboleva, prepared by Alex Samsonov, from the NEERC 2014 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Count length-`n` sequences over symbols 1 and 2. A consecutive run of ones
may have length at most `a`; a run of twos may have length at most `b`.
Two sequences are different if some position differs. Return the count
modulo `1,000,000,007`.

The limits are `1 ≤ a,b ≤ 300` and `max(a,b)+1 ≤ n ≤ 50,000`.
Time limit: 2 seconds. Memory limit: 64 MB.

## Input

The only line contains `n a b`.

## Output

Print the number of valid sequences modulo `1,000,000,007`.

## Checking

Outputs are compared token by token.

## Examples

```
4 1 2
```

```
5
```

## Solution

Let one[i] be the number of valid sequences of length i that end with a
run of ones, and two[i] those that end with a run of twos. A sequence
ending with a run of r ones, 1 ≤ r ≤ a, is a sequence of length i − r
that ends with twos, followed by the run; the empty sequence counts once
on each side, one[0] = two[0] = 1. So

- one[i] = two[i − 1] + two[i − 2] + … + two[max(0, i − a)],
- two[i] = one[i − 1] + … + one[max(0, i − b)],

and the answer is one[n] + two[n] modulo 10⁹ + 7. Each sum is the
difference of two prefix sums of the same array, so every length takes
`O(1)`, `O(n)` in all. All five simple implementations retain one, two and their two prefix-sum arrays: four arrays of n+1 entries, so auxiliary space is O(n). The optimized C++, Java and Python keep only two bounded windows, taking O(a+b) state and O(n) time.

There are exactly five valid words: 1212, 1221, 2121, 2122 and 2212. Each one is isolated and no run of twos exceeds two positions.

Pitfalls:

- the empty sequence counts once in each sum and never as an answer;
- the difference of two prefix sums modulo 10⁹ + 7 can be negative.

## Optimized solutions

`2018_dp_prefix_sums_optimized.py`. Keep the exact two sliding-sum DP and bounded ring buffers. Advance ring indices with comparisons and wrap-to-zero instead of modulo. Each updated window lies strictly between −MOD and 2*MOD, so one addition or subtraction restores [0,MOD); only the final answer uses the existing modulo. Recurrence, expired entries and boundary cases remain unchanged. O(N) time and O(A+B) state, with no whole-prefix arrays; retain the readable DP.

Exact-source CPython 3.12 Accepted #11326671: 0.093 s / 536 KB. Comparison saved 2026-11-20 on the current language-family compiler cohort: time rank 2/106, memory rank 6/106. Below 1024 KB, strict admission uses time only.

- `2018_dp_prefix_sums_optimized.py`: 0.093 s / 536 KB; retained teaching base `2018_dp_prefix_sums.py` (Python 3.12 x64): 0.156 s / 8624 KB; time change -40.4%; memory change -93.8%.

The optimized Java solution keeps only the values the sums still need:
the last a + 1 values of two and the last b + 1 values of one, in
circular buffers, together with the two window sums, which are moved one
step for every length instead of being taken from prefix sums. It also
parses the three numbers by hand instead of using `Scanner`: 0.093 s
instead of 0.125 s and 408 KB instead of 3140 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`2018_parsing_optimized.go` uses a different DP from the four-array base Go. Let A=x+...+x^a and B=x+...+x^b describe a nonempty run. Let U,V be the generating functions for nonempty valid words ending in 1,2. Appending their last run gives U=A(1+V), V=B(1+U), so the generating function counting every word, including the empty word once, is F=1+U+V=(1+A)(1+B)/(1-AB). Substituting the finite geometric sums and cancelling (1-x)^2 gives `F(x)=(1-x^(a+1))(1-x^(b+1))/(1-2x+x^(a+2)+x^(b+2)-x^(a+b+2))`.

Let c_0=1, c_i=0 for i<0, and [condition] be 1 when true and 0 otherwise. Comparing coefficients for i>=1 yields `c_i=2c_(i-1)-c_(i-a-2)-c_(i-b-2)+c_(i-a-b-2)-[i=a+1]-[i=b+1]+[i=a+b+2]`, modulo 1000000007. The final answer is c_n. The three indicator corrections come from the numerator; both negative corrections apply when a=b. This c_0 counts the real empty word once, unlike the two artificial one[0],two[0] boundary sentinels in the simple DP. The polynomial identity has constant denominator coefficient 1, so it uniquely determines every subsequent coefficient and proves the recurrence.

Only the previous coefficient and delays a+2,b+2,a+b+2 are needed. The code stores residues in a uint32 ring of C=min(n+1,a+b+3) slots and uses int64 for the signed update. Before iteration i, the three cursors point to (i-a-2),(i-b-2),(i-a-b-2) modulo C; a coefficient is read only when its index is nonnegative. When the full delay is reachable, C exceeds it, preventing overwrite; otherwise n+1 slots retain every computed coefficient. Store c_i, then advance every cursor with wrap-to-zero. Time is O(n), state O(min(n,a+b)). This replaces the base arrays, rather than merely specializing their parser.

The file also uses a fixed 256-byte input buffer, local digit cursors with negative decimal accumulation and optional signs, and direct decimal byte output with partial-write handling. Its existing comments first define the conceptual one/two states, then explicitly eliminate them through this F and introduce the residue ring. Those comments explain the derivation; they do not claim the conceptual arrays are allocated. All accepted source bytes and meaningful comments remain unchanged.

Accepted #11329131 (Go 1.14 x64): **0.031 s / 800 KB**. Archived comparison: `2018_dp_prefix_sums.go` (Go 1.14 x64) — 0.031 s / 2688 KB (#11303351).

## Language notes

- Python's `%` already gives a nonnegative remainder; C++, Go and Java
  add the modulus before taking the remainder again, and Rust uses
  `rem_euclid`.

Maintain the two prefix-sum windows and keep only the DP entries that can expire, in circular buffers. Accepted submission 11292624 took 0.015 s and used 388 KB. The simple version took 0.015 s and used 1368 KB.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2018_dp_prefix_sums.cpp](2018_dp_prefix_sums.cpp) | G++ 13.2 x64 | dp, prefix_sums | O(n) | AC | 0.015 s | 1368 KB | 11303350 |
| [2018_dp_prefix_sums.go](2018_dp_prefix_sums.go) | Go 1.14 x64 | dp, prefix_sums | O(n) | AC | 0.031 s | 2688 KB | 11303351 |
| [2018_dp_prefix_sums.java](2018_dp_prefix_sums.java) | Java 1.8 | dp, prefix_sums | O(n) | AC | 0.125 s | 3140 KB | 11303352 |
| [2018_dp_prefix_sums.py](2018_dp_prefix_sums.py) | Python 3.12 x64 | dp, prefix_sums | O(n) | AC | 0.156 s | 8624 KB | 11303354 |
| [2018_dp_prefix_sums.rs](2018_dp_prefix_sums.rs) | Rust 1.75 x64 | dp, prefix_sums | O(n) | AC | 0.015 s | 1648 KB | 11303355 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2018_dp_prefix_sums_optimized.java](2018_dp_prefix_sums_optimized.java) | Java 1.8 | dp, prefix_sums | O(n) | AC | 0.093 s | 408 KB | 11303659 |
| [2018_dp_prefix_sums_optimized.cpp](2018_dp_prefix_sums_optimized.cpp) | G++ 13.2 x64 | dp, prefix_sums | O(n) | AC | 0.015 s | 388 KB | 11292624 |
| [2018_dp_prefix_sums_optimized.py](2018_dp_prefix_sums_optimized.py) | Python 3.12 x64 | dp, prefix_sums | O(n) | AC | 0.093 s | 536 KB | 11326671 |
| [2018_parsing_optimized.go](2018_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(min(n,a+b)) space | AC | 0.031 s | 800 KB | 11329131 |
