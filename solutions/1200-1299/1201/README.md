# 1201. A month calendar with one date in brackets

[Timus 1201](https://acm.timus.ru/problem.aspx?space=1&num=1201) · difficulty 365 · implementation

Original problem by Alexander Klepinin, from the Ural State University Team Contest, March 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given a date between the years 1600 and 2400, print the calendar of its
month: seven rows, Monday to Sunday, with one column per week and the
given date in square brackets. Leap years follow the Gregorian rule.

A year is leap exactly when it is divisible by 4 and either not divisible by 100 or also divisible by 400.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The input is a valid date given as three integers: day d (1 ≤ d ≤ 31), month m (1 ≤ m ≤ 12) and year y (1600 ≤ y ≤ 2400).
All three integers appear on the first line, separated by spaces.

## Output

Exactly seven lines in the layout of the examples. Each row starts with
`mon` … `sun`; every week takes five characters, the last week four unless
that cell contains the bracketed date. A day is right-aligned in two
characters after two spaces. The given date replaces the space before it
and the space after it with `[` and `]`.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
9 2 2024
```

Output:

```
mon        5   12   19   26
tue        6   13   20   27
wed        7   14   21   28
thu   1    8   15   22   29
fri   2  [ 9]  16   23     
sat   3   10   17   24     
sun   4   11   18   25     
```

### Example 2

Input:

```
28 2 2100
```

Output:

```
mon   1    8   15   22
tue   2    9   16   23
wed   3   10   17   24
thu   4   11   18   25
fri   5   12   19   26
sat   6   13   20   27
sun   7   14   21  [28]
```

## Solution

Count the days from 1 January of year 1, a Monday in the Gregorian
calendar, to the first of the month: `365·(y−1)` plus the leap days
`⌊(y−1)/4⌋ − ⌊(y−1)/100⌋ + ⌊(y−1)/400⌋` plus the lengths of the earlier
months of the year. The remainder modulo 7 is the row of the first day,
and the month needs `⌈(first + days)/7⌉` columns. Then each cell is just
the day number `7·column + row − first + 1` when it falls inside the
month. Print five-character cells and remove only the final padding space
in the last column, retaining the selected date's closing bracket. `O(1)`.

Pitfalls:

- 1900 is not a leap year but 2000 is;
- a month can need four, five or six columns;
- the widths are fixed even where a cell is empty, so rows that end
  before the last week keep their trailing spaces; the expected outputs
  of these tests are compared character by character after `rstrip()`
  removes whitespace at the end of the whole output, not each line;
- a bracketed date in the last column still takes five characters,
  including its closing `]` (tests 04 and 08);
- a one-digit date in brackets keeps its padding: `[ 1]`.

The calendars were compared with a separately written solution on 605
dates, among them the ends of the range and several Februaries.

## Optimized solutions

C++ and Go compute the first weekday with the Gregorian leap-year formula and render calendar cells directly into fixed-size byte buffers. Each cell preserves the required spacing and brackets around the selected day. C++ writes one weekday row at a time. Go prepares the seven rows in one output buffer and parses the date from a fixed byte buffer. It uses standard handles directly and completes short writes.

Java replaces Scanner with a buffered reader while keeping the calendar layout. Rust parses decimal digits directly. Both preserve the distinction between ordinary dates and the bracketed date.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Go** — less time, less memory.
- **Java** — less time, less memory.
- **Rust** — less time, less memory.

## Language notes

These notes describe the simple implementations.

- All languages build each row cell by cell with the same widths.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1201_implementation.cpp](1201_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.031 s | 196 KB | 11283545 |
| [1201_implementation.go](1201_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1124 KB | 11283546 |
| [1201_implementation.java](1201_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.125 s | 1752 KB | 11283552 |
| [1201_implementation.py](1201_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 560 KB | 11283551 |
| [1201_implementation.rs](1201_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.046 s | 252 KB | 11283556 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1201_implementation_optimized.cpp](1201_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 104 KB | 11311038 |
| [1201_implementation_optimized.go](1201_implementation_optimized.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.015 s | 284 KB | 11311222 |
| [1201_implementation_optimized.java](1201_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 920 KB | 11324803 |
| [1201_implementation_optimized.rs](1201_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.015 s | 244 KB | 11328519 |
