# 1179. The base in which a text contains the most numbers

[Timus 1179](https://acm.timus.ru/problem.aspx?space=1&num=1179) · difficulty 295 · strings

Original problem by Pavel Atnashev, from the Third USU Personal Programming Contest, Ekaterinburg, February 16, 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A text of up to 1 MB consists of digits, capital Latin letters, spaces and
line breaks; letters are digits from `A = 10` to `Z = 35`. In base `K`, a
number is a maximal run of characters that are digits of base `K`. Find
the base `K` from 2 to 36 in which the text has the most numbers, the
smallest such base on a tie, and that count.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The text.

## Output

`K` and the number of numbers.

## Checking

The local checker splits the output on whitespace. It requires exactly two tokens in order and compares their text exactly, so extra leading zeros matter.

## Examples

### Example 1

Input:

```
B1CB1CB1
ZBZ B
```

Output:

```
12 5
```

## Solution

Try each base `k=2..36` separately. Scan the text, remembering whether
the previous character was a digit in that base. A number starts exactly
at a digit preceded by a separator. This counts each maximal run once,
including a run starting at the first character. Keep the first base with
the maximum count to resolve ties toward the smaller base. Time is
`O(35L)` and storage `O(L)` for the saved text.

Python performs the same scan through native byte operations: prepend a
separator, translate characters to zero (separator) or one (digit), then
count `01`. This two-byte pattern cannot overlap itself. Extend the digit
table as the base grows. Empty input or text with no digits gives `2 0`.
Line endings and spaces separate runs; `Z` becomes a digit in base 36.

## Optimized solutions

Treat separators and an imaginary first neighbour as 36. A pair (a,b) starts a run precisely for bases in [max(2,b+1),a]. For each nonempty interval add one at the left endpoint and subtract one just after the right. Prefix sums give the run counts. Scan bases in increasing order and keep the first maximum. C++, Go and Rust count pairs first in O(L+37²) time. Java and Python apply events as bytes arrive, carrying the last value between blocks, in O(L+36) time.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Go** — less time, more memory.
- **Python** — less time, less memory.
- **Java** — less time, less memory.
- **Rust** — less time, less memory.

## Language notes

C++, Java and Python can stream the fast scan with fixed storage. Go and Rust retain O(L) input bytes. A second basic Python approach counts each decreasing byte pair separately in O(37²L) time and O(L) space. Its two distinct bytes prevent self-overlap.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1179_bruteforce_strings.cpp](1179_bruteforce_strings.cpp) | G++ 13.2 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.171 s | 2836 KB | 11309345 |
| [1179_bruteforce_strings.go](1179_bruteforce_strings.go) | Go 1.14 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.203 s | 3136 KB | 11309346 |
| [1179_bruteforce_strings.java](1179_bruteforce_strings.java) | Java 1.8 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.406 s | 3464 KB | 11309350 |
| [1179_bruteforce_strings.py](1179_bruteforce_strings.py) | Python 3.12 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.218 s | 3128 KB | 11309344 |
| [1179_bruteforce_strings.rs](1179_bruteforce_strings.rs) | Rust 1.75 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.031 s | 2128 KB | 11309349 |
| [1179_strings.py](1179_strings.py) | Python 3.12 x64 | strings | O(37^2 L) time; O(L) space | AC | 0.640 s | 3100 KB | 11283287 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1179_strings_optimized.cpp](1179_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(L+37^2) time | AC | 0.031 s | 116 KB | 11283281 |
| [1179_strings_optimized.go](1179_strings_optimized.go) | Go 1.14 x64 | strings | O(L+37^2) time | AC | 0.015 s | 3160 KB | 11283283 |
| [1179_strings_optimized.py](1179_strings_optimized.py) | Python 3.12 x64 | strings | O(L+36) time; bounded block/table space | AC | 0.203 s | 496 KB | 11343998 |
| [1179_strings_optimized.java](1179_strings_optimized.java) | Java 1.8 | strings | O(L+36) time; bounded block/table space | AC | 0.140 s | 404 KB | 11343997 |
| [1179_strings_optimized.rs](1179_strings_optimized.rs) | Rust 1.75 x64 | strings | O(L+37^2) time | AC | 0.015 s | 2124 KB | 11283294 |
