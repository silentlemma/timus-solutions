# 2062. Accumulate radiation at divisors

[Timus 2062](https://acm.timus.ru/problem.aspx?space=1&num=2062) · difficulty 296 · fenwick

Original problem by Alexey Danilyuk, prepared by Nikita Sivukhin, from the Ural Regional Team Programming Contest 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A chain has n particles with initial charges a[i]. Directing power d at
particle k adds d to every particle whose number is a multiple of k. An
operation `2 l r d` directs power d at every particle from l to r, each
separately, so a particle reached from several of them gets several
additions; an operation `1 i` asks for the current charge of particle i.
The limits are 3 seconds and 128 MB.

## Input

All fields are integers. Line one gives n, line two the n charges a[i] and line three q. Each of the next q lines gives one operation. 1 ≤ n, q ≤ 300 000, 0 ≤ a[i], d ≤ 10⁶, 1 ≤ i ≤ n, 1 ≤ l ≤ r ≤ n.

## Output

The answers to the queries, one per line.

## Checking

Outputs are compared token by token.

## Examples

Each input block below is followed by its output.

```
4
0 3 5 7
6
2 1 2 4
1 4
1 3
2 2 4 3
1 4
1 1
```

```
15
9
21
4
```

```
9
0 1 2 3 4 5 6 7 8
7
1 9
2 3 9 2
1 9
2 1 3 1
1 9
2 1 9 0
1 9
```

```
8
12
14
14
```

In the first example, the initial [1,2] update adds eight to particle four and four to particle three, giving 15 and 9. Updating [2,4] next adds six more to particle four through sources two and four, giving 21. Particle one has received only four from source one.

In the second example, particle nine starts at eight. Sources three and nine add two each, giving 12; the later [1,3] update adds one through each of sources one and three, giving 14. The zero-power update leaves the repeated answer unchanged. Source three is the square root of nine and is counted once.

## Solution

### Separate directed power from physical charge

Let `v[k]` be the accumulated power directed at source `k`, initially
zero. An update adds `d` to `v[l..r]`. A source reaches particle `i`
exactly when its index divides `i`. Therefore its physical charge is
`a[i]+sum(v[k] : k divides i)`. This follows for one irradiation from
the rule, and addition preserves it after every operation. Different
divisors are different sources, so their contributions must all be
included; overlapping waves do not cancel or merge.

### Range additions with a Fenwick tree

Maintain the difference sequence of `v` in a Fenwick tree. Adding `d` to
the inclusive interval needs a point addition at `l` and a point
subtraction at `r+1` when that index exists. The prefix sum through `k`
is exactly `v[k]`: the two boundary deltas telescope, contributing `d`
precisely inside the interval. A prefix query partitions the prefix into disjoint blocks. A point update visits all nested blocks containing the index. Both take `O(log n)` operations each.
A measurement sums these prefix queries over the divisors of its index,
then adds its own unchanged initial charge. Thus every reported value
equals the physical charge invariant.

### Enumerate divisor pairs with compact CSR storage

Every divisor belongs to the pair `(d,i/d)` with its smaller member
satisfying `d²≤i`. Precompute only those smaller members: for each `d`
with `d²≤n`, visit `d²,d²+d,…≤n`. These are exactly the multiples having
`d` as a small divisor. A counting pass builds one count per particle;
prefix sums produce offsets into one flat array; a second pass fills
those slices. For particle `i`, visit its slice, query both members of
each pair, and query only once when they are equal. The pair with
minimum member `d` is unique, so every positive divisor is included
exactly once, including one and `i`. Perfect squares need the explicit
equality check.

The flat small-divisor values fit 16 bits because
`d≤floor(sqrt(300000))=547`. Signed Java shorts also suffice. The number
of entries is at most `n·547=164100000<2³¹`, so offsets fit signed 32
bits; actual allocation uses the counted size. More precisely, the
number of entries is `S=sum(floor(n/d)−d+1,1≤d≤floor(sqrt(n)))`, bounded
by a harmonic sum `O(n log n)`. Both sieve passes and the offsets use
this bound, with no list of boxed integers per particle.

Do not sum initial charges over divisors. Update the directed powers,
not only the measured particles. The right endpoint is inclusive, so the
negative delta belongs at `r+1`; when `r=n` it lies outside the tree and
is omitted. Start indices at one, since a Fenwick update at zero never
advances. Do not double-count a square root, truncate a large answer to
32 bits, omit source one, or print an extra answer for an update.
Repeated measurements and zero-power updates remain valid.

## Optimized solutions

C++ and PyPy sieve the smallest prime factor of each composite. For each distinct prime p in the query index, multiply the previously formed divisors by p, p² and so on through its full exponent. Unique factorization produces each divisor exactly once, including 1. Sieve time is O(n log log n), storage O(n), and a query costs O(τ(i) log n). C++ keeps the last divisor list and answer. A nonzero update invalidates the answer. PyPy instead tags answers by update epoch.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Go** — less time, less memory.
- **Python** — less time, less memory.
- **Rust** — less time, less memory.

## Language notes

Basic Go and Rust keep I input bytes in addition to the divisor table, adding O(I) space. They copy their machine-word offsets to fill the slices forwards. Both optimized programs read through bounded buffers and use 32-bit offsets. Go fills slices backwards with the offsets themselves as cursors. Rust still copies its offsets. Java uses its basic implementation. The Fenwick tree and answers require 64 bits. Even q updates affecting all n sources contribute at most 9·10¹⁶ in total to a particle.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2062_fenwick.cpp](2062_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(n log n + q tau_max log n) | AC | 0.437 s | 10720 KB | 11294050 |
| [2062_fenwick.go](2062_fenwick.go) | Go 1.14 x64 | fenwick | O(n log n + q tau_max log n) | AC | 0.843 s | 42280 KB | 11294053 |
| [2062_fenwick.java](2062_fenwick.java) | Java 1.8 | fenwick | O(n log n + q tau_max log n) | AC | 0.75 s | 14896 KB | 11328340 |
| [2062_fenwick.py](2062_fenwick.py) | PyPy 3.10 x64 | fenwick | O(n log n + q tau_max log n) | AC | 1.875 s | 38992 KB | 11294055 |
| [2062_fenwick.rs](2062_fenwick.rs) | Rust 1.75 x64 | fenwick | O(n log n + q tau_max log n) | AC | 0.406 s | 27256 KB | 11294065 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2062_fenwick_optimized.cpp](2062_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(n log log n + q tau_max log n) | AC | 0.250 s | 3856 KB | 11344018 |
| [2062_fenwick_optimized.go](2062_fenwick_optimized.go) | Go 1.14 x64 | fenwick | O(n log n + q tau_max log n) | AC | 0.812 s | 10192 KB | 11310366 |
| [2062_fenwick_optimized.py](2062_fenwick_optimized.py) | PyPy 3.10 x64 | fenwick | O(n log log n + q tau_max log n) | AC | 1.296 s | 16940 KB | 11344019 |
| [2062_fenwick_parsing_optimized.rs](2062_fenwick_parsing_optimized.rs) | Rust 1.75 x64 | fenwick, parsing | O(n log n + q tau_max log n) | AC | 0.39 s | 10716 KB | 11328996 |
