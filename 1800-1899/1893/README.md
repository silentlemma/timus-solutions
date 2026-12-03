# 1893. Classifying a Seat by Its Row

[Timus 1893](https://acm.timus.ru/problem.aspx?space=1&num=1893) · difficulty 60 · implementation

Original problem by Denis Dublennykh, from the NEERC 2011 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Classify one valid seat by its row number and letter. The seating plan
depends on the row:

| Rows | Seat letters in order | Aisles between |
| --- | --- | --- |
| 1–2 | A B C D | A/B and C/D |
| 3–20 | A B C D E F | B/C and D/E |
| 21–65 | A B C D E F G H J K | C/D and G/H |

The first and last seats in every row are next to windows. A seat on
either side of an aisle is next to that aisle. Print `window` for a
window seat; otherwise print `aisle` for an aisle seat, or `neither`
for any other seat. Window classification takes priority.

The limits are 1 second and 64 MB.

## Input

One seat designation: its row number followed immediately by its
uppercase letter, for example `3C`. The row is between 1 and 65,
and the letter is valid for that row. Economy rows omit the letter I.

## Output

Print exactly one of `window`, `aisle` or `neither`.

## Checking

Outputs are compared token by token.

## Examples

### Example 1

Input:

```
4D
```

Output:

```
aisle
```

### Example 2

Input:

```
18F
```

Output:

```
window
```

### Example 3

Input:

```
42J
```

Output:

```
neither
```

## Solution

The row is the number before the last character, the seat is the last
letter. The plane has three layouts, and each sets which seats are by a
window and which are by an aisle:

| Rows | `window` | `aisle` | `neither` |
| --- | --- | --- | --- |
| 1–2 | A D | B C | none |
| 3–20 | A F | B C D E | none |
| 21–65 | A K | C D G H | B E F J |

In rows 1–2 the seats A and D touch both a window and an aisle; a window
comes first, so they are `window`. `O(1)`.

Pitfalls:

- the layouts change after rows 2 and 20;
- there is no seat I in rows 21–65.

Classification uses O(1) time and O(1) auxiliary space: the row, seat letter and fixed lookup strings do not grow. A canonical valid designation has at most three characters, so parsing it also has constant bounds. If L denotes all input bytes, whole-input readers (both Python versions and Rust) take O(L) reading time and retain O(L) text/bytes. C++/Go/Scanner Java retain the one seat token plus library buffers; a conservative input-buffer-inclusive upper bound is O(L), while their classification data is constant. The scanf C++ and bytewise Java variants need only scalar classification state. This separates the constant problem domain from input transport/storage.

## Optimized solutions

All three optimized sources retain exactly the same layouts and window-first rule. Python reads the entire input as bytes, obtains the row from the prefix and compares a final one-byte slice without decoding. It uses normal interpreter exit. The existing readable text version remains. Its own Accepted #11302157 (CPython 3.12) is 0.078 s / 436 KB, against base #11291157 at 0.109 s / 468 KB. These are paired observations of unchanged sources, not a new submission or a portable speed guarantee; the common rating policy, not a separate language target, decides qualification.

C++ replaces iostream/string parsing with scanf("%d%c") and puts. The letter immediately follows the digits as guaranteed by the input. Optimized #11303647 is 0.015 s / 120 KB versus base #11291153 at 0.031 s / 348 KB. Java replaces Scanner/string parsing by scalar bytewise row accumulation and the immediately following seat letter: optimized #11303785 is 0.109 s / 380 KB versus base #11291159 at 0.156 s / 1580 KB. The observed pairs preserve both metrics from one Accepted each; judge clock/load noise does not establish a permanent causal gain. No early-exit trick or table generator is involved.

The basic Go and Rust already provide the qualifying version for those languages and are reused without identical optimized copies. The distinct simple C++/Java/Python sources remain for clarity even though their current times do not reach the fast threshold.

## Language notes

The [shared rating policy](../../RATING_CRITERIA.md) applies to all families: compare only time when our memory is strictly below 1024 KB, both metrics otherwise. Exclude foreign times below 0.015 s before counting rivals; ties share a place. Exact-compiler groups of 1–10 replace ordinary rank with the selected reference and the prescribed larger relative/tick time allowance. There is no separate first-place criterion, language target or 30% improvement waiver. These are complete saved cohorts, not a newly fetched live ranking; no ID/date cutoff is applied.

C++ has 194 eligible current rivals after excluding 57 sub-0.015 s records. Compact time is 1/195 and qualifies; basic 141/195 does not. Both memory values are below 1024 KB, so memory places are irrelevant to admission. Java has 199 rivals: compact time 26/200 is within ceil(0.15·200)=30, and its 380 KB makes the check time-only. The basic 0.156 s / 1580 KB remains teaching code, not a claimed qualifying fast implementation.

Python has 90 current-family rivals (61 CPython 3.12, 29 PyPy 3.10): compact time 1/91 qualifies, base time 52/91 does not. Both are below 1024 KB. The saved compact memory place 30/91 is descriptive and is not required for this time-only pass. Go has five exact rivals: third #10183271 at 0.031 s / 1016 KB permits 0.046 s / 1168.40 KB. Our 0.031 s / 1104 KB must compare both and passes. Rust has two exact rivals: second #11198684 at 0.046 s / 92 KB permits 0.062 s. Our 0.046 s / 228 KB passes time only. None uses a compiler fallback or qualitative exception. No stars need adding to separate teaching rows, and no source or Accepted metric/ID pair changes.

Verification derives each answer from a physical seat/aisle drawing, rather than copying the code's aisle-letter sets, and checks all 566 valid seats. Outer seats take window priority even where adjacent to an aisle. The row-specific valid-letter set omits I in economy; B/E/F/J there are neither. LF, CRLF and missing-final-newline inputs and every retained fixture are checked against this independent classification.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1893_implementation.cpp](1893_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.031 s | 348 KB | 11291153 |
| [1893_implementation.go](1893_implementation.go) | Go 1.14 x64 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.031 s | 1104 KB | 11291155 |
| [1893_implementation.java](1893_implementation.java) | Java 1.8 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.156 s | 1580 KB | 11291159 |
| [1893_implementation.py](1893_implementation.py) | Python 3.12 x64 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.109 s | 468 KB | 11291157 |
| [1893_implementation.rs](1893_implementation.rs) | Rust 1.75 x64 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.046 s | 228 KB | 11291163 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1893_implementation_optimized.cpp](1893_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(1) classification time/space; O(L) read upper bound | AC | 0.015 s | 120 KB | 11303647 |
| [1893_implementation_optimized.java](1893_implementation_optimized.java) | Java 1.8 | implementation | O(1) classification time/space; O(L) read upper bound | AC | 0.109 s | 380 KB | 11303785 |
| [1893_implementation_optimized.py](1893_implementation_optimized.py) | Python 3.12 x64 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.078 s | 436 KB | 11302157 |
