# 1723. Most Frequent Substring

[Timus 1723](https://acm.timus.ru/problem.aspx?space=1&num=1723) · difficulty 62 · strings

Original problem by Ivan Burmistrov (prepared by Olga Soboleva), from the Ural Regional Team Programming Contest 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `1723_strings_optimized.py` — #11335678, 0.078 s / 372 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

## Task

Time limit: 0.5 seconds. Memory limit: 64 MB.

Every substring of a given word is a spell, and its strength is the
number of times it occurs in the word, overlaps included. Print a
strongest spell.

## Input

A nonempty word of at most 50 lowercase Latin letters.

## Output

Any strongest spell.

## Checking

The manifest uses a custom checker. Output exactly one nonempty word token that is a substring of the input. The checker counts occurrences at every starting position, including overlaps, and requires the same count as the expected answer. Any tied strongest substring is valid, not only a single letter; leading/trailing whitespace is ignored, extra tokens fail, and there is no numerical tolerance. The checker trusts the reference substring rather than independently proving its optimality. Separate exhaustive substring enumeration checks the reference strength and the programs.

## Examples

### Example 1

Input:

```
pqrpqrpqr
```

Output:

```
pqr
```

## Solution

Each occurrence of a nonempty substring starts at a distinct occurrence of its first letter. Its frequency cannot exceed that letter's frequency, so a most frequent letter attains the maximum over all substrings. Count the 26 letters and return any maximum. Overlaps do not invalidate this injection: `aba` occurs three times in `abababa`, but `a` occurs four times. In our example `pqr` occurs three times, tying `p`, `q` and `r`; it is also a valid strongest answer.

Let n≤50 be the word length, A=26 the fixed alphabet, and I the physical input size. The teaching counters take O(n+A) time; table O(n) treats A as constant and compact input as I=O(n). C++/Go store the word plus A counters, O(n+A) storage. Java Scanner retains the word and creates a temporary n-character array in toCharArray(), O(n+A) peak algorithmic storage, in addition to library/runtime buffers. Python Counter builds from a temporary input string and stores at most A entries; most_common(1) selects one maximum, not a full sort. Its O(n+A) storage includes the input, while the counter alone is O(A). Rust retains its whole input String and A counters, O(I+A). Output is one letter plus a newline, constant storage. These payload bounds are not judge RSS predictions.

## Optimized solutions

C++ counts letters while reading getchar() and keeps no word: O(I+A) time, O(A) auxiliary storage plus fixed standard I/O buffering. Java similarly scans System.in.read(), updates the maximum online, and outputs two bytes. Its 26 signed byte counters fit because every count≤50<128; O(I+A) time and O(A) storage without Scanner, a stored word or toCharArray(). Python keeps stripped input bytes and calls word.count for all 26 letters: O(I+An) time, O(I+n+A) peak including read/strip bytes, so O(n) for compact input and constant A. It replaces Counter allocation with C-level byte scans, rather than becoming a streaming constant-space algorithm. max preserves the first alphabetical maximum; other versions may choose a different tied letter.

**Historical measurements before the comment-only resubmission.** Paired Accepted evidence is unchanged: C++ #11303504 (0.015 s /352 KB) versus #11303635 (0.015 s /84 KB), 268 KB less and tied displayed time. Java teaching #11303505 (0.125 s /1556 KB) versus exact optimized #11327830 (0.109 s /308 KB), 1248 KB less. Python #11289349 (0.078 s /404 KB) versus #11302183 (0.078 s /392 KB), 12 KB less and tied time. The Java one-tick difference alone is not proof of an algorithmic speedup. Earlier Java run #11303774 (0.14 s /348 KB) is a separate historical pair, not a measurement of the current optimized source. All meaningful teaching files remain.

## Language notes

C++/Go use ordinary word input; Java teaching uses Scanner and a temporary char array. Python teaching uses Counter, optimized Python byte counting; Rust retains full stdin and trims line endings. Streaming C++/Java ignore nonletter input separators. These choices agree for the legal lowercase word, CRLF or EOF ending; byte indices are safe for ASCII lowercase. A tied answer may be a longer substring, even though every program prints one letter. No duplicate optimized Go/Rust file is needed because their existing teaching sources qualify.

Use the shared [rating criteria](../../RATING_CRITERIA.md), with no separate first-place target. In the cached cohort, C++ both versions compare time alone (<1024 KB), rank 1/186; Python both compare time alone, rank 6/162. Java optimized 308 KB compares only time: rank 36/246≤ceil(15%×246)=37, so it qualifies and has no star. Teaching Java is retained for clarity; rank 143/246 time and 117/246 memory does not qualify, and the optimized file covers the language. Go has four exact-version rivals; third #9156510 (0.031 s /972 KB) gives limits 0.046 s and 1117.80 KB: our 0.031 s /1068 KB passes both. Rust has two exact rivals, uses the second #11261410 (0.031 s /508 KB), and our 228 KB compares time alone against 0.046 s. Every family is covered; measurements and table markers are unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1723_strings.cpp](1723_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 352 KB | 11303504 |
| [1723_strings.go](1723_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1068 KB | 11289348 |
| [1723_strings.java](1723_strings.java) | Java 1.8 | strings | O(n) | AC | 0.125 s | 1556 KB | 11303505 |
| [1723_strings.py](1723_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.078 s | 404 KB | 11289349 |
| [1723_strings.rs](1723_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 228 KB | 11289353 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1723_strings_optimized.cpp](1723_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 84 KB | 11303635 |
| [1723_strings_optimized.java](1723_strings_optimized.java) | Java 1.8 | strings | O(N) time; 26 byte counters | AC | 0.109 s | 308 KB | 11327830 |
| [1723_strings_optimized.py](1723_strings_optimized.py) | Python 3.12 x64 | strings | O(n) | AC | 0.078 s | 372 KB | 11335678 |
