# 1114. Placing up to A and B identical balls of two colours into N boxes

[Timus 1114](https://acm.timus.ru/problem.aspx?space=1&num=1114) · difficulty 194 · combinatorics, math

Original problem from the first selection contest for the Bulgarian IOI team.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `N` boxes in a row (`1 ≤ N ≤ 20`), `A` identical red balls and
`B` identical blue balls (`0 ≤ A, B ≤ 15`). Any number of balls, of
either colour, may go into each box, boxes may stay empty and balls may
stay unused. Count the different placements.

Time limit: 0.6 seconds. Memory limit: 64 MB.

## Input

`N A B` on one line.

## Output

The number of placements.

## Checking

Compare one exact integer token. New Python was executed on all 5120 legal triples plus 12 repository inputs under both CPython 3.12 and PyPy 3.10; additionally each runtime launched 12 fresh processes for the repository inputs. The expected answers were crosschecked by independent box-by-box distribution DP, summing all allowed used counts for each colour. This includes zero balls and the maximum answer above signed 64 bits. The retained exact Java source separately has its saved source-bound coefficient and unsigned-product proof over all 5120 triples.

## Examples

### Example 1

Input:

```
2 1 1
```

Output:

```
9
```

## Solution

Treat the colours independently. A placement of at most `A` red
balls in `N` labelled boxes uniquely extends to exactly `A` balls in
`N + 1` boxes: put every unused ball in the extra box. Conversely, discard
that extra box. Stars and bars counts these weak compositions as
`C(N + A, N)`. Multiplying the independent red and blue counts gives
`C(N + A, N) × C(N + B, N)`.

The readable C++, Go, Java and Rust bases build Pascal's triangle with
`TOP = 40`, then make two lookups. Time and space are `O(TOP²)`; the
needed indices are at most 35. Python calls `math.comb` twice without
a table. All bounds are fixed, so these programs are `O(1)` with respect
to the stated input limits. All five original Accepted files remain.

The requested coefficients are at most `C(35,15) = 3247943160 < 2^32`;
this does not mean every entry of the larger Pascal table fits 32 bits.
The maximum answer is `10549134770590785600`, above signed 64 bits but
below `2^64`. C++, Go and Rust use unsigned 64-bit products; Java keeps
the product's low 64 bits and prints them with `Long.toUnsignedString`.
Python integers are unbounded.

## Optimized solutions

Java computes the two binomial coefficients multiplicatively. Each division is exact and pre-division products fit signed long; the final product may exceed signed 64 bits, so Java prints its low 64 bits with Long.toUnsignedString.

The optimized Go file computes C(N+A,A) and C(N+B,B) with the same exact recurrence, using symmetry to take min(N,A) and min(N,B) steps. Every completed coefficient fits 32 bits, intermediate products fit uint64, and the final answer is below 2^64. It removes the Pascal table and fmt: ioutil.ReadAll and strings.Fields read the tokens, strconv parses/prints unsigned integers, and os writes the answer. Accepted #11331235 is 0.031 s / 920 KB, versus the preserved simple Go #11331011 at 0.031 s / 1108 KB. Since memory is below 1024 KB, only the time criterion applies and this optimized source qualifies.

The distinct Python alternative retains the exact multiplicative coefficient loop and imports only standard streams from sys. Its current PyPy Accepted #11331155 is 0.156 s / 252 KB; it misses the time target and keeps its marker. The unchanged math.comb base on CPython, #11279224 at 0.078 s / 372 KB, covers Python. A memory reduction alone is not admission.

Let I be input bytes. The optimized Go and Python implementations read all input: O(I+A+B) time and O(I) space under the bounded integer sizes here. Go uses at most min(N,A)+min(N,B) coefficient steps and a fixed decimal output buffer. Java uses O(A+B) coefficient steps with bounded storage. All meaningful simple versions remain.

## Language notes

The shared [rating criteria](../../RATING_CRITERIA.md) apply: top ten/top 15%, or the exact-compiler sparse reference including one displayed timer tick. Below 1024 KB only time is compared. Go #11331235 qualifies at the 0.031 s time bound; the simple Pascal implementation remains for teaching.

The five comment revisions now have fresh exact-source Accepted in the tables. No historical metric is transferred to a different source. Raw C++ 0.001 s remains the actual receipt; the comparison policy floors our time at 0.015 s.

The optimized Go coefficient code was checked against independent box-distribution DP on all 5120 legal triples. Its actual Windows executable, built with Go 1.14.15, passed all 12 stored tests and three whitespace/EOF variants. The earlier independent Python checks remain valid for its retained source. All five language families have a qualifying Accepted through either a simple or distinct optimized file.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1114_combinatorics.cpp](1114_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(TOP^2) | AC | 0.001 s | 124 KB | 11331140 |
| [1114_combinatorics.go](1114_combinatorics.go) | Go 1.14 x64 | combinatorics | O(TOP^2) | AC | 0.031 s | 1108 KB | 11331011 |
| [1114_combinatorics.java](1114_combinatorics.java) | Java 1.8 | combinatorics | O(TOP^2) | AC | 0.125 s | 1624 KB | 11331045 |
| [1114_combinatorics.py](1114_combinatorics.py) | Python 3.12 x64 | combinatorics | O(1) under fixed bounds | AC | 0.078 s | 372 KB | 11279224 |
| [1114_combinatorics.rs](1114_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(TOP^2) | AC | 0.015 s | 216 KB | 11331108 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1114_combinatorics_optimized.go](1114_combinatorics_optimized.go) | Go 1.14 x64 | combinatorics | O(I+A+B) time; O(I) space | AC | 0.031 s | 920 KB | 11331235 |
| [1114_combinatorics_math.java](1114_combinatorics_math.java) | Java 1.8 | combinatorics, math | O(A+B) exact coefficient steps; bounded storage | AC | 0.093 s | 372 KB | 11308284 |
| [1114_combinatorics_optimized.py](1114_combinatorics_optimized.py) \* | PyPy 3.10 x64 | combinatorics | O(A+B) exact coefficient steps; bounded storage | AC | 0.156 s | 252 KB | 11331155 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
