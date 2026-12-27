# 1289. One-Way Ticket

[Timus 1289](https://acm.timus.ru/problem.aspx?space=1&num=1289) · difficulty 399 · math

Original problem by Leonid Volkov, from the Ural State University Personal Contest 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

The compartments of a ship are numbered from 0 to 10^N − 1, every number
written with exactly N digits, leading zeros included; N is even and at
most 200 000. A compartment is free of ore on the way back when the
digital root of the first half of its number equals the digital root of
the second half. Count these compartments.

The digital root of a number is found by adding up its digits again and
again until a single digit remains; the digital root of 0 is 0.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The even number N.

## Output

The count, in full.

## Checking

Token comparison, as in `tests.json`: output one complete nonnegative
decimal integer in canonical form. Whitespace around it is ignored;
leading zeros, extra tokens or omitted digits do not match. The entire
answer is compared, even when it has 200000 digits.

## Examples

### Example 1

Input:

```
8
```

Output:

```
11108890
```

## Solution

Let m = N / 2 and look at one half, a number from 0 to 10^m − 1. Its
digital root is 0 only for the number 0. For positive numbers the
digital root runs 1, 2, …, 9, 1, 2, … and 10^m − 1 is a multiple of 9,
so each root from 1 to 9 is taken by exactly k = (10^m − 1) / 9 numbers,
where k = 11…1 is written with m ones. The count is therefore

1 + 9 · k².

It has up to 200 000 digits, but no big-integer arithmetic is needed.
Since 9 · k = 10^m − 1, we get 9 · k² = k · 10^m − k: m ones followed by
m zeros, minus m ones. For m ≥ 2 this subtraction gives
1…1 0 8…8 9 (m − 1 ones, m − 1 eights), and adding 1 turns the final
89 into 90:

- m = 0: 1;
- m = 1: 10;
- m ≥ 2: m − 1 ones, a 0, m − 2 eights, then 90.

For example N = 6 gives 110890. The answer is printed as a string,
`O(N+1)` time and `O(N+1)` auxiliary space: all five simple versions
materialize the answer, including temporary repeated strings or builders.
The `+1` covers the one-digit result for `N=0`. Input text and buffered
I/O add their own storage; Python and Rust read the complete input, Java
reads its line. This is a string-construction algorithm, not big-integer
arithmetic whose digit conversion limit must be disabled.

Pitfalls:

- with N = 0 there is one compartment, and it counts (test 02);
- N = 2 does not follow the general pattern (test gen4);
- the answer for N = 200 000 has 200 000 digits (test gen3).

## Optimized solutions

Optimized Go and Rust stream repeated digit runs in fixed 1024-byte blocks instead of constructing the entire answer string as the readable versions do. Half-length zero and one are handled separately; other cases emit the runs of the same closed-form expression. Both take O(N+1) output work and O(1) output workspace. Go additionally retains the Scanner token; Rust retains its input line, so total storage includes that input text. The Rust pair has lower measured memory at equal comparison time after applying the policy floor; this is not evidence of a general timing speedup. Go has source-bound qualitative admission rather than a numerical rank. Readable basics remain available.

Complete cached leaderboards contain no eligible foreign submissions for the indicated peerless language families, including older compiler versions. Their numerical ranks are unknown. Existing source-bound qualitative reviews compare the unchanged optimized candidates with their Accepted C++ references and approve their algorithms under the current documented contract. This is qualitative admission, not an invented rank or a waiver of a known numerical failure. Current source-matched receipts remain in the tables; all readable basic versions are preserved.

## Language notes

These notes describe the simple implementations.

- Python: since 3.11 converting an integer of more than 4300 digits to
  text raises an error unless the limit is lifted, one more reason to
  build the digits directly.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1289_math.cpp](1289_math.cpp) | G++ 13.2 x64 | math | O(N+1) | AC | 0.001 s | 396 KB | 11284549 |
| [1289_math.go](1289_math.go) | Go 1.14 x64 | math | O(N+1) | AC | 0.015 s | 1688 KB | 11284552 |
| [1289_math.java](1289_math.java) | Java 1.8 | math | O(N+1) | AC | 0.093 s | 1272 KB | 11284557 |
| [1289_math.py](1289_math.py) | Python 3.12 x64 | math | O(N+1) | AC | 0.078 s | 648 KB | 11284553 |
| [1289_math.rs](1289_math.rs) | Rust 1.75 x64 | math | O(N+1) | AC | 0.001 s | 596 KB | 11284561 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1289_math_optimized.go](1289_math_optimized.go) | Go 1.14 x64 | math | O(N+1) | AC | 0.015 s | 904 KB | 11311103 |
| [1289_math_optimized.rs](1289_math_optimized.rs) | Rust 1.75 x64 | math | O(N+1) | AC | 0.015 s | 180 KB | 11310566 |
