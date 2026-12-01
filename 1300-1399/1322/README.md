# 1322. Spy

[Timus 1322](https://acm.timus.ru/problem.aspx?space=1&num=1322) · difficulty 179 · strings

Original problem: idea by Alexander Klepinin, prepared by Alexander Klepinin and Stanislav Vasiliev, from the Eighth Ural Team Student Programming Championship, Yekaterinburg, March 11–16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

An encoder takes a text of up to 100 000 characters, writes all its
cyclic rotations, sorts them and outputs the last column of the sorted
table together with the number K of the row that holds the original
text. Given K and the last column, recover the text. The characters are
letters and the underscore, ordered as A to Z, then `_`, then a to z.

Time limit: 0.25 seconds. Memory limit: 64 MB.

## Input

Integer K on the first line and a last-column string of length n on
the second, 1 ≤ K ≤ n ≤ 100000. Rows are numbered from 1 in increasing
lexicographic order. The input is guaranteed to be a valid output of
the described encoder; for equal periodic rows any matching row may
identify the same original text.

## Output

The original text.

## Checking

Token comparison (`judging: tokens` in `tests/tests.json`): exactly
one decoded message token, preserving case and underscores. The
requested output is one line; surrounding whitespace is insignificant.

## Examples

### Example 1

Input:

```
2
_toCocCa
```

Output:

```
Coco_Cat
```

## Solution

This is the inverse of the Burrows–Wheeler transform. The rows that end
with a character c turn into the rows that begin with c when c is moved
from the end to the front, and this keeps their order. The rows that
begin with c are sorted by what follows c, and that is exactly how the
rows ending with c are sorted. So the j-th row ending with c is the
j-th row beginning with c, rotated by one.

Sort the positions of the last column stably by character; call the
result order. Row order[j] then ends with the j-th character of the
sorted column, the one row j begins with, and row order[j] is row j
shifted left by one: the rotation that starts one character later.
Starting from row K and following order n times visits the rotations
starting at the second, third, … character of the text, and the last
character of each is the character just before its start, so the text
comes out in order. The given order of characters is their ASCII order,
so a counting sort over 128 codes does the stable sort in `O(n)` time.
Only simple Python uses its built-in stable comparison sort,
giving `O(n log n)` worst-case time. Counting-sort versions, including
optimized Python, take `O(n+128)` arithmetic time. Dynamic versions
use linear extra storage; fixed-capacity buffers are detailed below.

Pitfalls:

- for a periodic text several rows are equal and K may point at any of
  them; all lead to the same text (test 04);
- the capitals come before the underscore and the small letters after
  it (test 05);
- the sort must be stable, or equal characters get mixed up;
- the time limit is 0.25 seconds, so use buffered input and output.

Both actual Python main functions are checked on small encoded texts
against direct sorted rotations and full-table iterative inversion,
including equal periodic rows. For every stored/generated answer an
independent suffix-array forward encoder on doubled decoded text
reproduces the last column and confirms that row K is the message.
All language outputs are checked against these certified messages.

## Optimized solutions

The optimized C++ solution packs into each entry of `order` the
character its row ends with: the low 7 bits hold the character code,
below 128, and the bits above hold the row, below 100 000 < 2^17, so an
entry fits in 32 bits. Following the rows then reads one array instead
of two, and each character is printed with `putchar` right away instead
of building the text in a string. The column is read with `scanf` into a
static buffer of 100 001 bytes instead of `iostream` and `std::string`:
{1322_strings_optimized.cpp}.

The optimized Java solution packs into each entry of `order` the
character its row ends with: the low 7 bits hold the character code,
below 128, and the bits above hold the row, below 100 000 < 2^17, so an
entry fits in an `int`. Following the rows then reads one array instead
of two, and each character goes straight to a `BufferedOutputStream`
instead of into a `char` array and a `String`. The column is read byte
by byte from 4 KB blocks into a `byte` array of 100 000 entries, instead
of collecting the lines in a `StringBuilder` and copying them into
`char` arrays: {1322_strings_optimized.java}.

The optimized Python solution replaces the built-in `sorted` with a
counting sort over the 128 codes and stores `order` in an `array("I")`
of 32-bit entries instead of a list of Python integers. Each entry also
holds the character its row ends with: the low 7 bits hold the character
code, below 128, and the bits above hold the row, below 100 000 < 2^17,
so an entry fits in 32 bits. The text is built in a `bytearray` instead
of a list of one-character strings. The counting sort is a loop in
Python, slower than `sorted`, so the gain is mostly in memory:
{1322_strings_optimized.py}.

### Measured gains

Each optimized version has Accepted and reduces time or memory by at
least 30% against the base version in the same language. The base
sources are retained. Negative reduction means increased cost. The
asterisk concerns the rating target only.

- `1322_strings_optimized.cpp`: time reduction +93.33%; memory reduction
  +43.24%; base: `1322_strings.cpp`.

- `1322_strings_optimized.java`: time reduction +0.00%; memory reduction
  +70.69%; base: `1322_strings.java`.

- `1322_strings_optimized.py`: time reduction -39.74%; memory reduction
  +84.08%; base: `1322_strings.py`.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1322_strings_implementation_optimized.rs`. Read tokens through a bounded native byte buffer; short tokens stay inline and only long tokens allocate spill storage. Decimal conversion retains the signed bounds without keeping the full command input. The C entry calls the solver directly and flushes Rust output before returning; the archived ordinary-entry implementation remains available.

Accepted #11328949 (Rust 1.75 x64): **0.015 s / 620 KB**. Archived comparison: `1322_strings.rs` (Rust 1.75 x64) — 0.031 s / 1108 KB (#11284957).

## Language notes

- The preceding comparison-sort note applies to simple Python only.
  All other files use stable counting sort. Simple Python/Rust retain
  full input; simple Java collects lines into StringBuilder before
  tokenizing. Simple C++/Go read buffered tokens.
- Optimized C++ uses scanf and static last/order arrays sized for
  C=100000; optimized Java reads 4096-byte blocks, keeps a C-byte last
  array and an n-entry packed order, and streams buffered output.
  Optimized Python still reads/splits all input, then uses array("I")
  and a bytearray. Native-entry Rust streams tokens through 4096 bytes,
  but retains the last-column token (long tokens spill), an order Vec
  and the full decoded output; it is not a constant-space decoder.
- For input bytes I and bounded buffers B, dynamic simple versions
  and optimized Python use `O(I+n+128+B)` peak space. Native Rust uses
  `O(n+128+B)` for ordinary bounded-width K and the required column.
  Fixed optimized C++ reserves `O(C+128+B)`; Java `O(C+n+128+B)`.
  The required input/output byte work adds `O(I+n)` time.

Only the native-entry Rust token-buffer size was extracted into
`INLINE_TOKEN_BYTES`; its value and algorithm are unchanged. Accepted
#11328949 describes the previous exact bytes. The constant-only
revision awaits its own Accepted in the next large batch.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1322_strings.cpp](1322_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 1036 KB | 11284953 |
| [1322_strings.go](1322_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.015 s | 2624 KB | 11284954 |
| [1322_strings.java](1322_strings.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 3152 KB | 11284956 |
| [1322_strings.py](1322_strings.py) | Python 3.12 x64 | strings | O(n log n) | AC | 0.078 s | 6308 KB | 11284955 |
| [1322_strings.rs](1322_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 1108 KB | 11284957 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1322_strings_optimized.cpp](1322_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.001 s | 588 KB | 11307290 |
| [1322_strings_optimized.java](1322_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 924 KB | 11307302 |
| [1322_strings_optimized.py](1322_strings_optimized.py) \* | Python 3.12 x64 | strings | O(n) | AC | 0.109 s | 1004 KB | 11307297 |
| [1322_strings_implementation_optimized.rs](1322_strings_implementation_optimized.rs) | Rust 1.75 x64 | strings, implementation | O(n) | AC | 0.015 s | 620 KB | 11331105 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
