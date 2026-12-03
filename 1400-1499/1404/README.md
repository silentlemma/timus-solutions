# 1404. Decoding Cumulative Letter Shifts

[Timus 1404](https://acm.timus.ru/problem.aspx?space=1&num=1404) · difficulty 80 · implementation

Original problem by Vladimir Yakovlev, from the Twelfth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 15, 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `1404_implementation_optimized.py` — #11335767, 0.062 s / 624 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

A word of at most 100 lowercase letters is encrypted like this: the
letters become numbers 0 to 25, 5 is added to the first number, each
following number gets the new value of the one before it added, and all
values are taken modulo 26 and turned back into letters. Given the
encrypted word, print the original one.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The encrypted word.

## Output

The original word.

## Checking

Repository tests use exact comparison after removing trailing whitespace from the complete output. Leading or interior whitespace, letter case and all decoded characters remain significant; this is not token comparison.

## Examples

### Example 1

Input:

```
mqbma
```

Output:

```
hello
```

## Solution

The k-th encrypted value is the (k − 1)-th one plus the k-th letter,
and taking everything modulo 26 changes nothing in that relation. So
each letter is the difference of its code and the code before it,
modulo 26, with 5 standing before the first code. `O(n)`.

Pitfalls:

- the difference can be negative, so it is brought back into 0 … 25
  (test 03, where z turns into e and back);
- the sums of the encryption grow past 25 before the modulo, but the
  codes in the input are already reduced, which is all that is needed.

Plaintext-based cases are constructed by encryption. Generated case 13 instead samples ciphertext runs directly; its expected plaintext comes from the declared C++ reference decoder. The runner compares the resulting full outputs exactly after trailing-whitespace removal.

## Optimized solutions

`1404_implementation_optimized.py`. Python keeps reverse in-place first differences. Work from the last encrypted byte toward the first so the preceding encrypted value is still intact; reduce each difference modulo 26, then undo the initial shift of five on the first letter. Binary input and a bytearray replace Unicode decoding and re-encoding; append a newline, write the bytes once and exit inside main without TextIO printing or flushing. Time O(N), storage O(N). No zip-created integer lists or answer lookup are used; the teaching version remains.

**Historical measurements before the comment-only resubmission.** Exact-source Python 3.12 x64 Accepted #11327543: 0.062 s / 648 KB. Saved 2026-11-20 compiler-cohort comparison: time 1/66, memory 47/66. Below 1024 KB strict admission uses time only: top ten or top 15%, with ties sharing a rank and percentile cutoff rounded up. Time rank 1/66 passes the shared time-only criterion; the unstarred row is correct and there is no separate first-place-in-both target. The previously documented optimized run #11324337 (Python 3.12 x64) was 0.078 s / 316 KB; that is a separate historical pair, not this source's current measurement. Teaching sources remain unchanged.

**Historical measurements before the comment-only resubmission.** - `1404_implementation_optimized.py`: 0.062 s / 648 KB; retained teaching base `1404_implementation.py`: 0.078 s / 352 KB.

The optimized solutions (C++, Java) decode the letters one by one as
they are read with `getchar` and `System.in.read` instead of `iostream`
and `Scanner`, without storing the word as a string: C++ prints each
letter at once with `putchar`, Java collects them in a byte array of
101 bytes and writes it in one call. The difference modulo 26 is taken
as `(code − previous + 26) % 26`, which is never negative. C++ takes
84 KB instead of 360 KB and Java 328 KB instead of 1612 KB, both with
the same time.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1404_implementation_parsing_optimized.go`. Read a string token and write the decoded string through string-only fastScan/fastPrint branches, removing unused generic conversions. The decoder still takes modulo-26 first differences; no numeric output is used.

Accepted #11328873 (Go 1.14 x64): **0.015 s / 908 KB**. Archived comparison: `1404_implementation.go` (Go 1.14 x64) — 0.031 s / 1068 KB (#11286039).

## Language notes

Decoding takes O(n) time. Simple versions retain the word and/or answer in O(n) storage; read-all Rust and optimized Go additionally keep I input bytes. Streaming optimized C++ keeps O(1) state, Java uses its bounded 101-byte output array, and optimized Python keeps an O(n) bytearray and writes it once with os.write before os._exit(0). Go fast I/O supports only strings here, not decimal fields.

The shared [criteria](../../RATING_CRITERIA.md) ignore memory only strictly below 1024 KB, exclude rival times below 0.015 s and floor only our time. Cached C++ versions pass time 1/295. Java optimized passes time 8/122 with memory ignored; its simple version fails memory 75/122. Python optimized passes time 1/66; simple time 16/66 fails top ten and the top-15% cutoff 10. Rust passes its three-rival effective time limit 0.046 s. Go has six exact rivals: simple passes limits 0.031 s / 1113.20 KB, optimized 912 KB uses only time and passes 0.031 s. Historical paired runs remain separate observations.

The earlier Go comment relocation is now source-verified by Accepted #11330992 (0.015 s / 912 KB). It moved the existing “added to the first letter” comment from the import block to immediately before `shift`, without changing execution. The preceding #11328873 (0.015 s / 908 KB) is historical; each pair belongs to its own submission.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1404_implementation.cpp](1404_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 360 KB | 11286038 |
| [1404_implementation.go](1404_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 1068 KB | 11286039 |
| [1404_implementation.java](1404_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 1612 KB | 11286041 |
| [1404_implementation.py](1404_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 352 KB | 11286040 |
| [1404_implementation.rs](1404_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 208 KB | 11286042 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1404_implementation_optimized.cpp](1404_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 84 KB | 11303604 |
| [1404_implementation_optimized.java](1404_implementation_optimized.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 328 KB | 11303464 |
| [1404_implementation_optimized.py](1404_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N) time; O(N) storage | AC | 0.062 s | 624 KB | 11335767 |
| [1404_implementation_parsing_optimized.go](1404_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(n) | AC | 0.015 s | 912 KB | 11330992 |
