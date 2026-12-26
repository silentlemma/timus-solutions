# 1410. Crack

[Timus 1410](https://acm.timus.ru/problem.aspx?space=1&num=1410) · difficulty 384 · dp

Original problem by Den Raskovalov (idea by Magaz Asanov), from the Ural State University Championship, October 29, 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A phrase is given: words are runs of Latin letters and every other
character separates them; no word repeats, ignoring case. Form a reply
from the same phrase by deleting some words while keeping their
order. A word may last at most as many seconds as it has letters, and
no two words that stood next to each other in the phrase may both stay.
How many seconds can the answer last at most?

Up to 10 000 words of up to 100 letters, at most 512 KB of input.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The phrase.

## Output

The longest possible answer, in seconds.

## Checking

Repository tests compare the complete output exactly after removing trailing whitespace only. Print the canonical integer maximum duration; leading/interior whitespace and extra tokens are significant.

## Examples

### Example 1

Input:

```
Amber bright calm dusk
```

Output:

```
10
```

In the example the reply "bright dusk" uses nonadjacent words and lasts 6 + 4 = 10 seconds.

## Solution

Two words become a forbidden pair in the answer exactly when they were
neighbours in the phrase, so the task is to pick words with no two
neighbours and the largest total length. Go through the words keeping
two numbers: the best total with the last word kept and with it
dropped. A new word of length w gives kept' = dropped + w and
dropped' = max(kept, dropped). C++ and Java extract words while reading;
Go and Rust read the whole input first, and Python also stores the word
list. The DP uses two totals in every version. `O(L)` time, where L is
the size of the input.

Pitfalls:

- words must be distinct ignoring case across the whole phrase, including
  generated inputs (gen3, seed 3);
- the phrase may span several lines (test 02);
- any non-letter separates words, including apostrophes, digits and
  `=`, and runs of separators give no empty words (tests 04, 05, gen4);
- the input may hold no words at all, and then the answer is 0 (tests
  03 and 06);
- taking the longest word first is wrong: in "tiny Enormous small" the
  two short words win (test 08).

## Optimized solutions

The optimized Rust version reads the phrase in bounded blocks. It keeps the length of the current word across block boundaries and updates the two dynamic-programming totals when a separator ends that word. The final word is also counted when the input ends without a separator. Time is O(L), with O(1) additional space. The Accepted run used 228 KB instead of 1240 KB and took 0.031 s instead of 0.046 s.

The fast set reuses simple C++, Go, Java and Python without identical copies, under the shared [criteria](../../../docs/RATING_CRITERIA.md), not a requirement to rank first in both metrics. Memory is ignored only strictly below 1024 KB. Cached C++ time 1/60 and Java time 4/23 pass. Go passes its one-exact-rival limits 0.046 s / 7134.60 KB. Python 0.078 s / 2012 KB passes both five-exact-rival third-reference limits 0.093 s / 2714.00 KB, so its old star is removed. Rival times below 0.015 s are excluded; only our time is floored.

## Language notes

The dynamic program itself stores two totals. Basic C++ streams characters, and Java scans fixed 64 KiB blocks, with O(1) auxiliary space. Basic Go and Rust retain O(L) input bytes; Python retains the full input and a regex word list in O(L) peak space. Optimized Rust uses the standard buffered input lock and carries a partial word across bounded fill_buf blocks, for O(1) additional space. All versions scan O(L) bytes. Basic C++, Go, Java and Python already provide qualifying coverage. Rust has no eligible numerical peers; its optimized source has a current explicit algorithm approval against the Accepted basic C++ reference, bound to those exact files. Its numerical rank remains unknown and is not invented. Apply the shared [rating criteria](../../../docs/RATING_CRITERIA.md).

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1410_dp.cpp](1410_dp.cpp) | G++ 13.2 x64 | dp | O(L) | AC | 0.015 s | 108 KB | 11286073 |
| [1410_dp.go](1410_dp.go) | Go 1.14 x64 | dp | O(L) | AC | 0.031 s | 3180 KB | 11286075 |
| [1410_dp.java](1410_dp.java) | Java 1.8 | dp | O(L) | AC | 0.109 s | 568 KB | 11286078 |
| [1410_dp.py](1410_dp.py) | Python 3.12 x64 | dp | O(L) | AC | 0.078 s | 2012 KB | 11286077 |
| [1410_dp.rs](1410_dp.rs) | Rust 1.75 x64 | dp | O(L) | AC | 0.046 s | 1240 KB | 11286079 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1410_dp_optimized.rs](1410_dp_optimized.rs) | Rust 1.75 x64 | dp | O(L) | AC | 0.031 s | 228 KB | 11345811 |
