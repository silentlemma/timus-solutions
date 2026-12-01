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

n and m (2 ≤ n, m ≤ 50).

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

The masses are at most n·m+1≤2501, so decimal conversions have bounded width. All implementations take O(n+m) time, which is optimal for writing n+m values. Both C++ versions stream the answer with O(1) auxiliary state. Go and simple Rust retain two collections of numeric strings and joined lines; both Java versions build a StringBuilder, and both Python versions join each row: peak output storage O(n+m). If I denotes physical input bytes, simple Rust and optimized Go/Python also retain O(I) input; the simple Python line reader also has O(I) peak input storage. These versions therefore have O(I+n+m) total auxiliary storage, not constant. Optimized Rust streams through C getchar/putchar with a fixed 20-byte digit scratch array and O(1) state. Library startup/buffers are separate from these algorithmic bounds.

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
masses are printed the same way: [1731_constructive_optimized.cpp](1731_constructive_optimized.cpp).

The optimized Java solution reads n and m digit by digit straight from
`System.in` instead of creating a `Scanner`, whose setup costs more than
the rest of the program; the output is built the same way:
[1731_constructive_optimized.java](1731_constructive_optimized.java).

### Measured gains

The following are historical paired Accepted measurements, not a separate admission rule or proof that every variant is reliably faster. All simple sources remain. Go changes from 0.046 s/1104 KB (#11289416) to 0.031 s/972 KB (#11328592): displayed time −32.61%, memory −11.96%. The one-tick time difference alone does not establish repeatable acceleration; it does not contradict the arithmetic percentage. Rust also differs by one tick. The Python pair uses different interpreters (CPython 3.12 versus PyPy 3.10), so its 416→208 KB decrease and 0.093→0.125 s increase cannot isolate the effect of os._exit. C++ has equal time and 67.02% lower memory; Java has the paired 45.61% time/76.20% memory changes below. Current ranking is evaluated independently under the shared criteria.

- `1731_constructive_optimized.cpp`: time reduction +0.00%; memory
  reduction +67.02%; base: `1731_constructive.cpp`.

- `1731_constructive_optimized.java`: time reduction +45.61%; memory
  reduction +76.20%; base: `1731_constructive.java`.

`1731_constructive_optimized.py`. Keep masses 1..n for the first kind and j*n+1 for j=1..m for the second. The first group is below the second, and the sums for successive second masses occupy disjoint n-value intervals, so every gift sum is unique. n,m<=50 keep every mass at most 2501. Emit the two required lines in O(n+m) bounded-width numeric operations. Construct and join each output line as before; the first line uses map(str,range(...)). The joined strings still require O(n+m) peak storage, rather than constant-space streaming. The standalone judge program explicitly flushes stdout before os._exit(0), skipping normal interpreter finalization. Its own Accepted measures the memory gain. The exit change alone does not improve asymptotic complexity, and its runtime benefit is not a portable guarantee. The simple version remains unchanged.

Compared with `1731_constructive.py`: time 0.093 s → 0.125 s; memory 416 KB → 208 KB.

`1731_constructive_optimized.rs`. Keep masses 1..n for the first kind and j*n+1 for j=1..m for the second. The first group is below the second, and the sums for successive second masses occupy disjoint n-value intervals, so every gift sum is unique. n,m<=50 keep every mass at most 2501. Emit the two required lines in O(n+m) bounded-width numeric operations. Print each mass as it is generated, without the two Vec<String> collections and joined lines. Auxiliary state O(1). The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

Compared with `1731_constructive.rs`: time 0.046 s → 0.031 s; memory 220 KB → 56 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1731_constructive_optimized.go`. Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a reused output buffer. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

The Go source still retains both []string collections and joined rows; reusing its byte output buffer does not make it constant-space streaming.

Accepted #11328592 (Go 1.14 x64): **0.031 s / 972 KB**. Archived comparison: `1731_constructive.go` (Go 1.14 x64) — 0.046 s / 1104 KB (#11289416).

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md) for every family: top 10 OR top 15% for the applicable metrics; our memory below 1024 KB means time alone. With 1–10 rivals on the exact compiler, the sparse reference rule replaces ordinary ranks. Rival times below 0.015 s are excluded, not rounded up. A one-tick time allowance is combined with the relative limit by taking the larger limit. No first-place-only or 30%-improvement admission rule applies. A meaningful qualifying base needs no duplicate source.

In the cached current-compiler cohorts, C++ has 109 rivals and both sources are time place 1/110 with memory below 1024 KB. Java has 85 rivals: the simple 0.171 s/1580 KB misses both targets (time 82/86, memory 42/86), while the distinct compact 0.093 s/376 KB passes on time alone at 2/86. CPython/PyPy has 39 current rivals: the simple CPython source passes time at 9/40; the compact PyPy source misses at 24/40 despite memory place 1/40, so its existing star stays. Do not use that memory rank to override the time-only policy.

Go has one exact Go 1.14 rival, #9161930 (0.031 s/1020 KB). Its effective limits are 0.046 s and 1173 KB. The base 0.046 s/1104 KB passes both; compact 0.031 s/972 KB uses time alone and passes. Rust has no current-compiler rivals, but one Rust 1.25 result is available after same-family fallback: both current sources qualify by ordinary time rank 2/2. Do not call this peerless or admit it solely for improvement. All Accepted IDs, paired measurements and source bytes remain unchanged; teaching versions and all distinct implementations are retained.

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
| [1731_constructive_optimized.py](1731_constructive_optimized.py) \* | PyPy 3.10 x64 | constructive | O(n+m) | AC | 0.125 s | 208 KB | 11325001 |
| [1731_constructive_optimized.rs](1731_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n+m) | AC | 0.031 s | 56 KB | 11325108 |
| [1731_constructive_optimized.go](1731_constructive_optimized.go) | Go 1.14 x64 | constructive | O(n + m) | AC | 0.031 s | 972 KB | 11328592 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
