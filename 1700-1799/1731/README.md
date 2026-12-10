# 1731. Dill

[Timus 1731](https://acm.timus.ru/problem.aspx?space=1&num=1731) · difficulty 106 · constructive

Original problem by Eugene Kurpilyansky (prepared by Sofia Tekhazheva), from the Ural Regional Team Programming Contest 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 0.5 seconds. Memory limit: 64 MB.

Choose the masses of n boxes of the first kind of dill and m boxes of
the second kind, all distinct positive integers up to 10⁹, such that
there is no way to give two neighbours one box of each kind with equal
total weights.

## Input

One line contains the two space-separated integers n and m (2 ≤ n, m ≤ 50).

## Output

The n masses of the first kind on one line and the m masses of the
second kind on the next. Any fitting masses are accepted.

## Checking

The repository uses a semantic checker and accepts any output satisfying these conditions. The repository checker requires exactly two lines with n and m integer masses. All n+m masses must be distinct and in [1,10^9], and all n*m pair sums must be distinct. A construction always exists, so a failure message is not accepted.

Outer whitespace and blank lines are stripped before checking the two rows; internal extra rows or missing/extra values fail. The checker recomputes feasibility from the input and does not read the expected-output file. Alternative valid constructions and row permutations are allowed.

## Examples

### Example 1

Input:

```
3 4
```

Output:

```
1 2 3
4 7 10 13
```

## Solution

Two gifts a + b and a′ + b′ share no box, and since all masses differ,
two sums with a common box differ anyway. So the condition is that all
the n·m sums a_i + b_j are distinct.

Take a_i = i for i = 1..n and b_j = (j + 1)·n + 1 for j = 0..m − 1.
Then a_i + b_j = (j + 1)·n + 1 + i, and since i runs over 1..n, the sum
tells both i and j, the way a number tells its last digit and the rest
in base n. All masses are distinct, and the largest is below 3000.
`O(n + m)`.

The masses are at most n·m+1≤2501, so decimal conversions have bounded width. All implementations take O(n+m) time, which is optimal for writing n+m values.

Storage facts for the retained implementations, including input and output: Go/Rust/Python (basic): `O(I+n+m)`; Java (all retained): `O(I+n+m)`; C++ (all retained): `O(1)`; Rust (separate retained alternative): `O(1)`. Here I denotes input bytes; N/n is the item count, D the digit or distinct-name count as defined above, L the relevant text/line length and B fixed I/O storage or a longest-token buffer. Bounded canonical fields can make these input terms constant. The mathematical algorithm and the time bounds in the solution tables are unchanged.

For our example, the construction prints 1 2 3 and 4 7 10 13. The gift sums occupy four disjoint intervals: 5..7, 8..10, 11..13 and 14..16.

Pitfalls:

- the answer always exists, so "It is a lie!" is never printed;
- the second kind must not repeat masses of the first, which is why
  it starts above n.

The checker verifies the counts, the range, the distinctness and that
all sums differ.

## Optimized solutions

The optimized C++ solution reads n and m with `scanf` instead of
`std::cin`, so the program does not pull in `iostream` at all; the
masses are printed the same way: optimized C++ implementation.

Optimized Java reads n and m digit by digit directly from System.in instead of constructing a Scanner. It keeps the same construction and output assembly; no separate measurement of Scanner setup is claimed.

### Measured gains

- optimized C++ implementation: time reduction +0.00%; memory
  reduction +67.02%; base: basic C++ implementation.

- optimized Java implementation: time reduction +45.61%; memory
  reduction +76.20%; base: basic Java implementation.

optimized Rust implementation. Keep masses 1..n for the first kind and j*n+1 for j=1..m for the second. The first group is below the second, and the sums for successive second masses occupy disjoint n-value intervals, so every gift sum is unique. n,m<=50 keep every mass at most 2501. Emit the two required lines in O(n+m) bounded-width numeric operations. Print each mass as it is generated, without the two Vec<String> collections and joined lines. Auxiliary state O(1). The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

Compared with basic Rust implementation: time 0.046 s → 0.031 s; memory 220 KB → 56 KB.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Go implementation. Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a reused output buffer. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

The Go source still retains both []string collections and joined rows; reusing its byte output buffer does not make it constant-space streaming.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md) for every family: top 10 OR top 15% for the applicable metrics; our memory below 1024 KB means time alone. With 1–10 rivals on the exact compiler, the sparse reference rule replaces ordinary ranks. Rival times below 0.015 s are excluded, not rounded up. A one-tick time allowance is combined with the relative limit by taking the larger limit. No first-place-only or 30%-improvement admission rule applies. A meaningful qualifying base needs no duplicate source.

The readable basic implementations already provide source-verified qualifying coverage for Python; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1731_constructive.cpp](1731_constructive.cpp) | G++ 13.2 x64 | constructive | O(n + m) | AC | 0.015 s | 376 KB | 11304041 |
| [1731_constructive.go](1731_constructive.go) | Go 1.14 x64 | constructive | O(n + m) | AC | 0.046 s | 1104 KB | 11289416 |
| [1731_constructive.java](1731_constructive.java) | Java 1.8 | constructive | O(n + m) | AC | 0.171 s | 1580 KB | 11289419 |
| [1731_constructive.py](1731_constructive.py) | Python 3.12 x64 | constructive | O(n + m) | AC | 0.093 s | 416 KB | 11289417 |
| [1731_constructive.rs](1731_constructive.rs) | Rust 1.75 x64 | constructive | O(n + m) | AC | 0.046 s | 220 KB | 11304042 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1731_constructive_optimized.cpp](1731_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(n + m) | AC | 0.015 s | 124 KB | 11304262 |
| [1731_constructive_optimized.java](1731_constructive_optimized.java) | Java 1.8 | constructive | O(n + m) | AC | 0.093 s | 376 KB | 11304040 |
| [1731_constructive_optimized.rs](1731_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n+m) | AC | 0.031 s | 56 KB | 11325108 |
| [1731_constructive_optimized.go](1731_constructive_optimized.go) | Go 1.14 x64 | constructive | O(n + m) | AC | 0.031 s | 972 KB | 11328592 |
