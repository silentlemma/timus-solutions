# 1423. String Tale

[Timus 1423](https://acm.timus.ru/problem.aspx?space=1&num=1423) · difficulty 170 · strings

Original problem by Nikita Rybak, Ilya Grebnov and Dmitry Kovalioff, from Timus Top Coders: First Challenge.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Strings S and T have the same length N (1 ≤ N ≤ 250 000) and consist of
characters with codes from 33 to 255. One cyclic shift moves the last
character of a string to the front. Print a number X (0 ≤ X < N) such
that X shifts turn S into T, or −1 if there is none; any X will do.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Line 1 contains N (1≤N≤250000), line 2 exactly N bytes of S, and line 3 exactly N bytes of T. String bytes have values 33..255; preserve them as bytes, not UTF-8 characters or Unicode whitespace-separated text.

## Output

X or −1.

## Checking

The repository uses a semantic checker and accepts any output satisfying these conditions. The repository checker requires exactly one integer. It accepts-1 exactly when the stored reference says no rotation exists. Otherwise any X in [0,N) is valid if moving the last X bytes of S to the front yields T; it does not require the smallest shift.

## Examples

### Example 1

Input:

```
11
abracadabra
racadabraab
```

Output:

```
9
```

In the example, 9 shifts turn "abracadabra" into "racadabraab".

## Solution

X shifts to the right equal N − X shifts to the left, and the left
shifts of S by k are exactly the substrings of length N of S + S that
start at k < N. So find T in S + S: if it starts at position k, the
answer is (N − k) mod N, and if it does not occur, −1. The search is
Knuth–Morris–Pratt with the prefix function of T, run over S + S
without its last character; Python's built-in search of bytes is also
linear here. `O(N)`.

Pitfalls:

- a periodic S has several answers, so the tests use a checker
  (test 04);
- characters above 127 must be read as raw bytes; some readers decode
  them or even take code 160 for a space (test 05, gen3);
- a naive substring search can take quadratic time on strings of one
  repeated letter (gen2).

## Optimized solutions

`1423_strings_optimized.py`. Keep exact binary substring search in S+S. If T occurs at left offset p, return right shift (N−p) mod N; otherwise return −1. Any valid shift is accepted, including periodic strings. Read and split the complete binary input, search with bytes.find, and write the short answer before os._exit(0). O(N) bytes are retained. Time is linear input/output plus the runtime substring search, with no Python-level character scan. This CPython receipt now ranks first in both metrics; its 1592 KB still exceed the retained teaching base’s 1372 KB.

Exact-source Python 3.12 x64 Accepted #11327848: 0.062 s / 1592 KB. Saved 2026-11-20 compiler-cohort ranks, time then memory: 1/55; 1/55. Strict admission uses both time and memory at 1024 KB or above: top ten or top 15%, ties share rank and percentage cutoff rounds up. Both metrics rank first; no asterisk. The preserved previous variant has its own paired receipt #11325463 (Python 3.12 x64): 0.093 s / 1592 KB; do not mix measurements or runtimes. All teaching sources remain unchanged.

- `1423_strings_optimized.py`: 0.062 s / 1592 KB; retained teaching base `1423_strings.py`: 0.109 s / 1372 KB.

`1423_strings_optimized.java`. Keep byte KMP and the right-rotation answer. Read each of the two fixed-length words directly into its final N-byte array using a 4096-byte input buffer; no whole-input copy or decoded char array is retained. An int prefix array and a wrapping cursor over the first word replace modulo in the virtual doubled-text scan. Byte equality preserves all allowed values 33…255. Time O(N), space O(N); the readable string version remains.

Exact-source Java 1.8 Accepted #11326951: 0.109 s / 1920 KB. Saved current-Java comparison, 2026-11-20: time rank 2/99, memory rank 1/99. Memory is at least 1024 KB, so both strict metrics are required and pass.

- `1423_strings_optimized.java`: 0.109 s / 1920 KB; retained teaching base `1423_strings.java`: 0.156 s / 5744 KB; time change -30.1%; memory change -66.6%.

`1423_strings_optimized.rs`. Keep byte-based KMP and the same right-rotation index. Store prefix lengths in u32 and scan chained slices s followed by s without its last byte, replacing modulo on every text position without allocating a doubled string. Byte tokens preserve characters 33…255. O(N) time and space; direct output replaces Rust formatting.

Compared with `1423_strings.rs`: time 0.031 s → 0.031 s; memory 3052 KB → 1 804 KB.

The optimized C++ solution stores the prefix function in 18-bit fields
packed into an array of 32-bit words, since every value is below
N ≤ 250 000 < 2^18, and reads a field from two neighbouring words at
once; this costs a few shifts per access but takes about 0.56 MB instead
of 1 MB for `int` values. It also scans S twice instead of building S +
S, and reads S and T with `scanf` into two static buffers of
250 001 bytes instead of `std::string` with `cin`:
{1423_strings_optimized.cpp}.

The optimized Go solution keeps the prefix function in `int32` values
instead of 8-byte `int`, since every value is below N ≤ 250 000, and
reads S and T straight into byte arrays of exactly N bytes with
`io.ReadFull`, relying on both strings having length N, instead of
reading the whole input and splitting it into fields:
{1423_strings_optimized.go}.

### Measured gains

The reductions below are historical paired observations, not a resource-improvement admission rule. Keep the simple sources and raw Accepted time/memory pairs. Negative reduction means increased cost; a star concerns current numeric qualification only.

- `1423_strings_optimized.cpp`: time reduction -106.67%; memory
  reduction +40.82%; base: `1423_strings.cpp`.

- `1423_strings_optimized.go`: time reduction +0.00%; memory reduction
  +40.39%; base: `1423_strings.go`.

## Language notes

Simple C++/Go/Java/Rust KMP retains input strings and N prefix-function entries, O(N) auxiliary storage; Python instead retains binary tokens and the temporary doubled byte string S+S, also O(N). Whole-input readers additionally retain I input bytes. Packed C++ prefixes and 32-bit Go/Rust entries reduce constants, not the O(N) space bound. Optimized Java reads directly into final byte arrays, while Python still uses bytes.find rather than a Python-level KMP table.

Shared [criteria](../../RATING_CRITERIA.md) ignore memory only strictly below 1024 KB. Exclude rival times below 0.015 s and floor only our time. Ordinary samples use top ten or top 15% with ties and upward-rounded cutoff; exact-compiler small samples use their reference/jitter rule. There is no first-place or 30%-improvement exception.

Cached C++ simple passes time 1/123 and memory 10/123; packed C++ time 46/123 fails, so its star remains and the simple file covers the fast role. Go’s two exact rivals give limits 0.046 s / 10423.60 KB, passed by both versions. Java optimized passes both 2/99 and 1/99; simple time 47/99 fails. Python optimized passes both 1/55, while simple time 20/55 fails. Rust has no current-compiler rival and uses two eligible older Rust results as same-language fallback; both versions pass both ranks 2/3. All paired measurements remain attached to their own Accepted source.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1423_strings.cpp](1423_strings.cpp) | G++ 13.2 x64 | strings | O(N) | AC | 0.015 s | 1940 KB | 11286160 |
| [1423_strings.go](1423_strings.go) | Go 1.14 x64 | strings | O(N) | AC | 0.031 s | 4268 KB | 11286161 |
| [1423_strings.java](1423_strings.java) | Java 1.8 | strings | O(N) | AC | 0.156 s | 5744 KB | 11307252 |
| [1423_strings.py](1423_strings.py) | Python 3.12 x64 | strings | O(N) | AC | 0.109 s | 1372 KB | 11286163 |
| [1423_strings.rs](1423_strings.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.031 s | 3052 KB | 11286168 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1423_strings_optimized.cpp](1423_strings_optimized.cpp) \* | G++ 13.2 x64 | strings | O(N) | AC | 0.031 s | 1148 KB | 11307257 |
| [1423_strings_optimized.go](1423_strings_optimized.go) | Go 1.14 x64 | strings | O(N) | AC | 0.031 s | 2544 KB | 11307255 |
| [1423_strings_optimized.java](1423_strings_optimized.java) | Java 1.8 | strings | O(N) | AC | 0.109 s | 1920 KB | 11326951 |
| [1423_strings_optimized.py](1423_strings_optimized.py) | Python 3.12 x64 | strings | Linear I/O plus runtime substring search; O(N) bytes | AC | 0.062 s | 1592 KB | 11327848 |
| [1423_strings_optimized.rs](1423_strings_optimized.rs) | Rust 1.75 x64 | strings | O(N) time; O(N) space | AC | 0.031 s | 1804 KB | 11325527 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
