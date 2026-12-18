# 1102. Splitting a line into the words of a strange dialogue

[Timus 1102](https://acm.timus.ru/problem.aspx?space=1&num=1102) · difficulty 176 · strings

Original problem by Katya Ovechkina, from the Tetrahedron Team Contest, May 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A dialogue is any sequence of the words `out`, `output`, `puton`, `in`,
`input` and `one`, written without spaces. For each of `N` lines
(`N ≤ 1000`, lowercase letters, `≤ 4 · 10^6` letters in all) print `YES` if
it is a dialogue and `NO` otherwise.

Time limit: 1 second. Memory limit: 16 MB.

## Input

`N` (`1 ≤ N ≤ 1000`), then `N` nonempty lines of lowercase Latin
letters.

## Output

`YES` or `NO` for each line.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
7
outoneinput
outputon
inputoneputon
oneput
outoutp
ininputone
putonoutonee
```

Output:

```
YES
YES
YES
NO
NO
YES
NO
```

## Solution

Read forwards, the words overlap badly: `out` starts `output`, `in`
starts `input`, and `output` + `one` reads like `out` + `puton` + `e`.
Read backwards, they become `tuo`, `tuptuo`, `notup`, `ni`, `tupni` and
`eno`, and none of these is the beginning of another. So at every point
at most one word can end there, and cutting the line greedily from its
end, one word at a time, either uses up the whole line or proves that no
split exists. `O(L)` for `L` letters.

For B letters on the longest line, the backward scan uses constant matching state and O(B) line space. The basic Java version reserves four million characters. Collecting answers adds O(N) space.

Pitfalls:

- a forward greedy that always takes the longest word fails: `outputon`
  is `out` + `puton`, but taking `output` first leaves `on`;
- the lines are long and the memory limit is only 16 MB, so copies of the
  whole input must be avoided.

The answers were checked against a forward dynamic programming over
prefixes, on every dialogue of up to three words, on near misses and on
random spoiled lines.

## Optimized solutions

The trie has at most 25 nodes for 24 letters. A 32-bit mask contains the dictionary prefixes currently being matched. Initially only the root is active. Advance every active node along the next letter and also activate the root on every terminal match. Keeping the terminal allows a longer word to continue. By induction the root is active exactly at valid word boundaries. Precompute transitions for reachable masks and check the root at each line end. This takes O(L) time and constant automaton and input buffer space, plus any collected output.

C++, Go and Java use less time and memory than their backward scans. Rust also demonstrates the streaming algorithm as a second basic solution. It saves memory but its backward scan is faster.

## Language notes

Python creates a reversed byte copy and uses a possessive regex repetition `*+`. The prefix property makes backtracking unnecessary. The basic Java character array occupies about 8 MB and avoids temporary copies of long lines.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1102_strings.cpp](1102_strings.cpp) | G++ 13.2 x64 | strings | O(L) | AC | 0.156 s | 5768 KB | 11279162 |
| [1102_strings.go](1102_strings.go) | Go 1.14 x64 | strings | O(L) | AC | 0.078 s | 11448 KB | 11279163 |
| [1102_strings.java](1102_strings.java) | Java 1.8 | strings | O(L) | AC | 0.250 s | 8372 KB | 11307280 |
| [1102_strings.py](1102_strings.py) | Python 3.12 x64 | strings | O(L) | AC | 0.140 s | 8328 KB | 11279164 |
| [1102_strings.rs](1102_strings.rs) | Rust 1.75 x64 | strings | O(L) | AC | 0.015 s | 7760 KB | 11279166 |
| [1102_strings_parsing.rs](1102_strings_parsing.rs) | Rust 1.75 x64 | strings, parsing | O(L) | AC | 0.031 s | 448 KB | 11341368 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1102_parsing_optimized.cpp](1102_parsing_optimized.cpp) | G++ 13.2 x64 | parsing | O(L) | AC | 0.031 s | 152 KB | 11341359 |
| [1102_parsing_optimized.go](1102_parsing_optimized.go) | Go 1.14 x64 | parsing | O(L) | AC | 0.046 s | 1084 KB | 11341362 |
| [1102_parsing_optimized.java](1102_parsing_optimized.java) | Java 1.8 | parsing | O(L) | AC | 0.109 s | 792 KB | 11341366 |
