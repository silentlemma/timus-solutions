# 2033. Selecting a model by frequency and cheapest offer

[Timus 2033](https://acm.timus.ru/problem.aspx?space=1&num=2033) · difficulty 104 · hashing

Original problem by Ilya Kuchumov, from the Ural Regional Team Programming Contest 2014.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are exactly six purchase records. Each gives a person's name, a
device model and a price. Choose a model occurring in the greatest
number of records. Among models tied in that count, choose one with the
smallest observed price for that model. If both criteria tie, any tied
model is acceptable. Repeated person names still represent separate
records and must all be counted.

Person names contain 1–20 lowercase English letters. Model names contain
1–20 lowercase English letters or digits. Prices are integers from 1 to
`1000000`. Limits: 1 second, 64 MB.

## Input

Exactly six descriptions, each on three lines: person name, model name, price.
There is no leading record count.

## Output

One optimal model name. Preserve the model string, including any leading zeros.

## Checking

A checker accepts any model with the largest count and, among those, the
smallest price.

## Examples

```
mira
orbit7
450
mira
0012
1
nora
orbit7
300
lev
cedar
2
nora
orbit7
500
ira
0012
4
```

```
orbit7
```

## Solution

Use a hash map from the model string to two values: occurrence count and
minimum observed price. For each record, consume the person's name but use
only its model and price. Create a new entry with count zero and the current
price, then increase the count and take the minimum price.

Scan the entries, preferring larger count and, for equal count, smaller price.
The programs choose the lexicographically smaller model if both scores tie,
solely to make their answer deterministic; the task permits all such models.

After any prefix of the input, each map entry equals the number of records
of that model in the prefix and the minimum of their prices. Initialization
and the increment/minimum update preserve this invariant. After six records
the map therefore contains the exact scores. During the final scan, the
current answer is best among visited entries; comparing the two criteria
preserves this property, so the final model is globally optimal.

In the example, orbit7 occurs three times with minimum price 300, 0012 twice with minimum 1, and cedar once at 2. Frequency takes priority, so orbit7 wins despite the cheaper alternatives. The repeated mira and nora names do not merge purchase records.

For `k` records, hash-map time is expected `O(k)` and space `O(k)`,
with word length bounded by 20. Here `k=6` is fixed, so actual time and space
are bounded constants. No input larger than six records is assumed.

Pitfalls:

- Count records, not distinct person names.
- Use the minimum price of a model, not its sum, average, last or maximum price.
- Popularity takes priority over price.
- Initialize the first price from its record; a default zero is invalid.
- Treat digit-only model names as strings, preserving leading zeros.

## Optimized solutions

optimized Python implementation. Read byte tokens one line at a time, retaining mutable [count, minimum_price] entries per model rather than record tuples and a full-input token list. Count all six records, including repeated person names, and preserve leading zeros in model names. Select maximum frequency, then minimum price; lexicographic order only resolves an allowed final tie. For I input bytes, M distinct models and maximum input line length Lmax: expected O(I) time and O(M+Lmax) auxiliary storage under the 20-character name limit. The readable record-based hash map remains.

optimized Java implementation. Replace hash-based grouping by a direct scan of at most six model strings in fixed arrays. Count every purchase record, even when person names repeat; retain each model minimum price. Preserve model strings verbatim, including leading zeros, and use lexicographic order only as an allowed tie-break after count and price. The six-record limit makes the total character work O(L) and storage bounded by six model names, without Record objects or HashMap entries. The public filename is implementation, because this source no longer hashes models; the accepted source bytes and original hashing teaching version remain unchanged.

The optimized C++ solution drops the hash map: with only six records it
compares every record with all six, counting the records of the same
model and taking their smallest price, 36 comparisons in all, and keeps
the best record with the same tie-break. The names are read with `scanf`
into fixed arrays of 21 bytes, enough for 20 characters and the
terminating zero, instead of `std::string` and `iostream`:
optimized C++ implementation.

The optimized Rust solution drops the hash map: with only six records it
compares every record with all six, counting the records of the same
model and taking their smallest price, 36 comparisons in all, and keeps
the best record with the same tie-break. The six models stay slices of
the input text in a fixed array instead of copies in a `HashMap`:
optimized Rust implementation.

### Measured gains

All four distinct optimized files have verified Accepted evidence and meet the shared rating criteria. The paired resource reductions below describe observations, not another admission rule. Retain the teaching bases; a negative reduction means an increased measured cost.

- optimized C++ implementation: time reduction +0.00%; memory reduction
  +67.71%; base: basic C++ implementation.

- optimized Rust implementation: time reduction +0.00%; memory reduction +47.71%;
  base: basic Rust implementation.

The Java pair records lower time and memory for the optimized version. The Python pair records lower time with higher memory use. These are observations from the paired Accepted receipts in the tables, not evidence of a stable speedup from one run.

## Language notes

The shared [rating criteria](../../RATING_CRITERIA.md) apply to all families: ordinary top ten or top 15%, replaced by the prescribed reference/tick comparison for 1–10 exact-version rivals, and memory waived when our usage is below 1024 KB. Exclude foreign times below 0.015 s before counting/cohort selection; floor only our own faster times.

Use the shared [rating criteria](../../RATING_CRITERIA.md) and complete source-matched measurements in the tables. Teaching versions are retained. Qualifying coverage is assessed separately for each language. Every distinct optimized source also needs its own qualifying evidence; any retained starred solution row blocks green readiness, even if another implementation covers that language.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2033_hashing.cpp](2033_hashing.cpp) | G++ 13.2 x64 | hashing | O(1) | AC | 0.015 s | 384 KB | 11293121 |
| [2033_hashing.go](2033_hashing.go) | Go 1.14 x64 | hashing | O(1) | AC | 0.031 s | 1116 KB | 11293123 |
| [2033_hashing.java](2033_hashing.java) | Java 1.8 | hashing | O(1) | AC | 0.125 s | 628 KB | 11304031 |
| [2033_hashing.py](2033_hashing.py) | Python 3.12 x64 | hashing | O(1) | AC | 0.109 s | 452 KB | 11293124 |
| [2033_hashing.rs](2033_hashing.rs) | Rust 1.75 x64 | hashing | O(1) | AC | 0.046 s | 436 KB | 11293128 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2033_bruteforce_optimized.cpp](2033_bruteforce_optimized.cpp) | G++ 13.2 x64 | bruteforce | O(1) | AC | 0.015 s | 124 KB | 11304029 |
| [2033_bruteforce_optimized.rs](2033_bruteforce_optimized.rs) | Rust 1.75 x64 | bruteforce | O(1) | AC | 0.046 s | 228 KB | 11304030 |
| [2033_implementation_optimized.java](2033_implementation_optimized.java) | Java 1.8 | implementation | O(L), six records | AC | 0.109 s | 572 KB | 11325123 |
| [2033_hashing_optimized.py](2033_hashing_optimized.py) | Python 3.12 x64 | hashing | O(I) expected time; O(M+Lmax) space | AC | 0.078 s | 500 KB | 11307496 |
