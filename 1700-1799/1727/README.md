# 1727. Znaika's Magic Numbers

[Timus 1727](https://acm.timus.ru/problem.aspx?space=1&num=1727) · difficulty 202 · greedy

Original problem by Ivan Burmistrov, from the Ural Regional Team Programming Contest 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 0.5 seconds. Memory limit: 64 MB.

Find a set of distinct positive integers below 10⁵ whose digits add up
to n in total, or print −1 if there is none.

## Input

n (0 < n < 10⁵).

## Output

The size of the set and then its numbers, or −1. Any fitting set is
accepted.

## Checking

The manifest uses a constructive checker: parse a positive count and exactly that many integer values, each in1..99999, pairwise distinct, whose decimal digits sum exactly to the input n. It ignores the expected output file and validates feasibility directly, so any order and any valid set size are accepted. Whitespace is tokenized, integer spellings accepted by Python int are allowed, and extra/missing values fail. No floating tolerance is involved. The proof below shows that a set exists for every legal n, so the checker always rejects −1. Our example89 and6 contributes8+9+6=23; outputting9,8,6 is equally valid.

## Examples

### Example 1

Input:

```
23
```

Output:

```
2
89 6
```

## Solution

Let `s(x)` be the decimal digit sum and `L=100000`. The readable
greedy bases first build `s(i)=s(i//10)+i%10` for every `i<L`, then scan
downward from `L−1`, taking each number if its digit sum fits the remaining
target. Each number is visited once, so chosen values are distinct and
in range. Time and auxiliary digit-table storage are `O(L)`; output is
stored separately in `O(q)` space for `q` chosen numbers.

Why does this greedy always finish? Every number in `[90000,99999]` has
digit sum at most 45, and the sum over that entire block is
`9·10000+4·45·1000=270000`. If the remainder were still at least 45 after
that block, every number in it would have fitted: subtracting 270000 from
the initial `n<100000` is impossible. Thus the remainder becomes less
than 45 before leaving the block. It never increases afterwards.
When the scan finally reaches the still-unused digits `9,8,…,1`, they
can greedily form every remainder from 0 to 45. At digit `d`, maintain
`remainder≤d(d+1)/2`; taking `d` when it fits preserves the corresponding
bound for `d−1`. The remainder ends at zero. Therefore −1 is never needed.

All five simple algorithms remain available. C++ only receives exact
repository formatting, with its own new Accepted and metrics; the other
four source files remain byte-exact, and original C++ bytes are backed up.

## Optimized solutions

The new construction avoids the full digit-sum table and long scan.
While the remainder exceeds 45, take consecutive numbers starting at
99999 and subtract their digit sums, computed on demand. A five-digit
number contributes at most 45, so each selection fits. The 270000 block
bound proves this phase stops before reaching 90000, far from the small
digits. Finish the remaining value greedily using distinct digits 9 to 1.
The two phases have disjoint ranges; the preceding remainder invariant
proves the exact target sum. Any such set is accepted; minimizing its
size is not required.

For `D` decimal digits per large value and `q` output values, work is
`O(qD+D)`, storage `O(q)` for the output; here `D=5`, hence `O(q)` work.
There is no `O(L)` preprocessing table. This is a different construction,
named `constructive` rather than an `_optimized` clone of the greedy scan.
These are historical measured memory reductions, not a 30% admission rule. Python rises from0.093 s/1636 KB to0.109 s/932 KB: the constructive source qualifies by time-only comparison because932<1024, rather than by relative memory savings. Java0.125→0.109 s and Rust0.046→0.031 s differ by one displayed tick; that alone does not prove reliable speedup. C++ and Go tie in displayed time. All paired measurements and meaningful teaching sources are preserved.

Measured memory reductions: C++ 66.4%, Go 43.9%, Java 61.9%, Python 43.0%, Rust 76.6%.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top15% for all families, the exact-version1–10-rival comparison instead of places, and time only below1024 KB. Exclude eligible foreign times below0.015 s before cohort selection. A memory improvement alone is not admission, and a peerless sample does not establish coverage without an explicit source-bound review. Earlier2 November2026 discussions describe historical profiles; table measurements belong to the unchanged Accepted source bytes.

Cached current-policy comparison: both C++ sources596/200 KB compare time alone, rank1/76. Go has two exact rivals, selects second#9273578(0.046 s/4624 KB), limits0.062 s/5317.60 KB; both0.031 s versions2268/1272 KB pass both. Java constructive836 KB compares only time4/37 and passes top ten; teaching2196 KB time11/37 and memory16/37 misses the numerical target but is retained for clarity, and the constructive file covers Java. CPython has four exact rivals despite15 current family rivals; third#10762179(0.171 s/848 KB) gives time limit0.19665 s and memory975.20 KB. Teaching0.093 s/1636 KB misses memory; constructive0.109 s/932 KB compares only time and passes. Its qualification does not require a separate memory-gain rule.

Rust has no current-version rivals and falls back to three historical versions1.25,1.45 and1.58. Ordinary ranks apply after fallback: teaching time4/4 and memory2/4 pass top ten; constructive256 KB compares time alone,2/4, and passes. No position is inferred merely from an empty cohort. All five families have verified qualifying source evidence; no new file, judge run or table-marker change is needed.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1727_greedy.cpp](1727_greedy.cpp) | G++ 13.2 x64 | greedy | O(L) | AC | 0.015 s | 596 KB | 11308491 |
| [1727_greedy.go](1727_greedy.go) | Go 1.14 x64 | greedy | O(L) | AC | 0.031 s | 2268 KB | 11289382 |
| [1727_greedy.java](1727_greedy.java) | Java 1.8 | greedy | O(L) | AC | 0.125 s | 2196 KB | 11289385 |
| [1727_greedy.py](1727_greedy.py) | Python 3.12 x64 | greedy | O(L) | AC | 0.093 s | 1636 KB | 11289384 |
| [1727_greedy.rs](1727_greedy.rs) | Rust 1.75 x64 | greedy | O(L) | AC | 0.046 s | 1096 KB | 11289388 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1727_constructive.cpp](1727_constructive.cpp) | G++ 13.2 x64 | constructive | O(qD + D) | AC | 0.015 s | 200 KB | 11308058 |
| [1727_constructive.go](1727_constructive.go) | Go 1.14 x64 | constructive | O(qD + D) | AC | 0.031 s | 1272 KB | 11308060 |
| [1727_constructive.java](1727_constructive.java) | Java 1.8 | constructive | O(qD + D) | AC | 0.109 s | 836 KB | 11308061 |
| [1727_constructive.py](1727_constructive.py) | Python 3.12 x64 | constructive | O(qD + D) | AC | 0.109 s | 932 KB | 11308057 |
| [1727_constructive.rs](1727_constructive.rs) | Rust 1.75 x64 | constructive | O(qD + D) | AC | 0.031 s | 256 KB | 11308062 |
