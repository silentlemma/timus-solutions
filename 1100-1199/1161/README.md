# 1161. The lightest result of merging creatures by twice the geometric mean

[Timus 1161](https://acm.timus.ru/problem.aspx?space=1&num=1161) · difficulty 93 · greedy

Original problem by Nick Durov, from the Northern Subregion of the ACM ICPC Northeastern European Regional Contest 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`1 ≤ N ≤ 100` creatures have integer weights from 1 to 10000. Two of them
can merge into one of weight `2·√(m₁·m₂)`, and merging goes on until one
is left. Find the smallest possible final weight, with two digits after
the point.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains integer N, 1<=N<=100. Each of the next N lines
contains one integer weight in 1..10000.

## Output

The smallest final weight.

## Checking

The local checker requires one decimal number with exactly two fractional digits and an absolute difference from the reference of at most 0.005. It does not scale the tolerance by the answer magnitude; nonfinite values, extra tokens and other formats are rejected.

## Examples

### Example 1

Input:

```
2
9
16
```

Output:

```
24.00
```

### Example 2

Input:

```
3
81
25
9
```

Output:

```
56.92
```

## Solution

Merge the two heaviest first, then the result with the next heaviest.
For a fixed binary merge tree, a leaf at depth d contributes its weight
to the power 2^-d; all other factors depend only on the tree shape.
Choose sibling leaves at maximum depth in an optimal tree. Exchanging
the two largest weights into those positions cannot increase the result:
a larger weight receives a no-larger exponent. Contract that pair.
The remaining tree must be optimal for the reduced instance, since its
value is strictly increasing in the contracted weight. If a>=b are the
two largest weights, their merge 2*sqrt(a*b)>=2*b is at least every
remaining weight. Repeating the argument therefore keeps merging this
result with the next largest original weight, yielding the descending
fold. Sorting and one pass take O(N log N).

The simple programs retain N weights: O(N) storage. Python also
keeps parsed tokens and sorting copies; Rust keeps I input bytes
and stable-sort workspace. Their total space is O(N+I), with O(N)
sorting workspace included; the other native bases need O(N) words.
The scalar fold itself uses O(1) extra space. Optimized C++ reserves
100 integers independently of N and adds a logarithmic sort stack.
Both Java files use primitive Arrays.sort(int[]) in Java 8: typical
O(N log N), conservative O(N²) worst case; the table states that
worst case. All other sorts here have O(N log N) worst-case time.

Pitfalls:

- with one creature, its weight is the answer;
- the order matters: merging the lightest first can give a heavier result;
- the weight never exceeds 40000, well within double precision.

The answers were compared with trying every order of merges on 150
random colonies of up to seven creatures.

## Optimized solutions

The optimized C++ solution keeps the at most 100 weights in a fixed
array instead of a `vector`, so it needs no heap allocation. The sorting and the rounding are the same.

The optimized Java solution reads the input in 4 KB blocks and parses
the numbers by hand instead of using `Scanner`, and rounds without
`BigDecimal`. A `double` is exactly an integer mantissa below `2^53`
divided by `2^shift`. Each merge gives at most `2·√(x·10000)`, so the
real total stays below 40000, while binary64 may round it to 40000. The
shift remains from 37 to 52; 100 times the
mantissa is below `100·2^53` and still fits in a `long`. So 100 times
the total is an exact fraction of two `long` values, and the code rounds
it half to even, as `printf` does.

optimized Rust implementation. Keep the descending-weight greedy order and the f64 fold total=2*sqrt(total*weight). An unstable in-place sort avoids the stable-sort temporary buffer; printf emits two fractional digits without Rust formatting. The weight vector still needs O(N) storage, and time remains O(N log N). The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md), with
no separate first-place or 30% improvement admission rule. Exclude
rival times below 0.015 s; floor only our time for comparison.
Below 1024 KB only time matters; otherwise compare both metrics.
Ordinary ranks or the exact-version small-cohort override apply.

Rust has no eligible rivals even after considering all versions.
Its numerical result is unknown, not a measured failure. The saved
model-assisted review with manual adjudication applies separately
to the simple Rust source; it is not an independent proof of every
source or a numerical ranking for the optimized variant.

The source-bound cache confirms both C++ sources, Python and
optimized Java by ordinary time ranks; Go passes the one-rival
comparison in both metrics. Simple Java remains a teaching version
without an optimization marker despite missing its target. Paired
Rust measurements above remain historical observations, not an
alternate admission criterion.

## Solutions

The earlier qualitative approval of basic Rust implementation has been individually revalidated against optimized C++ implementation under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1161_greedy.cpp](1161_greedy.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.015 s | 216 KB | 11281794 |
| [1161_greedy.go](1161_greedy.go) | Go 1.14 x64 | greedy | O(N log N) | AC | 0.031 s | 1096 KB | 11281809 |
| [1161_greedy.java](1161_greedy.java) | Java 1.8 | greedy | O(N²) worst case | AC | 0.140 s | 1912 KB | 11281833 |
| [1161_greedy.py](1161_greedy.py) | Python 3.12 x64 | greedy | O(N log N) | AC | 0.078 s | 364 KB | 11281821 |
| [1161_greedy.rs](1161_greedy.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.015 s | 248 KB | 11281889 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1161_greedy_optimized.cpp](1161_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.015 s | 136 KB | 11303573 |
| [1161_greedy_optimized.java](1161_greedy_optimized.java) | Java 1.8 | greedy | O(N²) worst case | AC | 0.093 s | 448 KB | 11335994 |
| [1161_greedy_optimized.rs](1161_greedy_optimized.rs) \* | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.046 s | 104 KB | 11325086 |

\* The existing optimized Rust marker concerns an unknown numerical
target. With 104 KB only time would be compared if eligible rivals
were available. Shared policy does not automatically change a
marker for an unknown result or a saved review of the simple source.
