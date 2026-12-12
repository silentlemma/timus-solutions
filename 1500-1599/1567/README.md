# 1567. Keypad Typing Cost

[Timus 1567](https://acm.timus.ru/problem.aspx?space=1&num=1567) · difficulty 41 · implementation

Original problem by Denis Musin, from the Twelfth Ural State University Programming Championship, October 6, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A message of at most 1000 characters is typed on a phone without
predictive input. Each key press costs one rouble. A character costs
as many presses as its place on its key:

| key | characters |
|-----|------------|
| 1 | a b c |
| 2 | d e f |
| 3 | g h i |
| 4 | j k l |
| 5 | m n o |
| 6 | p q r |
| 7 | s t u |
| 8 | v w x |
| 9 | y z |
| 0 | . , ! |
| # | space |

The slogan holds lowercase words, spaces, commas, points and
exclamation marks. Print its price.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The slogan on one line.

## Output

The number of presses.

## Checking

Repository tests compare the complete output after stripping trailing whitespace only. Print one integer price; leading whitespace, changed internal text and extra tokens remain significant. Spaces in the input slogan cost a press and must not be trimmed; this is independent of output whitespace handling.

## Examples

### Example 1

Input:

```
az, !  cab
```

Output:

```
17
```

## Solution

A table maps every character to its place on its key, counted from 1,
and the answer is the sum over the line. The line is read whole, since
spaces cost a press too. `O(n)`.

Pitfalls:

- the key 9 holds only y and z, so z costs 2 (test 03);
- the space is a character of its own on the key #, one press each,
  also when two spaces stand together (test 05);
- reading word by word loses the spaces.

For L slogan characters, summation is O(L); fixed key groups or 256-entry maps use O(1) storage and the accumulator is bounded by 3000. Sources that read the line retain O(L) input.

Storage facts for the retained implementations, including input and output: C++/Go/Java/Python (basic): `O(L)`; Rust (basic): `O(I)`; C++/Go (separate retained alternative): `O(1)`; Python (separate retained alternative): `O(L)`. Here I denotes input bytes; N is the character count, L the stored line length and B bounded I/O storage. Bounded canonical fields can make these input terms constant. The mathematical algorithm and the time bounds in the solution tables are unchanged.

## Optimized solutions

optimized Python implementation derives a 256-byte weight map from the keypad groups. The simple source already builds a dictionary and sums one lookup per character; it does not count the whole line repeatedly. The distinct source replaces Python-level character lookups with bytes.translate and builtin sum, retaining an O(L) translated temporary. CR/LF have zero weight. It flushes before direct exit; neither the map nor the exit wrapper changes O(L) mathematical work. The existing paired Accepted measurements below remain unchanged.

The optimized C++ version builds a 256-entry table giving the number of presses for each permitted byte and scans the slogan with getchar instead of getline. Each byte then needs one table lookup rather than a search through keypad groups. Spaces and punctuation retain their specified costs.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Go implementation also builds the byte-cost map and reads slogan bytes through a refillable 256-byte buffer until LF or EOF. It parses no numeric input; only the bounded nonnegative answer is converted to decimal. Fixed buffers and the map keep auxiliary storage bounded.

Recorded comparisons: C++: equal time with less memory; Python: lower time at the cost of more memory; Go: equal time with less memory. These are paired judge observations, not a portable speed guarantee.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank.

The readable basic implementations already provide source-verified qualifying coverage for Rust; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1567_implementation.cpp](1567_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 376 KB | 11287740 |
| [1567_implementation.go](1567_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.015 s | 1048 KB | 11287743 |
| [1567_implementation.java](1567_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 424 KB | 11287747 |
| [1567_implementation.py](1567_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 380 KB | 11287745 |
| [1567_implementation.rs](1567_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.031 s | 224 KB | 11287750 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1567_implementation_optimized.cpp](1567_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 100 KB | 11303623 |
| [1567_implementation_optimized.py](1567_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.062 s | 584 KB | 11335507 |
| [1567_implementation_parsing_optimized.go](1567_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(n) | AC | 0.015 s | 804 KB | 11328868 |
