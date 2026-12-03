# 1567. Keypad Typing Cost

[Timus 1567](https://acm.timus.ru/problem.aspx?space=1&num=1567) · difficulty 41 · implementation

Original problem by Denis Musin, from the Twelfth Ural State University Programming Championship, October 6, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `1567_implementation_optimized.py` — #11335507, 0.062 s / 584 KB; `1567_implementation_optimized.rs` — #11335455, 0.046 s / 212 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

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

For L slogan characters, summation is O(L); fixed key groups or 256-entry maps use O(1) storage and the accumulator is bounded by 3000. Sources that read the line retain O(L) input. Optimized C++ and Go stream bytes through fixed buffers, whereas optimized Rust reads the entire input Vec, O(I). Optimized Python retains its line and the O(L) bytes.translate result plus a fixed 256-byte map. Thus constant numeric state is distinct from total input/temporary storage; no implementation changes the linear mathematical work.

## Optimized solutions

`1567_implementation_optimized.py` derives a 256-byte weight map from the keypad groups. The simple source already builds a dictionary and sums one lookup per character; it does not count the whole line repeatedly. The distinct source replaces Python-level character lookups with bytes.translate and builtin sum, retaining an O(L) translated temporary. CR/LF have zero weight. It flushes before direct exit; neither the map nor the exit wrapper changes O(L) mathematical work. The existing paired Accepted measurements below remain unchanged.

**Historical measurements before the comment-only resubmission.** Exact-source CPython 3.12 Accepted #11327006: 0.046 s / 604 KB. Comparison saved 2026-11-20 on the current language-family compiler cohort: time rank 1/167, memory rank 129/167. Below 1024 KB, strict admission uses time only.

**Historical measurements before the comment-only resubmission.** - `1567_implementation_optimized.py`: 0.046 s / 604 KB; retained teaching base `1567_implementation.py` (Python 3.12 x64): 0.078 s / 380 KB; time change -41.0%; memory change +58.9%.

The optimized C++ solution turns the keys into a table of 256 entries
that gives the number of presses for every byte, so each character is
looked up once instead of searching all the keys, and reads the line
with `getchar` instead of `getline`: 100 KB instead of 376 KB, with the
same time.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1567_implementation_optimized.rs` reads the raw slogan bytes, builds a 256-entry cost array and sums up to the first LF, preserving spaces. There is no numeric input and no recurrence. Unlike the simple Rust scan of key strings per character, each allowed byte gets one indexed lookup. It retains the whole input Vec and manually emits the single bounded integer answer; generic output helpers do not imply a different task.

**Historical measurements before the comment-only resubmission.** Accepted #11328570 (Rust 1.75 x64): **0.015 s / 216 KB**. Archived comparison: `1567_implementation.rs` (Rust 1.75 x64) — 0.031 s / 224 KB (#11287750).

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1567_implementation_parsing_optimized.go` also builds the byte-cost map and reads slogan bytes through a refillable 256-byte buffer until LF or EOF. It parses no numeric input; only the bounded nonnegative answer is converted to decimal. Fixed buffers and the map keep auxiliary storage bounded.

Accepted #11328868 (Go 1.14 x64): **0.015 s / 804 KB**. Archived comparison: `1567_implementation.go` (Go 1.14 x64) — 0.015 s / 1048 KB (#11287743).

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

C++ and Java have qualifying unchanged simple coverage; Rust simple also qualifies and its distinct byte implementation remains. Go and Python use their qualifying byte-oriented variants. Separate teaching sources are preserved even when their own recorded metric misses the fast target. All versions implement the same key-position rule, including `z` costing 2 presses, `!` costing 3 and a space costing 1; they differ in line storage, lookup and output overhead. Each measurement remains bound to its own exact Accepted bytes.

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
| [1567_implementation_optimized.rs](1567_implementation_optimized.rs) \* | Rust 1.75 x64 | implementation | O(n) | AC | 0.046 s | 212 KB | 11335455 |
| [1567_implementation_parsing_optimized.go](1567_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(n) | AC | 0.015 s | 804 KB | 11328868 |


\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.


\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
