# 1732. Ministry of Truth

[Timus 1732](https://acm.timus.ru/problem.aspx?space=1&num=1732) · difficulty 558 · strings

Original problem by Alex Samsonov (prepared by Dmitry Ivankov), from the XIV Open USU Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 1.0 second. Memory limit: 64 MB.

Erase some letters of a saying, each erased letter turning into a
space, so that it reads as another given saying once runs of spaces
are squeezed into one and the ends are trimmed. Show which letters to
erase.

## Input

The source saying and the wanted one, each up to 100 000 characters:
words of Latin letters separated by single spaces. The two differ.

## Output

The source with the erased letters replaced by `_`, or
`I HAVE FAILED!!!` if it cannot be done. Any fitting answer is
accepted.

## Checking

The semantic checker reads the first output line without trimming its content. A successful answer must have exactly the source length, preserve every original space and either preserve each letter or replace it with an underscore. Replacing underscores with spaces and squeezing/trimming spaces must yield the target, with case preserved. Any valid masking is accepted. For an impossible case, the first line must be exactly I HAVE FAILED!!!; impossibility is taken from the stored/generated reference answer. Extra nonempty output lines now fail for both success and failure; blank trailing lines are ignored, LF/CRLF and no final newline are supported. This checker validates the transformation rather than comparing one particular successful masking.

## Examples

### Example 1

Input:

```
ABxCD red Blue
AB CD Blue
```

Output:

```
AB_CD ___ Blue
```

### Example 2

Input:

```
AbCd
Ab Cd
```

Output:

```
I HAVE FAILED!!!
```

## Solution

Each wanted word must be a run of letters inside one source word, and
two wanted words inside the same source word need at least one erased
letter between them. Spaces of the source cannot be removed, so a
wanted word never spans two source words.

Go through the source words in order and place the wanted words
greedily: each one at its earliest occurrence in the current word, at
least two positions after the end of the previous one there. If it
does not occur in what is left of the word, move on to the next word.
An earliest placement leaves the most room for what follows, so if the
greedy runs out of source words, nothing can work. Every letter not
kept becomes `_`.

Searching with a library `find` can be quadratic, for example a word of
100 000 a's against a wanted word of a's ending in b. The search runs
on the prefix function of the current wanted word instead, which is
rebuilt only when that word changes, and every search starts where the
last one stopped, so each source letter is scanned once. `O(L)`.

Let L=|source|+|target| and W be the longest target word. The simple implementations retain the input, target-word references/copies, a keep mask and output, so their auxiliary space is O(L), not O(1); the current prefix table is O(W). The KMP implementations take O(L) time in total: prefix lengths sum to at most |target|, scanning indices only advance, and erased gaps are disjoint. Optimized C++/Go/Rust/Java remove the keep mask and edit the source in place; they still store input and O(W) reusable prefix data, hence O(L) total storage. Java explicitly reserves 2·(100000+2) input bytes even for shorter lines, enough for two maximal CRLF lines. Python keeps a translated bytearray and restores matches, also O(L) space. Its library search is specific to [CPython 3.12](https://github.com/python/cpython/blob/v3.12.0/Objects/stringlib/fastsearch.h), whose long-case forward search has Two-Way/adaptive fallback; the generic naive-find warning is not a claim that this optimized CPython search is quadratic.

In our first example, erasing x separates AB from CD and erasing red removes the middle word. In the second, Ab and Cd are adjacent: no letter can be erased between them to create the required separator.

Pitfalls:

- `abab` cannot become `ab ab`: the space has to come from an erased
  letter, and for the same reason `AbCd` cannot give
  `Ab Cd` in the second example;
- letters are case sensitive;
- a wanted word may not join two source words: `to Me` never gives
  `toMe`.

Independent short-input testing enumerates every legal erasure mask and compares feasibility and output semantics, rather than requiring a particular masking. Long native tests exercise repeated prefixes, many short words, mixed case and both maximal input lines. Local tests support correctness; Accepted timing remains separate.

## Optimized solutions

The Python variant searches the entire byte string using CPython’s substring search. A word
cannot match across an original space. After a match, skipping one byte leaves a separator
before the next match. The output starts with every letter erased, then restores each
matched span. The search advances through the input and the buffer uses O(L) memory.
Submission 11316946 took 0.093 s and 2168 KB versus 0.156 s and 6212 KB for the base.

The C++ variant runs KMP over the full source. An original space breaks any partial word
match. It reuses the prefix table for successive target words and masks each gap directly in
the source string. Both passes together take O(L) time and O(L) memory. Submission 11316951
took 0.031 s and 1000 KB, down from 0.046 s and 2660 KB.

Rust runs KMP over one input byte buffer and erases the gaps in place. It reuses a 32-bit prefix table and writes the resulting slice directly. Submission 11317256 took 0.031 s and used 1096 KB, versus 0.046 s and 2188 KB for the base.

Go also edits the source in place and grows the reusable 32-bit prefix table only when necessary. Submission 11317266 took 0.031 s and used 1836 KB, versus 0.031 s and 3248 KB for the base.

Java uses one byte buffer for both input lines, erases gaps in place, and reuses the KMP prefix table. Submission 11317268 took 0.125 s and used 1036 KB, versus 0.125 s and 6420 KB for the base.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11318250 · Java 1.8 №11318255 · Rust 1.75 x64 №11318260.

## Language notes

The shared [criteria](../../RATING_CRITERIA.md) apply to all five families, including time alone for our memory below 1024 KB. Paired Accepted measurements remain attached to their exact sources. C++ compact #11316951 uses 1000 KB versus the current simple #11318250 at 2660 KB, a 1660 KB decrease; the old 2676 KB prose did not match that base. Go and Java have tied displayed times, and one-tick C++/Rust differences alone are not reliable speedup evidence. All simple versions remain.

In the cached cohorts, C++ has 28 current rivals: the simple source fails time at 16/29, while the 1000 KB compact source passes time alone at 10/29. Java has 11 current rivals, so ordinary ranks apply: both time 2/12, base memory 4/12 and compact memory 1/12 pass. Go has no current-compiler rivals but one Go 1.3 result after same-family fallback; both sources are 1/2 in both applicable metrics and pass. Do not describe Go as peerless.

CPython has five exact rivals; third #11150346 (0.125 s/9160 KB) gives limits 0.14375 s/10534 KB. The simple 0.156 s/6212 KB fails time; compact 0.093 s/2168 KB passes both. Ordinary 5/6 for the base does not override that sparse comparison. Rust has no eligible foreign results even after fallback: numerical rank is unknown, with an individual source-bound qualitative approval for the unchanged compact source against unchanged Accepted compact C++. Its existing star remains an unknown-ranking marker, not a measured failure. The private review is revalidated for the current contract. Tables, IDs, compilers, verdicts and measurement pairs are unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1732_strings.cpp](1732_strings.cpp) | G++ 13.2 x64 | strings | O(L) | AC | 0.046 s | 2660 KB | 11318250 |
| [1732_strings.go](1732_strings.go) | Go 1.14 x64 | strings | O(L) | AC | 0.031 s | 3248 KB | 11322033 |
| [1732_strings.java](1732_strings.java) | Java 1.8 | strings | O(L) | AC | 0.125 s | 6420 KB | 11318255 |
| [1732_strings.py](1732_strings.py) | Python 3.12 x64 | strings | O(L) | AC | 0.156 s | 6212 KB | 11322034 |
| [1732_strings.rs](1732_strings.rs) | Rust 1.75 x64 | strings | O(L) | AC | 0.046 s | 2188 KB | 11318260 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1732_strings_optimized.cpp](1732_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(L) | AC | 0.031 s | 1000 KB | 11316951 |
| [1732_strings_optimized.go](1732_strings_optimized.go) | Go 1.14 x64 | strings | O(L) | AC | 0.031 s | 1836 KB | 11317266 |
| [1732_strings_optimized.java](1732_strings_optimized.java) | Java 1.8 | strings | O(L) | AC | 0.125 s | 1036 KB | 11317268 |
| [1732_strings_optimized.py](1732_strings_optimized.py) | Python 3.12 x64 | strings | O(L) | AC | 0.093 s | 2168 KB | 11316946 |
| [1732_strings_optimized.rs](1732_strings_optimized.rs) \* | Rust 1.75 x64 | strings | O(L) | AC | 0.031 s | 1096 KB | 11317256 |

\* Rust has unknown numerical ranking and separate individual qualitative approval; the existing marker is retained.
