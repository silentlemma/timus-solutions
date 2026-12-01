# 1685. Orthography

[Timus 1685](https://acm.timus.ru/problem.aspx?space=1&num=1685) · difficulty 184 · strings

Original problem by Eugene Krokhalev, from the Tenth Ural State University Open Personal Contest, February 28, 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A text is encoded by writing its middle character (number (1 + n) div 2
of n), then encoding the part to its left, then the part to its right.
Given the encoded line, restore the text.

Time limit: 0.5 seconds. Memory limit: 64 MB. The length n can be zero; for an even nonempty range choose its lower middle.

## Input

One line of at most 20000 characters: Latin letters, spaces and
punctuation.

## Output

Write the original text followed by a newline, including for an empty line. Preserve all original spaces, including at both ends.

## Checking

The manifest uses `judging: exact`, implemented as `output.rstrip() == expected.rstrip()`. Leading and internal spaces, case and punctuation are compared, but all final whitespace is ignored: missing decoded trailing spaces or the required final newline can escape this check. They remain requirements of the problem. Separate byte-for-byte local round-trip tests check both. The two displayed examples are our own; the former examples are retained as tests 10 and 11.

## Examples

### Example 1

Input:

```
 aRed iths!
```

Output:

```
Read  this!
```

### Example 2

Input:

```
   A,!B  
```

Output:

```
  A, B!  
```

## Solution

The encoding visits the positions of the text in a fixed order: the
middle of a range, then the left range, then the right one. That order
depends only on n, so replay it and put the i-th encoded character at
the i-th visited position. With 0-based ranges lo..hi the middle is
(lo + hi) div 2. An explicit stack replaces the recursion, though its
depth is only about log n. `O(n)`.

Auxiliary space: input and output occupy O(n) character storage. The pending ranges in the teaching stack occupy O(log(n+1)+1) entries, not O(n): right siblings are pending along one balanced root-to-leaf path. Empty ranges are also pushed, so `2n+1` ranges are processed overall, without all being live together. C++ uses a vector of integer pairs; Go uses pairs of native ints; Rust uses i64 pairs. Python also has n output-list references and the joined output string. Java allocates `2n+1` small int[] range objects over the whole run, while only logarithmically many are pending, plus its input/output character storage and final String. Rust `String::from_utf8` consumes the output Vec rather than requiring a second payload copy. All teaching versions take O(n) time and O(n+1) total auxiliary space, allowing the empty case.

Pitfalls:

- the line may begin or end with spaces, which are characters of the
  text: strip only the line break;
- the text may hold several spaces in a row (test 05).

Separate local checks encode known plaintext independently and compare the decoder output byte for byte, including spaces and the final newline.

## Optimized solutions

The optimized C++ solution reads the line with `fgets` into a static
buffer of 20003 bytes, enough for 20000 characters, a carriage return, a
line feed and the terminating zero, and fills a static output array of
20000 bytes printed with `fwrite`, instead of `std::string` and
`iostream`. It replays the order with plain recursion over half-open
ranges instead of a vector of pairs, since the depth is at most about
15 for 20000 characters: [1685_strings_optimized.cpp](1685_strings_optimized.cpp).

The optimized Java solution replays the order with plain recursion over
half-open ranges, at most about 15 levels deep for 20000 characters,
instead of an `ArrayDeque` that allocates two `int[]` ranges for every
character: [1685_strings_optimized.java](1685_strings_optimized.java).

For n≤20000 the balanced recursive implementations use at most 16 simultaneously active calls including an empty base call. C++ always reserves 20003+20000=40003 static payload bytes, even for a short line, plus O(log(n+1)+1) call frames and stdio storage. Java retains an input String and an n-character output array plus these recursive frames; println(char[]) avoids explicitly constructing a new output String. Rust always reserves two 20000-byte automatic arrays (40000 payload bytes) plus recursive frames. These fixed capacities follow the stated maximum and differ from actual-length dynamic storage. Every version preserves spaces and appends a newline.

### Measured gains

The following paired measurements document historical resource differences; they do not define current admission criteria. The simple sources remain. A negative reduction means increased cost. Current coverage is explained below.

- `1685_strings_optimized.cpp`: time reduction +0.00%; memory reduction
  +71.13%; base: `1685_strings.cpp`.

- `1685_strings_optimized.java`: time reduction +14.68%; memory
  reduction +60.05%; base: `1685_strings.java`.

`1685_strings_optimized.rs`. Keep one encoded line and replay middle-left-right decoding with balanced recursion over output slices. Preserve leading/trailing spaces; discard only CR/LF. Two fixed arrays of 20000 bytes replace the String, dynamic output and explicit range stack. Each character is visited once: O(n) time. Explicit storage is 40000 bytes plus O(log(n+1)) recursive frames; the statement bound justifies both fixed capacities. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

Compared with `1685_strings.rs`: time 0.062 s → 0.046 s; memory 248 KB → 88 KB.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): no separate first-place or 30% improvement admission. All displayed runs except Go and teaching Java use less than 1024 KB and compare time alone. C++ teaching and optimized versions both qualify (time 1/68). Java is covered by its recursive alternative (time 4/125); teaching Java misses the joint ranking target but remains for correctness and clarity.

Go has two exact-version rivals: the second, #10517455 (0.031 s / 1292 KB), sets limits 0.046 s / 1485.80 KB; our 0.031 s / 1228 KB passes both. CPython has eight exact-version rivals: third #11125646 (0.078 s / 832 KB) sets time limit 0.093 s; our 0.078 s / 536 KB passes time alone. Ordinary top-ten rank cannot replace either sparse comparison. Rust has no current-version rival, but three older-version rivals after same-language fallback; both Rust versions pass ordinary time rank 4/4, rather than an empty-cohort or improvement exception. Teaching C++/Go/Python/Rust can therefore cover without duplicate optimized files; distinct existing alternatives remain. All Accepted/compiler/time/memory pairs and markers are preserved.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1685_strings.cpp](1685_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 388 KB | 11288861 |
| [1685_strings.go](1685_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1228 KB | 11288862 |
| [1685_strings.java](1685_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 1672 KB | 11288864 |
| [1685_strings.py](1685_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.078 s | 536 KB | 11288863 |
| [1685_strings.rs](1685_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.062 s | 248 KB | 11288865 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1685_strings_optimized.cpp](1685_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 112 KB | 11307312 |
| [1685_strings_optimized.java](1685_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 668 KB | 11307316 |
| [1685_strings_optimized.rs](1685_strings_optimized.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.046 s | 88 KB | 11325106 |
