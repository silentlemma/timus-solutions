# 1692. Flags for Provinces

[Timus 1692](https://acm.timus.ru/problem.aspx?space=1&num=1692) · difficulty 380 · constructive

Original problem by Igor Chevdar, from the Ural SU Contest at the Petrozavodsk Winter Training Camp, February 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Design as many flags as possible using n colors so that every two flags
share a color but no color appears on three or more flags.

Time limit: 1 second. Memory limit: 64 MB.

## Input

n (3 ≤ n ≤ 1000).

## Output

The number of flags k, then each flag as its number of colors followed
by the colors. Any valid design is accepted.

Colors are numbered 1 through n. Print maximum k on the first line; each of the following k lines contains a positive color count and that many distinct color numbers separated by spaces. Unused colors are allowed.

## Checking

The manifest uses `judging: checker`. The checker takes the required k from the first token of the supplied expected output; it does not derive optimality or run an independent Accepted program. It then parses integer tokens, requires exactly k nonempty flags with distinct colors in 1..n, rejects extra output, checks that no color occurs on more than two flags and every pair intersects. It does not require the reference’s particular flags or line layout. A wrong expected count can therefore admit a valid but suboptimal design; separate local checks compute maximum k independently. The displayed example is our own; the former one remains test 09.

## Examples

### Example 1

Input:

```
8
```

Output:

```
4
3 1 2 3
3 1 4 5
3 2 4 6
3 3 5 6
```

## Solution

Each of the k(k − 1)/2 pairs of flags needs a common color. A color on
at most two flags is common to at most one pair, so different pairs use
different colors and k(k − 1)/2 ≤ n.

That bound is reached: number the pairs of flags and give each pair its
own color, put on just those two flags. Every flag then carries k − 1
colors, every two flags share their pair's color, and no color is on
more than two flags. Take the largest k with k(k − 1)/2 ≤ n; spare
colors stay unused. `O(n)` output.

Auxiliary space: simple versions store all k(k−1) color entries across k per-flag lists, O(k²) integer entries. C++/Go/Rust use integer vectors/slices; Java/Python keep boxed integers and list references. Java, Python and Rust additionally assemble the output of B characters, so O(k²+B) storage; C++/Go print through fixed I/O buffers. Rust also retains its short input string. The pair loops use O(k²) arithmetic, with O(B) decimal output work; k≤45, every color ID≤990 and B≤8058, so bounded-width O(k²)=O(n) is valid here.

The Go alternative computes each pair’s color on demand and streams through a fixed 1024-byte output buffer, with 16 input bytes and 16 scratch digits: O(1) algorithmic storage. Rust also omits the flag lists, but retains the entire encoded answer in a fixed 12000-byte array plus 64 input bytes and 4 scratch digits; it does not stream the output. A conservative bound is 3 header bytes plus 45 lines of at most 179 bytes, or 8058<12000. Fixed capacities are reserved even for n=3 and follow the stated maximum. Both alternatives use O(k²) arithmetic plus output formatting.

Pitfalls:

- leftover colors need not be used (test 04);
- the example's design is one of many, so a checker validates the
  flags instead of comparing text.

Independent local checks compute optimum k with integer square root and validate actual outputs across every n from 3 through 1000. The checker itself trusts the supplied expected count.

## Optimized solutions

Go and Rust generate each flag directly from the indices of the other flags. For a zero-based pair a < b among k flags, the colour is a(2 k−a−1)/2 + b−a. The first term counts earlier pairs and the second locates this pair. Thus the same colour appears on exactly the two flags without storing a matrix of pair colours. Both versions use fixed byte buffers for input and output, without scanner or string conversion.

## Language notes

The common [rating criteria](../../RATING_CRITERIA.md) govern coverage. Simple C++ passes time-only rank 1/32; Java uses both metrics and passes ordinary top ten (time 9/18, memory 7/18). CPython has nine exact-version rivals: third #10590607 (0.078 s /824 KB), effective time limit 0.093 s; our 0.078 s /464 KB passes time alone, not the ordinary ranking alternative. Their simple files suffice without duplicate optimized copies. Both Java/Python teaching-row asterisks are removed because these exact versions qualify.

Rust has no eligible current-version rival but two older same-family rivals after compiler fallback; both base 0.046 s /264 KB and alternative 0.031 s /180 KB pass ordinary time rank 3/3. Go has no eligible rival even after fallback, so numeric status is unknown. A source-bound qualitative approval for its exact optimized version against Accepted C++ is recorded privately and revalidated for the current description. Retain its existing asterisk with the unknown-rating explanation below; do not invent a numerical rank or measured failure. Simple Go remains for correctness/clarity. All Accepted IDs and paired time/memory measurements are preserved.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1692_constructive.cpp](1692_constructive.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.015 s | 208 KB | 11328290 |
| [1692_constructive.go](1692_constructive.go) | Go 1.14 x64 | constructive | O(n) | AC | 0.046 s | 1152 KB | 11288949 |
| [1692_constructive.java](1692_constructive.java) | Java 1.8 | constructive | O(n) | AC | 0.125 s | 1796 KB | 11288952 |
| [1692_constructive.py](1692_constructive.py) | Python 3.12 x64 | constructive | O(n) | AC | 0.078 s | 464 KB | 11288950 |
| [1692_constructive.rs](1692_constructive.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.046 s | 264 KB | 11288953 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1692_constructive_optimized.go](1692_constructive_optimized.go) \* | Go 1.14 x64 | constructive | O(n) | AC | 0.031 s | 780 KB | 11311145 |
| [1692_constructive_optimized.rs](1692_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.031 s | 180 KB | 11311155 |

\* Accepted. Go has no eligible rival: numerical rating is unknown. A qualitative source-bound approval is recorded privately; retaining this marker does not assert a measured failure.
