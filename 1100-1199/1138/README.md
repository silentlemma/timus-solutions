# 1138. Longest salary chain with integer percentage raises

[Timus 1138](https://acm.timus.ru/problem.aspx?space=1&num=1138) · difficulty 204 · dp

Original problem from the Central Russia regional quarterfinal, Rybinsk, October 17–18, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A programmer's first salary was exactly `s`, every next salary is a
positive integer larger than the previous one by a whole number of
percent, and the last salary is at most `n`, with `1 ≤ n, s ≤ 10000`. Find
the largest possible number of jobs, counting the first one.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Two space-separated integers n and s on one line.

## Output

Print the maximum number of jobs, or zero when s > n.

## Checking

The checker compares a single integer token, ignoring surrounding whitespace.

## Examples

### Example 1

Input:

```
18 3
```

Output:

```
5
```

## Solution

Let `jobs[a]` be the longest run starting at `s` and ending at salary `a`.
A raise to `b>a` is valid exactly when `100(b−a)` is divisible by `a`.
The four native teaching programs try every larger integer salary `b`,
updating `jobs[b] = max(jobs[b], jobs[a]+1)` for valid raises. Only `jobs[s]=1`
is initialized. Salaries strictly increase, so ascending processing is a
topological order: induction proves that every longest path is considered.
These versions use `O(n²)` time and `O(n)` memory.

The accepted teaching Python uses another direct enumeration: for each
reachable `a`, try every positive integer percentage `p` up to
`floor(100(n−a)/a)`. Accept it only when `a*p % 100 == 0`, then update salary
`a+a*p/100`. Each valid successor has exactly one such percentage, so the
same DP proof applies. This requires no gcd argument. Its worst-case bound
is `O(P n log n)` percentage checks, `P=100`, and `O(n)` memory; it is not the
quadratic pair scan. It was accepted under PyPy 3.10. The earlier Python
pair scan exceeded the time limit and is not published.

Return zero if `s>n`; count the first job if `s≤n`. Raises must be positive.
Skip unreachable salaries. Products are at most one million and job counts
at most 10000, so native 32-bit arithmetic suffices.

## Optimized solutions

Let P=100 and g=gcd(a,P). The test a | P(b−a) is equivalent to a | Pb. Cancelling g leaves the condition (a/g) | (b−a), since a/g and P/g are coprime. Visit b=a+a/g, a+2a/g, … through n. These are precisely the successors of a, so the same DP applies.

At most Pn/a updates leave salary a. Summing this harmonic bound and including Euclid's algorithm gives O(P n log n + n log P) time for fixed P. Java computes the P gcd values by residue once and reuses them because gcd(a,P)=gcd(a mod P,P). Space is O(n+P).

## Language notes

All five optimized versions have lower recorded times. C++, Go, Java and Python also use less measured memory. Rust uses slightly more. The Python comparison includes a change from PyPy to CPython, so it cannot isolate the effect of the algorithm.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1138_bruteforce_dp.cpp](1138_bruteforce_dp.cpp) | G++ 13.2 x64 | bruteforce, dp | O(n^2) time; O(n) space | AC | 0.125 s | 212 KB | 11341584 |
| [1138_bruteforce_dp.go](1138_bruteforce_dp.go) | Go 1.14 x64 | bruteforce, dp | O(n^2) time; O(n) space | AC | 0.546 s | 1140 KB | 11308263 |
| [1138_bruteforce_dp.java](1138_bruteforce_dp.java) | Java 1.8 | bruteforce, dp | O(n^2) time; O(n) space | AC | 0.296 s | 460 KB | 11308265 |
| [1138_bruteforce_dp.py](1138_bruteforce_dp.py) | PyPy 3.10 x64 | bruteforce, dp | O(P n log n) time; O(n) space, P=100 | AC | 0.140 s | 1988 KB | 11309354 |
| [1138_bruteforce_dp.rs](1138_bruteforce_dp.rs) | Rust 1.75 x64 | bruteforce, dp | O(n^2) time; O(n) space | AC | 0.234 s | 236 KB | 11308269 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1138_dp_optimized.cpp](1138_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(P n log n + n log P) time; O(n+P) space, P=100 | AC | 0.015 s | 208 KB | 11341599 |
| [1138_dp_optimized.go](1138_dp_optimized.go) | Go 1.14 x64 | dp | O(P n log n + n log P) time; O(n+P) space, P=100 | AC | 0.031 s | 1120 KB | 11341601 |
| [1138_dp_optimized.java](1138_dp_optimized.java) | Java 1.8 | dp | O(P n log n + n log P) time; O(n+P) space, P=100 | AC | 0.093 s | 448 KB | 11308275 |
| [1138_dp_optimized.py](1138_dp_optimized.py) | Python 3.12 x64 | dp | O(P n log n + n log P) time; O(n+P) space, P=100 | AC | 0.093 s | 468 KB | 11341602 |
| [1138_dp_optimized.rs](1138_dp_optimized.rs) | Rust 1.75 x64 | dp | O(P n log n + n log P) time; O(n+P) space, P=100 | AC | 0.046 s | 252 KB | 11341604 |
