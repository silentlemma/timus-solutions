# 1002. Spelling a number with the fewest words

[Timus 1002](https://acm.timus.ru/problem.aspx?space=1&num=1002) · difficulty 225 · dp, hashing, strings

Original problem from the Central European Olympiad in Informatics 1999.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Each lowercase Latin letter represents one digit according to the table below. Given a digit string of length at most 100 and a dictionary of at most 50000 words, each 1–50 letters long, concatenate dictionary words to obtain the string using as few words as possible. Words may be reused. There are multiple cases; total input is at most 300 KB. Preserve leading zeroes. Time limit: 2 seconds. Memory limit: 64 MB.

| Digit | Letters |
|---|---|
| 0 | o q z |
| 1 | i j |
| 2 | a b c |
| 3 | d e f |
| 4 | g h |
| 5 | k l |
| 6 | m n |
| 7 | p r s |
| 8 | t u v |
| 9 | w x y |

## Input

The first line of each case contains the phone number as a string of digits. The second line gives the number of dictionary words. Each word follows on its own line. A line containing only `-1` ends the input.

## Output

For each case, print one minimum-word sequence separated by single spaces, or exactly `No solution.` if none exists.

## Checking

The checker compares each output line with the reference for that case. If the reference has no solution, the same message is required. Otherwise the words must be in the dictionary, encode exactly the phone number and match the reference word count. This permits ties and relies on an optimal reference. Extra nonempty lines fail.

After trimming each line, the checker requires exactly one ASCII space between adjacent words. The digit table in the solutions follows the statement's keypad in alphabetical order from a to z.

## Examples

### Example 1

Input:

```
8733
3
use
e
tree
12
2
ab
cd
-1
```

Output:

```
tree
No solution.
```

### Example 2

Input:

```
22
4
ac
ba
b
c
-1
```

Output:

```
ac
```

## Solution

Let `best[i]` be the minimum words spelling the first `i` digits.
Initially only `best[0] = 0` is reachable. From each reachable position,
every dictionary spelling matching the next substring gives a transition
to the substring's end with cost one. Positions strictly increase,
so prefix order computes shortest paths in this DAG. Remembering the
chosen last word reconstructs a minimum sequence backwards. Equal-cost
choices are interchangeable; any optimum is accepted.

The readable versions map each dictionary spelling to one representative
word in a hash table. Multiple words with the same spelling need only
one representative. At each reachable position, look up substrings of
lengths 1 through `W = 50`; longer words cannot occur. With phone length
`P` and total dictionary length `T`, expected time is `O(T + P W²)` when
substring construction/hashing is counted. Per-case auxiliary storage is
`O(T + P)` for dictionary words/keys and DP/reconstruction arrays. Python
and Rust additionally retain the whole input and accumulated output; these
buffers add `O(I + O)` space, where `I` and `O` are the total input and output
lengths. These five Accepted hashing versions are retained unchanged.

## Optimized solutions

C++, Go, Java and Python build a trie of all phone substrings of length at most W before reading the dictionary. It has at most 1 + P·W nodes. Follow each word's digits and retain one representative at the final node only if the path exists. Every usable word must occur as a phone substring. Walking the trie from each reachable prefix therefore finds exactly the same transitions as hashing. The fixed digit alphabet gives O(T + P·W) time per case and O(P·W + R) working storage for R retained word bytes, apart from I/O. Rust also demonstrates this algorithm as a second basic solution.

## Language notes

The trie used less memory than hashing in all five languages. C++, Go, Java and Python matched the times of their respective basic versions. C++ reuses a bounded pool and clears used nodes between cases. Java accumulates output lines. The streaming Rust trie traded time for memory, so it remains a second basic algorithm alongside the faster hash-based solution.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1002_dp_hashing.cpp](1002_dp_hashing.cpp) | G++ 13.2 x64 | dp, hashing | O(T + P W^2) expected | AC | 0.015 s | 2756 KB | 11341906 |
| [1002_dp_hashing.go](1002_dp_hashing.go) | Go 1.14 x64 | dp, hashing | O(T + P W^2) expected | AC | 0.015 s | 3008 KB | 11341911 |
| [1002_dp_hashing.java](1002_dp_hashing.java) | Java 1.8 | dp, hashing | O(T + P W^2) expected | AC | 0.109 s | 6992 KB | 11341913 |
| [1002_dp_hashing.py](1002_dp_hashing.py) | Python 3.12 x64 | dp, hashing | O(T + P W^2) expected | AC | 0.078 s | 5780 KB | 11341914 |
| [1002_dp_hashing.rs](1002_dp_hashing.rs) | Rust 1.75 x64 | dp, hashing | O(T + P W^2) expected | AC | 0.015 s | 2528 KB | 11341915 |
| [1002_dp_strings.rs](1002_dp_strings.rs) | Rust 1.75 x64 | dp, strings | O(T + P W) | AC | 0.046 s | 596 KB | 11341916 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1002_dp_strings_optimized.cpp](1002_dp_strings_optimized.cpp) | G++ 13.2 x64 | dp, strings | O(T + P W) | AC | 0.015 s | 476 KB | 11341917 |
| [1002_dp_strings_optimized.go](1002_dp_strings_optimized.go) | Go 1.14 x64 | dp, strings | O(T + P W) | AC | 0.015 s | 1300 KB | 11341918 |
| [1002_dp_strings_optimized.java](1002_dp_strings_optimized.java) | Java 1.8 | dp, strings | O(T + P W) | AC | 0.109 s | 748 KB | 11341919 |
| [1002_dp_strings_optimized.py](1002_dp_strings_optimized.py) | Python 3.12 x64 | dp, strings | O(T + P W) | AC | 0.078 s | 836 KB | 11341923 |
