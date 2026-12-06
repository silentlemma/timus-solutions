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

Let D be the number of decimal digits and I the input bytes. Simple C++/Go/Java retain the decimal string, O(D) storage; Java also creates a D-character array. Simple Rust retains the complete input, O(I). Simple Python reads the line and constructs an arbitrary-precision integer of O(D) bits before modulo; every legal value here fits 167 bits, so its library conversion is used only in this bounded domain, not claimed linear for arbitrary precision. The explicit digit recurrence takes O(D) time and O(1) arithmetic state. Fast C++ streams via getchar; fast Go uses a fixed 128-byte reader, both independent of D beyond buffers. Fast Python still retains its input line, O(D), despite scalar remainder state; fast Rust still reads all bytes into a Vec, O(I), before scanning. Neither of those latter files is a streaming-input space optimization.

## Optimized solutions

Optimized C++ folds decimal digits with `getchar`, updating the remainder as (rest*10+digit)%7, then emits the one-digit answer and a newline with `putchar`. It never stores the full number.

The optimized Go solution reads digits from a 128-byte buffered reader instead of storing the number as a string through `fmt.Scan`. It emits the one-digit answer and newline as two bytes.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Rust implementation keeps the same bounded-remainder recurrence, reads the whole input into Vec<u8>, filters ASCII digits and writes the two answer bytes directly. It avoids general-purpose numeric output formatting, but still stores the whole input. The simple String-based Rust source remains.

## Language notes

The basic Python version converts the complete decimal token with int(N)%7. Its distinct optimized counterpart applies Horner's rule to the retained line and never constructs that large integer. Both provide qualifying Python coverage under the shared [rating criteria](../../RATING_CRITERIA.md). Simple C++ and Java already qualify, and both Rust versions use the applicable sparse-compiler comparison. The simple Go implementation remains a readable teaching version; the separate fast Go version supplies qualifying coverage. No duplicate fast file is needed.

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
| [1243_math_optimized.py](1243_math_optimized.py) | Python 3.12 x64 | math | O(len N) | AC | 0.062 s | 316 KB | 11324264 |
| [1243_math_optimized.rs](1243_math_optimized.rs) | Rust 1.75 x64 | math | O(len N) | AC | 0.031 s | 192 KB | 11328705 |
