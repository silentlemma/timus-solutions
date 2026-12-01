# 1179. The base in which a text contains the most numbers

[Timus 1179](https://acm.timus.ru/problem.aspx?space=1&num=1179) · difficulty 295 · strings

Original problem by Pavel Atnashev, from the Third USU Personal Programming Contest, Ekaterinburg, February 16, 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A text of up to 1 MB consists of digits, capital Latin letters, spaces and
line breaks; letters are digits from `A = 10` to `Z = 35`. In base `K`, a
number is a maximal run of characters that are digits of base `K`. Find
the base `K` from 2 to 36 in which the text has the most numbers, the
smallest such base on a tie, and that count.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The text.

## Output

`K` and the number of numbers.

## Checking

Compare the two integer tokens. All seven new sources have 13 repository and 159 additional saved target executions each, including chunk boundaries and maximum-size texts. Each Python source additionally has 62403 host executions against an independent regular-expression run counter: all 37-value pairs/triples, short exhaustive texts and random whitespace. Those Python counts are not native execution totals.

## Examples

### Example 1

Input:

```
B1CB1CB1
ZBZ B
```

Output:

```
12 5
```

## Solution

Try each base `k=2..36` separately. Scan the text, remembering whether
the previous character was a digit in that base. A number starts exactly
at a digit preceded by a separator. This counts each maximal run once,
including a run starting at the first character. Keep the first base with
the maximum count to resolve ties toward the smaller base. Time is
`O(35L)` and storage `O(L)` for the saved text.

Python performs the same scan through native byte operations: prepend a
separator, translate characters to zero (separator) or one (digit), then
count `01`. This two-byte pattern cannot overlap itself. Extend the digit
table as the base grows. Empty input or text with no digits gives `2 0`.
Line endings and spaces separate runs; `Z` becomes a digit in base 36.

## Optimized solutions

Give a separator value 36 and imagine one before the text. A pair of
adjacent values `(left,right)` starts a number in base `k` exactly when
`right<k≤left`. If `right<left`, this is the interval
`max(2,right+1)..left`. Accumulate interval endpoints in a difference array,
then take prefix sums over the 35 bases. Each run has exactly one starting
pair, proving the count. The retained native implementations first count
the 37×37 pairs; the new Java/Python implementations add events directly
while reading bounded chunks and carry the last value between chunks.
Time is `O(L+37²)` for the pair-table native versions and `O(L+36)` for the
streamed versions; streamed storage is bounded by the input block and small
tables, independent of L.

The retained Python pair counter maps the whole text and performs a fixed
number of C-level byte-pattern counts: O(37²L) time when the alphabet
size is explicit, not O(L+37²), and O(L) memory. It remains a separate
Accepted alternative. Both Java event implementations meet the shared
rating policy against other authors; the direct teaching base is
preserved. The memory change from the older Java event version to
the newer one is exactly (588-412)/588, about 29.93%. This is a
measurement, not a separate 30% qualification threshold.

- `1179_strings.cpp`: 0.031 s / 116 KB; base `1179_bruteforce_strings.cpp`: 0.171 s / 2836 KB; relative change: time -81.9%, memory -95.9%.
- `1179_strings.go`: 0.015 s / 3160 KB; base `1179_bruteforce_strings.go`: 0.203 s / 3136 KB; relative change: time -92.6%, memory +0.8%.
- `1179_strings.java`: 0.125 s / 588 KB; base `1179_bruteforce_strings.java`: 0.406 s / 3464 KB; relative change: time -69.2%, memory -83.0%.
- `1179_strings_optimized.py`: 0.203 s / 396 KB; base `1179_bruteforce_strings.py`: 0.218 s / 3128 KB; relative change: time -6.9%, memory -87.3%.
- `1179_strings_optimized.java`: 0.109 s / 412 KB; base `1179_bruteforce_strings.java`: 0.406 s / 3464 KB; relative change: time -73.2%, memory -88.1%.

`1179_prefix_sums.rs`. Replace 35 passes over the text by one streaming difference-array pass. If the current digit value is d and the preceding value is p, a new number starts exactly for bases d<b<=p. Add one to that interval, clamped to bases 2..36; non-digits and the initial predecessor have value 36. Prefix sums over 38 i64 counters recover every count. Scan bases upwards and replace the best only on a strict improvement to keep the smallest tied base. Time O(L+36), explicit storage 304 bytes plus constant state; the input text is not retained. This different algorithm is named prefix_sums. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

Compared with `1179_bruteforce_strings.rs`: time 0.031 s → 0.046 s; memory 2128 KB → 56 KB.

## Language notes

The cached comparisons are historical observations, not freshly fetched
ratings. They exclude our submissions. Current-compiler rivals are used
when available; otherwise the shared policy falls back to all compiler
versions of the same language. Rival results below 0.015 s are excluded,
while our smaller times are compared as 0.015 s. Ties share places;
all table values remain the raw metrics of their own Accepted source.

`1179_prefix_sums.rs` has a known numerical comparison in the saved
snapshot: zero Rust 1.75 rivals trigger same-language fallback to
one Rust 1.45 rival. Its time rank is 1 of 2 including our source.
At 56 KB only time applies, so it qualifies by the ordinary top-10
rule in that fallback cohort, not by an improvement-only exception.
The exact-compiler small-cohort rule is inapplicable with zero peers.

Use the shared [rating criteria](../../RATING_CRITERIA.md) for every
language: top 10 or top 15% on required metrics; 1–10 exact-version
rivals instead use the reference-result comparison with 15% or
one-tick time allowance. Below 1024 KB compare time only; otherwise
compare both time and memory. The source-bound cache confirms all
optimized rows, both retained alternatives and Python/Rust bases.
Go optimized passes its one-rival exact-version comparison in both
metrics. C++/Go/Java direct bases remain unstarred teaching versions
even when their metrics miss. No first-place or separate 30%-gain
requirement applies; a qualifying base needs no duplicate.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1179_bruteforce_strings.cpp](1179_bruteforce_strings.cpp) | G++ 13.2 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.171 s | 2836 KB | 11309345 |
| [1179_bruteforce_strings.go](1179_bruteforce_strings.go) | Go 1.14 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.203 s | 3136 KB | 11309346 |
| [1179_bruteforce_strings.java](1179_bruteforce_strings.java) | Java 1.8 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.406 s | 3464 KB | 11309350 |
| [1179_bruteforce_strings.py](1179_bruteforce_strings.py) | Python 3.12 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.218 s | 3128 KB | 11309344 |
| [1179_bruteforce_strings.rs](1179_bruteforce_strings.rs) | Rust 1.75 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.031 s | 2128 KB | 11309349 |

### Other Accepted approaches

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1179_strings.py](1179_strings.py) | Python 3.12 x64 | strings | O(37^2 L) time; O(L) space | AC | 0.640 s | 3100 KB | 11283287 |
| [1179_strings.rs](1179_strings.rs) | Rust 1.75 x64 | strings | O(L+37^2) time | AC | 0.015 s | 2124 KB | 11283294 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1179_strings.cpp](1179_strings.cpp) | G++ 13.2 x64 | strings | O(L+37^2) time | AC | 0.031 s | 116 KB | 11283281 |
| [1179_strings.go](1179_strings.go) | Go 1.14 x64 | strings | O(L+37^2) time | AC | 0.015 s | 3160 KB | 11283283 |
| [1179_strings.java](1179_strings.java) | Java 1.8 | strings | O(L+37^2) time | AC | 0.125 s | 588 KB | 11283292 |
| [1179_strings_optimized.py](1179_strings_optimized.py) | Python 3.12 x64 | strings | O(L+36) time; bounded block/table space | AC | 0.203 s | 396 KB | 11309351 |
| [1179_strings_optimized.java](1179_strings_optimized.java) | Java 1.8 | strings | O(L+36) time; bounded block/table space | AC | 0.109 s | 412 KB | 11309353 |
| [1179_prefix_sums.rs](1179_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(L+36) | AC | 0.046 s | 56 KB | 11325087 |
