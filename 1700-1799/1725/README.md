# 1725. Maximum aisle crossings while taking seats

[Timus 1725](https://acm.timus.ru/problem.aspx?space=1&num=1725) · difficulty 142 · math

Original problem by Denis Dublennykh (prepared by Oleg Dolgorukov), from the Ural Regional Team Programming Contest 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 0.5 seconds. Memory limit: 64 MB.

the first spectator sits first in a row of n seats, at seat k; the others come one by
one until the row is full. Each enters from the end with fewer people
already sitting between it and their seat, or, on a tie, from the
nearer end. Find the largest number of people who can trip over
the first spectator’s legs.

## Input

The sole input line contains the two space-separated integers n and k (1 ≤ k ≤ n ≤ 50, n even). Seats are numbered 1 through n.

## Output

The largest number of people who trip over the first spectator.

## Checking

The manifest compares tokens exactly: one nonnegative decimal integer, not an arrival plan. Surrounding whitespace and a final newline are ignored; extra or missing tokens, a leading plus sign or leading zeroes do not match the canonical expected spelling. There is no numerical tolerance. For local verification, subset dynamic programming explores every arrival order for all even n≤16 and every k, using the actual occupied-seat counts and the nearer-end tie rule.

## Examples

### Example 1

Input:

```
10 4
```

Output:

```
4
```

## Solution

Call the longer part of the row, beyond the first spectator, the far side; it has
max(k − 1, n − k) seats. The answer is that count minus 2, but not
below 0. `O(1)`.

The two seats at the far end never trip. The last seat has nobody
beyond it, and the one before has at most one person beyond it but
the first spectator on the other side, and on that tie it is nearer to its own end.

Everyone else on the far side can trip. Seat the two end seats first,
then fill the far side from its end towards the first spectator. Each new person
then has only the first spectator on the way from the first spectator’s end and at least two
people on the way from the other end, so they come in past the first spectator.

Mixed arrivals cannot improve the bound. For n≥4, let F be the longer side length, S the shorter (S≤F−1), x and y the currently occupied seats on those sides, and a the occupied longer-side seats excluding its two outermost. Consider the nondecreasing potential P=max(a,y−1), initially zero. A longer-side trip requires x≥y+1, so a≥x−2≥y−1; that arrival increases a and P by one. A shorter-side trip requires y≥x+1, so y−1≥x≥a; it increases y and P by one. Other arrivals cannot decrease P. At the end P=max(F−2,S−1)=F−2, hence there are at most F−2 trips in total, even if the sides alternate. For n=2 no arrival trips. Together with the construction this proves max(0,F−2).

Our example has six seats to the right of seat 4. Occupy 10 and 9, then 8, 7, 6 and 5: those last four arrivals pass the first sitter. The answer is 4.

Pitfalls:

- with n = 2 or the first spectator in the middle of four seats the answer is 0, not
  a negative number;
- the far side may be on either side of the first spectator.

The stored programs evaluate the same bounded formula without simulating arrivals: O(1) arithmetic and scalar storage. Values are at most 50 and the answer is at most 47, so the ordinary integer types are sufficient and the clamp prevents negative output. For compact input, all table bounds are O(1). If I denotes physical input bytes including separators, parsing takes O(I); Python read/split and teaching Rust read_to_string retain O(I) input storage, while the character readers keep constant algorithmic state plus runtime I/O buffers. These are payload bounds, not judge RSS claims. The independent subset DP keeps the maximum trips for each occupied-seat mask; it compresses histories with identical future choices, rather than literally enumerating factorially many permutations.

## Optimized solutions

All implementations evaluate the same formula. C++ scanf/printf avoids iostream setup. Java reads the two small decimal tokens with System.in.read rather than constructing Scanner. Compact Rust uses the C runtime entry point and fixed digit buffers without retaining a decoded input or formatted output String; this is a judge-platform implementation choice, not a different algorithm. The basic Go and CPython programs already qualify, so no duplicate is needed. The slower nonqualifying PyPy formula is preserved privately with its comments.

The paired table observations show equal C++ time with lower memory, faster Java with lower memory, and lower Rust memory. The Rust one-tick timing difference alone does not demonstrate a reliable speedup. These measurements belong to the complete listed programs and runtimes.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md), including sparse-cohort and historical-family fallback rules, paired measurements and the strict below-1024-KB memory waiver. The saved audit qualifies every retained optimized row and the basic Go/CPython programs. Teaching versions are retained for readability; their correctness does not depend on achieving the fast rating target.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1725_math.cpp](1725_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 396 KB | 11289360 |
| [1725_math.go](1725_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1060 KB | 11289361 |
| [1725_math.java](1725_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1592 KB | 11289365 |
| [1725_math.py](1725_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 340 KB | 11289363 |
| [1725_math.rs](1725_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 244 KB | 11304071 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1725_math_optimized.cpp](1725_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 100 KB | 11304482 |
| [1725_math_optimized.java](1725_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 352 KB | 11304483 |
| [1725_math_optimized.rs](1725_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 60 KB | 11325107 |

