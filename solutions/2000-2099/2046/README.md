# 2046. Whole-word wrapping in a fixed timetable

[Timus 2046](https://acm.timus.ru/problem.aspx?space=1&num=2046) · difficulty 507 · implementation

Original problem by Oleg Dolgorukov, from the Ural Sport Programming Championship 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Draw a table with four lesson rows and three columns, in the order Tuesday, Thursday,
Saturday. Every cell has content width ten. Preserve name words and their
order; put one space between words on the same line. Place each next
word on that line if it fits, including the separating space, otherwise
start a new line. Never split a word. Align content at the top and left,
pad each line to ten characters, and fill unused cell lines with spaces.
A row's height is the maximum wrapped height of its cells, or one if all
are empty. Draw borders with `+` at corners/intersections, `-`
horizontally and `|` vertically. There are no extra headers.

## Input

Read `1≤n≤12` courses. Each course occupies two lines: its name, then a
day and a lesson number. A name has one to five words, separated by
exactly one space with no outside spaces. Each word has one to ten
uppercase or lowercase Latin letters. All names are different. The day
is `Tuesday`, `Thursday` or `Saturday`, and the lesson is `1..4`. No two
courses occupy the same slot. Time limit: 1 second; memory limit: 64 MB.

## Output

Print only the table. Exact text is checked, including every internal
padding space, line boundary and border position. Use a final newline. A
border is `+----------+----------+----------+`; every table line has 34
characters. If `H` is the sum of the four content-row heights, there are
`H+5` lines, at most 25.

## Checking

The local exact-mode runner ignores all trailing whitespace at the end of the complete output, then compares the remaining characters exactly. Internal padding, line breaks and border positions remain significant; this is not token comparison. Programs emit the canonical table with a final newline.

## Examples

```
6
Stone Music
Thursday 1
Copper Garden
Tuesday 4
Orbit
Saturday 1
Linear Art
Tuesday 1
Quiet Maps
Saturday 3
Ink
Thursday 4
```

```
+----------+----------+----------+
|Linear Art|Stone     |Orbit     |
|          |Music     |          |
+----------+----------+----------+
|          |          |          |
+----------+----------+----------+
|          |          |Quiet Maps|
+----------+----------+----------+
|Copper    |Ink       |          |
|Garden    |          |          |
+----------+----------+----------+
```

In the first lesson, Linear Art fills ten columns exactly, Stone Music wraps into two lines, and Orbit needs one. The second lesson is entirely empty but keeps one content line. Quiet Maps fits the Saturday cell of lesson three. Copper Garden wraps in lesson four beside Ink; all shorter or absent neighboring cells are padded to the same row height.

## Solution

Wrap each name separately. Keep a current line. If it is empty, put the
next word there. Otherwise append a space and the word when their total
length is at most ten; if not, finish the current line and begin another
with that word. Store the resulting lines in the cell indexed by lesson
minus one and the fixed day index.

After every processed word, all finished lines contain the longest
consecutive word prefix that fits from their starting word, and the
current line contains exactly the remaining processed words in order.
Appending a fitting word preserves this invariant. If it does not fit,
any line containing it after the current words would exceed width ten,
so starting a new line is precisely the required rule. Every word
individually fits, hence wrapping never overflows or loses a word.

For each lesson compute the maximum of one and its three cell heights.
Print that many content lines. At level `r`, each cell contributes its
line `r` if present, otherwise an empty string; pad with spaces to width
ten. This preserves the independently wrapped text and gives top/left
alignment. The chosen height fits every cell and leaves the required one
line for an entirely empty row. Printing a top border and a border after
each lesson places all five horizontal borders correctly. Unique slots
guarantee no course is overwritten.

Let `L` be the sum of name lengths, `C=3`, `W=10`, and `H≤20` the sum of
row heights. Time and space are `O(L+WCH)`, including buffered output;
streaming ports use less output storage. Here `L≤648` and output is at
most 875 bytes.

## Optimized solutions

C++ and Go keep the same greedy word wrapping, but render into fixed character cells. Four lessons, three days, at most five lines and width ten require only 600 padded characters. Row heights start at one and grow with wrapped names. Copy each word once into its final cell; reuse a 35-byte line and border for output. Words and padding share the cell array. Read full names as lines and preserve case, blank rows and every right-padding space. For L input bytes and B output bytes, time is O(L+B). The grid and line buffers have fixed size. C++ reads one name and writes one line at a time. Go reads from the standard handle into a 1024-byte input buffer and collects the output in at most 875 bytes before writing it. Java, Python and Rust reuse their admitted bases.

The Java, Python and Rust simple files already cover their fast positions; no copies are needed. All three use less than 1024 KB, so only time is required. Java #11328370 (0.093 s / 524 KB) has time rank 4/35. Python #11293472 (0.078 s / 536 KB) has eight exact CPython 3.12 rivals: the third #11073117 (0.078 s / 732 KB) gives the mandatory time cap 0.093 s. Rust #11293480 (0.015 s / 232 KB) has one exact Rust 1.75 rival #11025015 (0.031 s / 136 KB), giving cap 0.046 s. Both pass their prescribed reference/tick comparisons, rather than substituting family ranks. Their obsolete asterisks are removed. C++ base/optimized both have time 1/30 with memories 436/112 KB waived. Go has no current-version rivals and explicitly falls back to two Go 1.3 submissions: the base (0.031 s / 1112 KB), time 3/3 and memory 1/3, passes both ordinary top-ten checks; the optimized file (0.015 s / 276 KB), time 1/3, has memory waived. Older Go rivals do not create an exact Go 1.14 reference. All seven Accepted rows qualify under the shared [rating criteria](../../RATING_CRITERIA.md).

## Language notes

Original Go uses a scanner; new C++/Go read full name lines and use fixed padded cells. Preserve separator spaces when wrapping, the Tuesday/Thursday/Saturday order, blank rows, case and right padding. Java uses typed lists and a small builder, Rust owned strings, Python independent lists under CPython3.12.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2046_implementation.cpp](2046_implementation.cpp) | G++ 13.2 x64 | implementation | O(L+WCH) | AC | 0.015 s | 436 KB | 11293468 |
| [2046_implementation.go](2046_implementation.go) | Go 1.14 x64 | implementation | O(L+WCH) | AC | 0.031 s | 1112 KB | 11293471 |
| [2046_implementation.java](2046_implementation.java) | Java 1.8 | implementation | O(L+WCH) | AC | 0.093 s | 524 KB | 11328370 |
| [2046_implementation.py](2046_implementation.py) | Python 3.12 x64 | implementation | O(L+WCH) | AC | 0.078 s | 536 KB | 11293472 |
| [2046_implementation.rs](2046_implementation.rs) | Rust 1.75 x64 | implementation | O(L+WCH) | AC | 0.015 s | 232 KB | 11293480 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2046_implementation_optimized.cpp](2046_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(L+B) | AC | 0.015 s | 112 KB | 11315447 |
| [2046_implementation_optimized.go](2046_implementation_optimized.go) | Go 1.14 x64 | implementation | O(L+B) | AC | 0.015 s | 276 KB | 11315843 |
