# 1737. Mnemonics and Palindromes 3

[Timus 1737](https://acm.timus.ru/problem.aspx?space=1&num=1737) · difficulty 254 · strings

Original problem by Alexander Ipatov, from the XIV Open USU Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 1.0 second. Memory limit: 64 MB.

List, in alphabetical order, all words of length n over the letters a,
b and c that have no palindromic substring of two or more letters. If
they would take more than 100 000 letters in total, print `TOO LONG`.

## Input

n (1 ≤ n ≤ 20 000).

## Output

The words, one per line, or `TOO LONG`.

## Checking

The manifest selects exact comparison. The runner compares output.rstrip() with expected.rstrip(): whitespace at the end of the entire output is ignored, while internal spaces, line breaks, word order, missing words and case remain significant. The listed words must therefore be in lexicographic order, one per line. Newlines do not count toward the statement limit of 100000 letters: n=16666 has 99996 letters but 100002 output bytes including six LF characters, and still must be listed; n=16667 prints TOO LONG.

## Examples

### Example 1

Input:

```
8
```

Output:

```
abcabcab
acbacbac
bacbacba
bcabcabc
cabcabca
cbacbacb
```

## Solution

A palindrome of two or more letters has a palindrome of two or three
letters in its middle, so it is enough that no two neighbouring
letters are equal and no two letters one apart are equal. Then any
three letters in a row are a, b and c in some order, and each letter
repeats the one three places back: the word is one of the six orders
of a, b and c repeated. So there are three words for n = 1 and six for
every longer n, and the answer is `TOO LONG` when 6n > 100 000, that is
from n = 16 667 on. `O(n)`.

All five simple implementations construct and retain up to six length-n strings before checking the length limit. Their time and auxiliary space are O(n), including on the TOO LONG branch; a constant number of strings does not mean constant bytes. Sets/maps remove duplicates for n=1 and order the result, while Java also builds a complete output StringBuilder. The optimized sources decide the output limit first. Go/Java/Rust use a 3072-byte period-aligned block and a 4096-byte output buffer: constant output state; Go/Rust and both optimized Python versions additionally read the complete physical input I, hence O(I) peak input storage. C++ retains a fixed 100006-byte complete-answer array plus a 257-byte sentinel input array, not a small streaming block. The text Python variant holds one length-n word, O(n) peak output storage. The binary Python variant retains six byte strings and their joined block, O(output size); it trades this storage for one write and standalone flush/os._exit. Startup and one-tick changes are not portable speed guarantees. The displayed relative percentages below remain historical measurements; the binary 0.062 s/736 KB pair uses 292 KB more than the text 0.093 s/444 KB pair.

Our example n=8 repeats each distinct three-letter order twice, then takes its first two letters. All six outputs are distinct and already sorted; they contain 48 letters in total.

Pitfalls:

- for n = 1 the six orders give only three different words;
- the limit is on the total length, not on the number of words.

The lists match all words over a, b and c checked one by one for n up
to 9.

## Optimized solutions

`1737_strings_optimized.cpp`. Keep lexicographic generation of the six period-three words for n>=2, with three one-letter words handled separately and TOO LONG when 6*n>100000. For each distinct first/second letter, seed up to three bytes, then double-copy the existing prefix with memcpy. Every prefix that must be repeated has length divisible by three; the last shorter copy needs no further repetition. take<=filled makes source and destination ranges nonoverlapping. Accumulate all six words and newlines in a fixed 100006-byte buffer and write once: at n=16666 the used length is 100002. This version retains the bounded complete output, not a streaming output block. Time O(output size), fixed O(100006) buffer storage. A 256-byte sentinel reader replaces formatted input. Independent enumeration checked all words through length nine, with exact output-limit boundaries; teaching generation remains.

Exact-source G++ 13.2 x64 Accepted #11327410 is 0.015 s/172 KB. The saved 2026-11-20 comparison reported time 1/50 and memory 2/50; this is a historical snapshot. Current admission follows the shared policy for every family, with time alone below 1024 KB, and this source passes without an asterisk. There is no separate C++ target. The older #11308823 pair, 0.031 s/112 KB, remains a separate historical run, not the current source measurement. Teaching sources remain unchanged.

- `1737_strings_optimized.cpp`: 0.015 s / 172 KB; retained teaching base `1737_strings.cpp`: 0.031 s / 232 KB.

For a length of at least two, the first two distinct letters uniquely determine a valid periodic word. Iterate those pairs in alphabetic order: this directly emits the six words in lexicographic order without a set, deduplication or sorting. The single-letter case emits three words separately. Determine whether the output would be too long before constructing it. Go, Java and Rust write bounded blocks; Python writes one word at a time. The current C++ implementation retains the bounded complete output as described above.

- `1737_strings_optimized.go`: 0.015 s / 964 KB; base `1737_strings.go`: 0.031 s / 1448 KB; relative change: time -51.6%, memory -33.4%.
- `1737_strings_optimized.java`: 0.093 s / 388 KB; base `1737_strings.java`: 0.109 s / 3016 KB; relative change: time -14.7%, memory -87.1%.
- `1737_strings_optimized.py`: 0.093 s / 444 KB; base `1737_strings.py`: 0.109 s / 980 KB; relative change: time -14.7%, memory -54.7%.
- `1737_strings_optimized.rs`: 0.015 s / 196 KB; base `1737_strings.rs`: 0.015 s / 328 KB; relative change: time -0.0%, memory -40.2%.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1737_strings_implementation_optimized.py`. Generate the byte permutations from their indices at runtime and emit one binary block. No precomputed answer table is stored in the source. The standalone program flushes both output streams before os._exit(0), avoiding interpreter teardown after the complete answer has been written. This changes process shutdown, not the mathematical algorithm; the simple version remains available.

Accepted #11329036 (Python 3.12 x64): **0.062 s / 736 KB**. Archived comparison: `1737_strings_optimized.py` (Python 3.12 x64) — 0.093 s / 444 KB (#11308821).

## Language notes

Use the shared [criteria](../../RATING_CRITERIA.md): top 10 OR top 15% in applicable metrics; our memory below 1024 KB means time alone. Exact-compiler cohorts of 1–10 rivals use the sparse-reference override. Foreign times below 0.015 s are excluded; absence of rivals does not prove formal coverage. A qualifying base covers its family without duplication. All teaching sources and distinct versions remain.

In the cached current cohorts, C++ has 48 rivals: base time 42/49 fails, compact time 1/49 passes (both below 1024 KB). Java has 17 rivals: base time 5/18 passes but memory 15/18 fails; compact 388 KB uses time alone at 1/18 and passes. CPython has nine exact rivals, not all 19 current Python/PyPy entries. Third #11195186 (0.078 s/732 KB) gives time limit 0.093 s. All our Python versions are below 1024 KB: base 0.109 s fails despite ordinary rank 7/20, text compact 0.093 s and binary compact 0.062 s pass.

Go has no current-compiler rivals, but two Go 1.3 results after same-family fallback: base time 1/3 and memory 2/3 pass, compact 964 KB passes time alone at 1/3. Rust similarly falls back to one Rust 1.45 result; both sources below 1024 KB pass time at 1/2. Neither is peerless, and no individual qualitative override is needed. Paired Accepted IDs/time/memory, source bytes and existing table markers are unchanged.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1737_strings.cpp](1737_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.031 s | 232 KB | 11308913 |
| [1737_strings.go](1737_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1448 KB | 11289457 |
| [1737_strings.java](1737_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 3016 KB | 11308916 |
| [1737_strings.py](1737_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.109 s | 980 KB | 11308917 |
| [1737_strings.rs](1737_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.015 s | 328 KB | 11289460 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1737_strings_optimized.cpp](1737_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(output size) time; fixed 100006-byte output buffer | AC | 0.015 s | 172 KB | 11327410 |
| [1737_strings_optimized.go](1737_strings_optimized.go) | Go 1.14 x64 | strings | O(output size) | AC | 0.015 s | 964 KB | 11308824 |
| [1737_strings_optimized.java](1737_strings_optimized.java) | Java 1.8 | strings | O(output size) | AC | 0.093 s | 388 KB | 11308825 |
| [1737_strings_optimized.py](1737_strings_optimized.py) | Python 3.12 x64 | strings | O(output size) | AC | 0.093 s | 444 KB | 11308821 |
| [1737_strings_optimized.rs](1737_strings_optimized.rs) | Rust 1.75 x64 | strings | O(output size) | AC | 0.015 s | 196 KB | 11308826 |
| [1737_strings_implementation_optimized.py](1737_strings_implementation_optimized.py) | Python 3.12 x64 | strings, implementation | O(output size) | AC | 0.062 s | 736 KB | 11329036 |
