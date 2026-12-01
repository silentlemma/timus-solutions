# 1243. What is left after seven dwarfs share

[Timus 1243](https://acm.timus.ru/problem.aspx?space=1&num=1243) · difficulty 49 · math

Original problem by Stanislav Vasilyev, from the Ural State University Personal Contest, March 1, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Seven dwarfs share N equal things (1 ≤ N ≤ 10⁵⁰) equally, and whatever
cannot be shared goes to Snow White. How many things does Snow White get?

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

Optimized C++ folds digits with getchar and emits the one-digit answer plus newline using putchar, without storing the number. Its paired Accepted is 0.001 s / 84 KB, compared with 0.015 s / 380 KB for simple C++. These are different raw times; under the shared 0.015 s comparison floor they tie. Keep the raw pair and do not claim a portable sub-tick acceleration.

The optimized Go solution reads the digits byte by byte from a 128-byte
buffered reader instead of reading the number as a string with
`fmt.Scan`, and writes the one-digit answer as two bytes: 0.015 s
instead of 0.046 s and 912 KB instead of 1060 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1243_math_optimized.rs` keeps the same bounded-remainder recurrence, reads the whole input into Vec<u8>, filters ASCII digits and writes the two answer bytes directly. It avoids general-purpose numeric output formatting, but still stores the whole input. The simple String-based Rust source remains.

Accepted #11328705 (Rust 1.75 x64): **0.031 s / 192 KB**. Archived comparison: `1243_math.rs` (Rust 1.75 x64) — 0.046 s / 216 KB (#11283909).

## Language notes

Only simple [1243_math.py](1243_math.py) converts the entire decimal token with int(N)%7. Distinct [1243_math_optimized.py](1243_math_optimized.py) scans the retained line with Horner's rule; it does not create the large integer. Its Accepted#11324264 is 0.062 s / 316 KB versus0.046 s / 328 KB for the base, so the recorded time is higher. The source-bound cache qualifies both by time only below 1024 KB using ordinary ranking (the second qualifies by top 15%). Both C++ and simple Java qualify by time; both Rust versions use their applicable sparse exact-compiler reference. Simple Go 1060 KB misses its required metrics and remains teaching; fast Go 912 KB qualifies by time against its sparse exact-compiler reference. The shared [rating criteria](../../RATING_CRITERIA.md) apply; no copied fast file or separate gain rule is needed.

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
