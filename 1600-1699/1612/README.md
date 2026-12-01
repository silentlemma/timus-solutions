# 1612. Tram Forum

[Timus 1612](https://acm.timus.ru/problem.aspx?space=1&num=1612) · difficulty 152 · strings

Original problem by Alexander Ipatov, prepared by Denis Musin, from the Twelfth Ural Championship in Sports Programming, March 29, 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A forum message of at most 10000 characters, small Latin letters,
spaces, line breaks and the marks `. , - : ! ?`, is written by a tram
driver if the word `tram` occurs in it more often than `trolleybus`, by
a trolleybus driver if the other way round, and by a bus driver
otherwise. Words are runs of letters. Who wrote it?

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The message.

## Output

`Tram driver`, `Trolleybus driver` or `Bus driver`.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
tram? tramway, tram!
```

Output:

```
Tram driver
```

### Example 2

Input:

```
trolleybus-tram
trams trolleybus.
```

Output:

```
Trolleybus driver
```

### Example 3

Input:

```
tram:trolleybus
tramway trolleybuses!
```

Output:

```
Bus driver
```

## Solution

Split the message into words at every character that is not a letter,
count the words equal to `tram` and to `trolleybus`, and compare the
two counts: `O(n)`. The answers were compared with an independent
implementation on generated messages.

Pitfalls:

- only whole target words count: `trams`, `tramway` and `trolleybuses` are near misses in examples 2 and 3;
- marks also separate words, so `tram-tram` holds two trams and
  `tram,trolleybus` one of each (tests 06 and 07);
- equal counts, zero included, mean a bus driver.

## Optimized solutions

`1612_strings_optimized.go`. Recognize tram and trolleybus using two streaming word states. Only lowercase ASCII letters form a word; separators and EOF finalize it. Avoid the full input string and FieldsFunc token list, retaining the same whole-word semantics. O(I) time for I input bytes and constant auxiliary storage. Use bounded 256-byte input and 64-byte output buffers with Go 1.14 syscall.Read/Write, retrying EINTR and partial writes and handling zero-byte EOF. This removes fmt/bufio/os.File initialization overhead. Linux tests and Windows cross-builds establish functional/build checks; the paired memory figures below come from our own exact Windows judge Accepted. Preserve the readable teaching source.

Compared with `1612_strings.go`: time 0.031 s → 0.015 s; memory 1124 KB → 296 KB.

The optimized C++ solution collects a word in a fixed `char` array of
11 bytes instead of a `std::string`: only words of at most 10 letters,
the length of `trolleybus`, can match, so letters after the tenth are
only counted, not stored. It tests letters with a range check instead of
`islower`: [1612_strings_optimized.cpp](1612_strings_optimized.cpp).

The optimized Java solution reads the bytes from a 4 KB buffer instead
of collecting the whole message in a `StringBuilder` and splitting it
with a regular expression. For the current word it only keeps its length
and whether it is still a prefix of `tram` and of `trolleybus`, so no
word is ever stored: [1612_strings_optimized.java](1612_strings_optimized.java).

### Measured gains

The following C++ and Java reductions are historical paired observations against their listed bases, not a universal admission rule. All current optimized files have exact-source Accepted. Python #11328576 instead measures 0.078 s / 732 KB against base #11288253 at 0.093 s / 444 KB: time falls by about 16.13%, while memory increases by about 64.86%. It does not achieve a 30% reduction in either metric. It qualifies under the shared time-ranking rule because its memory is below 1024 KB. A reduction percentage or one noisy timing tick is not a portable speed guarantee. Base sources are retained.

- `1612_strings_optimized.cpp`: time reduction +0.00%; memory reduction
  +56.41%; base: `1612_strings.cpp`.

- `1612_strings_optimized.java`: time reduction +14.68%; memory
  reduction +51.90%; base: `1612_strings.java`.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1612_strings_optimized.py`. Use a byte translation table to separate ASCII words instead of regular expressions, preserving the original word boundaries. The standalone program flushes both output streams before os._exit(0), avoiding interpreter teardown after the complete answer has been written. This changes process shutdown, not the mathematical algorithm; the simple version remains available.

Accepted #11328576 (Python 3.12 x64): **0.078 s / 732 KB**. Archived comparison: `1612_strings.py` (Python 3.12 x64) — 0.093 s / 444 KB (#11288253).

## Language notes

Let I be the number of ASCII input bytes (n in the O(n) table rows), L the longest word and W the number of words. Every version takes O(I) time, including finalizing the last word at EOF. Teaching C++ streams the input but retains one growing std::string: O(L) auxiliary storage and capacity up to the longest word, even after clear(). Optimized C++ stores at most ten letters in an 11-byte array and tracks the full length, so its auxiliary storage is O(1), even for a 10000-letter nonmatching word.

Teaching Go keeps all input plus its string conversion and FieldsFunc slice of W substrings, O(I+W) space. Teaching Java retains StringBuilder, the copied String and regex split results, O(I+W) space. Teaching Python stores the regex findall word list, O(I+W); its optimized translation version still reads the whole input and allocates a translated byte string and split word list, also O(I+W), plus the 256-byte table. Byte translation and os._exit change constants/shutdown, not this space bound. Rust keeps the complete input String, O(I), but its split iterator borrows slices without a collected token vector, using O(1) scan state.

Optimized Go uses 256-byte input and 64-byte output buffers plus two prefix flags and a length counter; optimized Java uses a 4096-byte input buffer with the same recognition state. Both have O(1) auxiliary storage. Only exact ASCII words match; longer words remain nonmatches, separators reset recognition, and EOF completes a word without a final newline. The new buffer-edge tests exercise 256/4096-byte boundaries.

The archived 2026-10-31 note recorded Go/Rust base coverage. In the current cached audit C++, Go, Python and Rust bases qualify; Java uses its optimized stream implementation, and every optimized row qualifies. Apply the shared [rating criteria](../../RATING_CRITERIA.md), excluding memory when it is strictly below 1024 KB; teaching Go at 1124 KB still compares both metrics. No separate 30% admission rule is used. All sources, meaningful comments and paired compiler/Accepted/time/memory metadata are unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1612_strings.cpp](1612_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 156 KB | 11288250 |
| [1612_strings.go](1612_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1124 KB | 11288251 |
| [1612_strings.java](1612_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 840 KB | 11288255 |
| [1612_strings.py](1612_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.093 s | 444 KB | 11288253 |
| [1612_strings.rs](1612_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.015 s | 232 KB | 11288257 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1612_strings_optimized.cpp](1612_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 68 KB | 11305846 |
| [1612_strings_optimized.java](1612_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 404 KB | 11305849 |
| [1612_strings_optimized.go](1612_strings_optimized.go) | Go 1.14 x64 | strings | O(I) time; O(1) space | AC | 0.015 s | 296 KB | 11328278 |
| [1612_strings_optimized.py](1612_strings_optimized.py) | Python 3.12 x64 | strings | O(n) | AC | 0.078 s | 732 KB | 11328576 |
