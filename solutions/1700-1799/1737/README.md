# 1737. Mnemonics and Palindromes 3

[Timus 1737](https://acm.timus.ru/problem.aspx?space=1&num=1737) · difficulty 254 · strings

Original problem by Alexander Ipatov, from the XIV Open USU Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 1.0 second. Memory limit: 64 MB.

List, in alphabetical order, all words of length n over the letters a,
b and c that have no palindromic substring of two or more letters. If
they would take more than 100 000 letters in total, print `TOO LONG`.

## Input

n (1 ≤ n ≤ 20 000).

## Output

The words, one per line, or `TOO LONG`.

## Checking

The manifest selects exact comparison. The runner compares output.rstrip() with expected.rstrip(): whitespace at the end of the entire output is ignored, while internal spaces, line breaks, word order, missing words and case remain significant. The listed words must therefore be in lexicographic order, one per line. Newlines do not count toward the statement limit of 100000 letters: n=16666 has 99996 letters but 100002 output bytes including six LF characters, and still must be listed; n=16667 prints TOO LONG.

## Examples

### Example 1

Input:

```
8
```

Output:

```
abcabcab
acbacbac
bacbacba
bcabcabc
cabcabca
cbacbacb
```

## Solution

A palindrome of two or more letters has a palindrome of two or three
letters in its middle, so it is enough that no two neighbouring
letters are equal and no two letters one apart are equal. Then any
three letters in a row are a, b and c in some order, and each letter
repeats the one three places back: the word is one of the six orders
of a, b and c repeated. So there are three words for n = 1 and six for
every longer n, and the answer is `TOO LONG` when 6n > 100 000, that is
from n = 16 667 on. `O(n)`.

The basic versions construct up to six strings of length n before checking the limit. They use O(n) time and space even for an overlong answer. The optimized Python output occupies O(n) bytes only when the words are printed. The native output buffers are bounded. Add O(I) input storage for implementations reading all I input bytes.

Our example n=8 repeats each distinct three-letter order twice, then takes its first two letters. All six outputs are distinct and already sorted; they contain 48 letters in total.

Pitfalls:

- for n = 1 the six orders give only three different words;
- the limit is on the total length, not on the number of words.

## Optimized solutions

For n ≥ 2 enumerate distinct first and second letters in lexicographic order. The remaining letter completes the period. For n = 1 output the three letters separately. Test the letter limit before constructing the words. C++ doubles a period-aligned prefix by copying at most its current length, so the ranges are disjoint. Its fixed 100006-byte buffer holds the entire output including newlines. Go, Java and Rust repeat 3072-byte blocks. Python computes the third index as 3 minus the first two, joins six byte strings and writes once. Time is linear in input and emitted bytes.

## Language notes

C++, Go, Java and Python used less time and memory. Rust reduced memory at equal recorded time. The Python version flushes its output before leaving the standalone process with os._exit.

Basic Go, Java and Rust list the six periods explicitly. They are exactly the permutations of abc. The words of the requested length are built at runtime.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1737_strings.cpp](1737_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.031 s | 232 KB | 11308913 |
| [1737_strings.go](1737_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1448 KB | 11289457 |
| [1737_strings.java](1737_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 3016 KB | 11308916 |
| [1737_strings.py](1737_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.109 s | 980 KB | 11308917 |
| [1737_strings.rs](1737_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.015 s | 328 KB | 11289460 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1737_strings_optimized.cpp](1737_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(output size) time; fixed 100006-byte output buffer | AC | 0.015 s | 172 KB | 11327410 |
| [1737_strings_optimized.go](1737_strings_optimized.go) | Go 1.14 x64 | strings | O(output size) | AC | 0.015 s | 964 KB | 11308824 |
| [1737_strings_optimized.java](1737_strings_optimized.java) | Java 1.8 | strings | O(output size) | AC | 0.093 s | 388 KB | 11308825 |
| [1737_strings_optimized.rs](1737_strings_optimized.rs) | Rust 1.75 x64 | strings | O(output size) | AC | 0.015 s | 196 KB | 11308826 |
| [1737_strings_implementation_optimized.py](1737_strings_implementation_optimized.py) | Python 3.12 x64 | strings, implementation | O(output size) | AC | 0.062 s | 736 KB | 11329036 |
