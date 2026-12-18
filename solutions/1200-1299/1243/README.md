# 1243. Remainder After Groups of Seven

[Timus 1243](https://acm.timus.ru/problem.aspx?space=1&num=1243) · difficulty 49 · math

Original problem by Stanislav Vasilyev, from the Ural State University Personal Contest, March 1, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given N identical items (1 ≤ N ≤ 10⁵⁰), form as many complete groups
of seven as possible. Output the number of items left over.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N.

## Output

N mod 7.

## Checking

`tests/tests.json` uses `tokens`: exactly one decimal token equal to N mod 7, in 0..6. Whitespace/newlines around it are ignored; extra tokens or a different spelling such as 03 fail. The test range includes both sides of the unsigned 64-bit boundary as well as the maximum 10^50.

## Examples

### Example 1

Input:

```
10000000000000000000
```

Output:

```
3
```

## Solution

The answer is the remainder of N divided by 7, but N has up to 51
digits, far beyond 64 bits. Reading N as a string and keeping only the
remainder of its prefix gives it digit by digit:
`rest = (rest · 10 + digit) mod 7`. `O(len N)`.

Pitfalls:

- Twenty decimal digits always exceed signed 64-bit range, but some fit unsigned 64-bit: 10000000000000000000 and 18446744073709551615 do; 18446744073709551616 does not. No 64-bit type covers the full input range. The maximum 10^50 has 51 digits; keep a decimal string or use the bounded-remainder scan.

Let D be the number of decimal digits and I the input bytes.

Storage facts for the retained implementations, including input and output: C++/Go/Java/Python (basic): `O(D)`; Rust (basic): `O(I)`; C++/Go (separate retained alternative): `O(1)`; Rust (separate retained alternative): `O(I)`. Here I denotes input bytes; N/n is the item count, D the digit or distinct-name count as defined above, L the relevant text/line length and B fixed I/O storage or a longest-token buffer. Bounded canonical fields can make these input terms constant. The mathematical algorithm and the time bounds in the solution tables are unchanged.

The input has at most 51 decimal digits, hence at most 167 bits; Python exact conversion is used only within this bounded domain.

## Optimized solutions

Optimized C++ folds decimal digits with `getchar`, updating the remainder as (rest*10+digit)%7, then emits the one-digit answer and a newline with `putchar`. It never stores the full number.

The optimized Go solution reads digits from a 128-byte buffered reader instead of storing the number as a string through `fmt.Scan`. It emits the one-digit answer and newline as two bytes.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Rust implementation keeps the same bounded-remainder recurrence, reads the whole input into Vec<u8>, filters ASCII digits and writes the two answer bytes directly. It avoids general-purpose numeric output formatting, but still stores the whole input. The simple String-based Rust source remains.

## Language notes

The readable basic implementations already provide source-verified qualifying coverage for Python; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

The C++ pair ties after applying the shared time floor, while the optimized receipt records lower memory. These paired observations support its role without establishing a general speedup.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1243_math.cpp](1243_math.cpp) | G++ 13.2 x64 | math | O(len N) | AC | 0.015 s | 380 KB | 11283900 |
| [1243_math.go](1243_math.go) | Go 1.14 x64 | math | O(len N) | AC | 0.046 s | 1060 KB | 11283901 |
| [1243_math.java](1243_math.java) | Java 1.8 | math | O(len N) | AC | 0.078 s | 400 KB | 11283907 |
| [1243_math.py](1243_math.py) | Python 3.12 x64 | math | O(len N) | AC | 0.046 s | 328 KB | 11283905 |
| [1243_math.rs](1243_math.rs) | Rust 1.75 x64 | math | O(len N) | AC | 0.046 s | 216 KB | 11283909 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1243_math_optimized.cpp](1243_math_optimized.cpp) | G++ 13.2 x64 | math | O(len N) | AC | 0.001 s | 84 KB | 11303584 |
| [1243_math_optimized.go](1243_math_optimized.go) | Go 1.14 x64 | math | O(len N) | AC | 0.015 s | 912 KB | 11303729 |
| [1243_math_optimized.rs](1243_math_optimized.rs) | Rust 1.75 x64 | math | O(len N) | AC | 0.031 s | 192 KB | 11328705 |
