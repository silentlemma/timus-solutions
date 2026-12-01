# 1995. Minimum total weight with a prescribed selection count

[Timus 1995](https://acm.timus.ru/problem.aspx?space=1&num=1995) · difficulty 615 · greedy, constructive

Original problem by Denis Dublennykh, prepared by Oleg Dolgorukov.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Choose a sequence of `n` positive integer weights. Its first item is
always discarded. At each later zero-based position `i`, count how many
of the `i` previous weights are strictly smaller than the current one.
Keep the item exactly when this count is at least `p` percent of `i`.
All previous items count, including discarded ones and the first item;
equal weights are not smaller.

Find the minimum total weight for which exactly `k` items are kept, and
output any sequence achieving that minimum. Bounds: `1≤k<n≤100000`,
`1≤p≤100`. A feasible sequence is guaranteed. Time limit: 1 second;
memory limit: 64 MB.

## Input

The first line contains `n k`; the second contains `p`.

## Output

The minimum total on the first line. On the second, `n` positive integer
weights in their processing order. Any optimum is accepted.

## Checking

A checker verifies the count and the sum of the weights, compares the
total with the optimum and simulates every decision; any optimal
sequence is accepted.

## Examples

Input:

```
3 1
50
```

Output:

```
4
1 2 1
```

Here weight 2 is kept and the last 1 is discarded. The implementation
may instead output `1 1 2`, also with total 4 and one kept item. No
total below `n+k=4` is possible: every item weighs at least 1 and every
kept item at least 2.

## Solution

### Construction

Let `D=n−k`. Start with `D` ones, all discarded, and then produce `k`
kept items. Their weights will be nondecreasing. For each zero-based
position `i=D..n−1`, the required number of smaller previous weights is
`q=ceil(p·i/100)`. In a sorted prefix, the smallest feasible new integer
weight is one more than its `q`-th element. Therefore:

`a[i]=a[(p·i−1)//100]+1`, with `a[0..D−1]=1`.

The index is `q−1`; it lies in `0..i−1` because `i≥1` and `1≤p≤100`. It
never decreases as `i` increases. Inductively the prefix stays sorted,
and its first `q` elements are strictly below the new weight. Thus
exactly the last `k` items are kept.

### Why the total is minimum

First, in any feasible sequence, replace every discarded weight by 1.
They remain discarded, and lowering those weights cannot decrease the
smaller-count of an unchanged kept item. The total does not increase.

Next exchange adjacent items consisting of a kept weight `x≥2` followed
by a discarded 1. If the old kept position had `i` previous items and
`L` lighter ones, then `100L≥pi`. After the swap it has `i+1` previous
items and `L+1` lighter ones. Its condition still holds since `100≥p`.
The 1 stays discarded, and later prefix multisets are unchanged.
Repeating the exchange moves all discarded ones to the front. Hence some
optimum has precisely the form used by the construction.

Finally compare the greedy sequence `a` with any feasible tail `b` after
those `D` ones. Suppose all earlier `a` values are at most the
corresponding `b` values. Their `q`-th order statistic cannot be larger.
Eligibility of `b[i]` requires that its prefix's `q`-th element is at
most `b[i]−1`; the greedy value, that element plus one in its own
prefix, is therefore at most `b[i]`. Induction proves coordinatewise
dominance and hence minimum sum, without assuming that an arbitrary
competing tail is sorted.

## Language notes

There is one direct lookup per item: `O(n)` arithmetic operations and
`O(n)` storage, plus output text. Each weight is at most `i+1≤n`. The
sum can reach `n(n+1)/2=5000050000`, for `n=100000`, `k=n−1`, `p=100`;
use 64-bit totals. The product `p·i` fits 32 bits. Python integers
handle the sum directly; C++, Go, Java and Rust use wide accumulators.

Do not include the current item in the percentage denominator, count
only previously kept items, treat equal weights as smaller, or replace
the non-strict percentage inequality by a strict one. Counting smaller
weights needs a tree only in the checker; the construction itself is
linear. The exchanges above prove a normal form; the
implementation does not perform the exchanges.

## Optimized solutions

The four optimized files generate plateaus instead of storing the n weights. Put D=n−k. Weight 1 occupies [0,D). Suppose weight w occupies [s,e). In the simple recurrence the lookup index is floor((p·i−1)/100). It remains below e exactly when p·i≤100e, or i≤floor(100e/p). Therefore the next plateau, of weight w+1, starts at e and has exclusive endpoint min(n,floor(100e/p)+1). At its first position the index is already at least s by the preceding endpoint formula (or s=0 for the initial ones), so it refers to the just-completed plateau. This proves the endpoint rule inductively. Since p≤100, each endpoint increases by at least one.

Except for Python’s special branch below, the files enumerate the plateaus twice: first add (end−start)·weight to the wide total, then regenerate and emit their elements. If there are r plateaus, numerical construction costs O(r); writing n integers is still required. With B output characters, total time is O(n+B), which is O(n) under the stated bounded decimal widths. The simple Java, Rust and Python files build whole output text in addition to their O(n) weight arrays; simple C++ and Go stream output from the stored array.

For p=100 every later plateau has length one: D ones are followed by 2,3,…,k+1, and the total is n+k(k+1)/2. Python uses that closed form and writes the tail in groups of at most 1024 numbers. However, its initial "1 "·D string is still Θ(D) temporary text. For p<100 Python builds an entire plateau as text before writing it; this may require space proportional to that plateau’s rendered length, even though no weight array is stored. It is therefore not a constant-output-space implementation.

Go, Rust and Java stream repeated weights through bounded output buffers. Go reuses a 24-byte digit buffer, Rust uses six digit bytes, and Java creates a number String/byte array per plateau, not a complete-answer StringBuilder. Their live digit storage is O(log n) in general and bounded here; output buffering does not grow with n. Rust still retains I input bytes as a String, whereas Go and Java read through streams. Python reads all input too; a safe auxiliary-space bound is O(I+M), where M is the largest temporary plateau text, or the p=100 prefix/tail-batch text. With the stated widths M=O(n), and the initial prefix can reach Θ(n). These are storage/operation bounds, not new measurements or a claim that one code change explains an entire paired timing difference.

Python 3.12 x64, submission 11318477. Time 0.109 → 0.078 s, memory 11060 → 912 KB.

Rust 1.75 x64, submission 11318480. Time 0.031 → 0.015 s, memory 2212 → 228 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11322391 · Go 1.14 x64 №11322479 · Java 1.8 №11322434 · Python 3.12 x64 №11322485 · Rust 1.75 x64 №11322491.

Go 1.14 x64, submission 11322456. Time 0.015 → 0.031 s, memory 2716 → 1072 KB.

Java 1.8, submission 11322474. Time 0.109 → 0.093 s, memory 6036 → 5024 KB.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1995_greedy_constructive.cpp](1995_greedy_constructive.cpp) | G++ 13.2 x64 | greedy, constructive | O(n) | AC | 0.015 s | 800 KB | 11322391 |
| [1995_greedy_constructive.go](1995_greedy_constructive.go) | Go 1.14 x64 | greedy, constructive | O(n) | AC | 0.015 s | 2716 KB | 11322479 |
| [1995_greedy_constructive.java](1995_greedy_constructive.java) | Java 1.8 | greedy, constructive | O(n) | AC | 0.109 s | 6036 KB | 11322434 |
| [1995_greedy_constructive.py](1995_greedy_constructive.py) | Python 3.12 x64 | greedy, constructive | O(n) | AC | 0.109 s | 11060 KB | 11322485 |
| [1995_greedy_constructive.rs](1995_greedy_constructive.rs) | Rust 1.75 x64 | greedy, constructive | O(n) | AC | 0.031 s | 2212 KB | 11322491 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1995_greedy_constructive_optimized.py](1995_greedy_constructive_optimized.py) | Python 3.12 x64 | greedy, constructive | O(n) | AC | 0.078 s | 912 KB | 11318477 |
| [1995_greedy_constructive_optimized.rs](1995_greedy_constructive_optimized.rs) \* | Rust 1.75 x64 | greedy, constructive | O(n) | AC | 0.015 s | 228 KB | 11318480 |
| [1995_greedy_constructive_optimized.go](1995_greedy_constructive_optimized.go) | Go 1.14 x64 | greedy, constructive | O(n) | AC | 0.031 s | 1072 KB | 11322456 |
| [1995_greedy_constructive_optimized.java](1995_greedy_constructive_optimized.java) | Java 1.8 | greedy, constructive | O(n) | AC | 0.093 s | 5024 KB | 11322474 |

\* The marked versions have room to improve in the ratings.
