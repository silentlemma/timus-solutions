# 1440. Training Schedule

[Timus 1440](https://acm.timus.ru/problem.aspx?space=1&num=1440) · difficulty 668 · bruteforce

Original problem by Ekaterina Vasilyeva (idea and text) and Stanislav Vasiliev (programming), from the Tenth Ural Collegiate Team Programming Championship, March 24–25, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A team trains on fixed days of the week, for
example every Friday and Sunday. Training may take place from September
2 up to the day before the first match, and the match is between
September 2 and December 24. There must be from A to B trainings
(1 ≤ A ≤ B ≤ 200). Given the weekday of September 1 and the date of the
match, choose a set of weekdays that gives such a number of trainings,
or report that none exists.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The weekday of September 1 in English, the date of the match as
"Month Day", and A and B.

## Output

"Impossible", or the number of chosen weekdays followed by their names,
one per line, in any order. Any fitting set is accepted.

## Checking

Repository tests use a semantic checker. Impossible must be the sole token exactly when no valid schedule exists. Otherwise give a count and exactly that many distinct English weekday names; their occurrences from September 2 through the eve of the match must sum to a value in [A,B]. Any valid set and order is accepted, not only the sample or reference choice.

## Examples

### Example 1

Input:

```
Thursday
September 10
9 20
```

Output:

```
Impossible
```

### Example 2

Input:

```
Tuesday
October 7
12 14
```

Output:

```
Impossible
```

### Example 3

Input:

```
Friday
October 4
12 14
```

Output:

```
3
Monday
Wednesday
Saturday
```

## Solution

Count how many training days fall on each weekday: walk over the days
from September 2 to the eve of the match, at most 113 of them, adding
one to the weekday of each. A set of weekdays gives the sum of its
counts, and there are only 127 non-empty sets, so try them all and print
the first whose sum lies between A and B. `O(D + 2⁷ · 7)` for D days
before the match.

Auxiliary algorithm storage is O(7)=O(1) for both searches: weekday counts and at most seven selected names, or full-week/remainder counters in the formula version. No array of D calendar days is retained. Versions reading the complete input additionally retain its I bytes; output contains at most seven names.

Pitfalls:

- a match on September 2 leaves no training day at all (test 04);
- 200 trainings never fit before Christmas (test 05);
- sometimes only one set fits, or all seven days are needed (tests 06,
  09, 10, 13);
- the months have different lengths: September 30 and October 1 are
  neighbours (tests 11, 12).

## Optimized solutions

In the formula-based versions, each weekday occurs either w or w + 1 times. For each possible number of selected weekdays, count how many must come from the more frequent group. Submission 11317373 used 120 KB compared with 388 KB for the simple version.

Go separates the full weeks from the extra days, then computes the minimum number of frequent weekdays needed for each candidate schedule size. Go 1.14 x64, submission 11322935. Time 0.031 → 0.015 s, memory 1076 → 276 KB.

Java submission 11317578 took 0.078 s and used 512 KB. The simple version took 0.125 s and used 1652 KB.

**Timus submissions for the optimized versions**

`1440_math.rs` (Rust 1.75 x64) №11317560.

Python splits the calendar into complete weeks and a remainder. For each possible number of weekdays, it checks how many must come from the remainder. The saved time rank is 3/36 and memory rank 11/36; only time is required because 548 KB is strictly below 1024 KB. Measured memory exceeds the simple version. Python 3.12 x64, submission 11321075. Time 0.093 → 0.078 s, memory 468 → 548 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11322309 · Go 1.14 x64 №11322310 · Java 1.8 №11322311 · Python 3.12 x64 №11322312 · Rust 1.75 x64 №11322313.

## Language notes

The shared [criteria](../../RATING_CRITERIA.md) govern qualification, with time only strictly below 1024 KB. The optimized Python time rank 3/36 qualifies; its memory rank 11/36 is reported but not required. Optimized Go has no eligible peer ranking: its star means unknown numeric qualification, not measured failure. The old model-assisted batch review covered `1440_math.go`, but neutralizing Task and adding Checking changes its English statement binding.

## Solutions

The earlier qualitative approval of `1440_math.go` has been individually revalidated against `1440_math.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1440_bruteforce.cpp](1440_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(D + 2^7 · 7) | AC | 0.015 s | 388 KB | 11322309 |
| [1440_bruteforce.go](1440_bruteforce.go) | Go 1.14 x64 | bruteforce | O(D + 2^7 · 7) | AC | 0.031 s | 1076 KB | 11322310 |
| [1440_bruteforce.java](1440_bruteforce.java) | Java 1.8 | bruteforce | O(D + 2^7 · 7) | AC | 0.125 s | 1652 KB | 11322311 |
| [1440_bruteforce.py](1440_bruteforce.py) | Python 3.12 x64 | bruteforce | O(D + 2^7 · 7) | AC | 0.093 s | 468 KB | 11322312 |
| [1440_bruteforce.rs](1440_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(D + 2^7 · 7) | AC | 0.015 s | 212 KB | 11322313 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1440_math.cpp](1440_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 120 KB | 11317373 |
| [1440_math.rs](1440_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 220 KB | 11317560 |
| [1440_math.go](1440_math.go) \* | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 276 KB | 11322935 |
| [1440_math.java](1440_math.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 512 KB | 11317578 |
| [1440_math.py](1440_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 548 KB | 11321075 |

\* Accepted; optimized Go has unknown numeric ranking, with earlier batch statement approval pending revalidation.
