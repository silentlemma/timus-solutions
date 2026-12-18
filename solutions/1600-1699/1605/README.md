# 1605. Devil's Sequence

[Timus 1605](https://acm.timus.ru/problem.aspx?space=1&num=1605) · difficulty 606 · math

Original problem by Alexander Ipatov, from the Ninth Ural State University Open Personal Contest, March 1, 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

x₀ = 0, x₁ = 1 and xₙ = (xₙ₋₁ + xₙ₋₂)/2. For 2 ≤ n ≤ 100000, how many
sixes does the decimal expansion of xₙ start with after the point? For
example, x₆ = 0.65625 starts with one.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

One integer n, 2 ≤ n ≤ 100000.

## Output

The number of leading sixes.

## Checking

The local tests use `judging: exact`: actual and expected output are compared as text after removing trailing whitespace with `rstrip()`. Leading spaces, extra tokens, leading zeros or a different number are rejected; trailing spaces/newlines are ignored. Print the integer count, including 0 when the first fractional digit is not 6. No floating-point tolerance or alternative witness is involved.

## Examples

### Example 1

Input:

```
6
```

Output:

```
1
```

## Solution

The recurrence has the characteristic roots 1 and −1/2, and the starting
values give xₙ = 2/3 − (−1)ⁿ·(2/3)·2⁻ⁿ. Since 2/3 = 0.666…, everything
depends on how far xₙ is from it and on which side.

A number starts with at least k sixes exactly when it lies in
[0.6…6, 0.6…6 + 10⁻ᵏ) with k sixes, that is between 2/3 − (2/3)·10⁻ᵏ and
2/3 + (1/3)·10⁻ᵏ. For even n, xₙ is below 2/3 by (2/3)·2⁻ⁿ, so it keeps k
sixes while 10ᵏ ≤ 2ⁿ. For odd n, xₙ is above by the same amount, so it
keeps them while 2·10ᵏ < 2ⁿ, that is 10ᵏ ≤ 2ⁿ⁻¹ (equality is impossible
for n ≥ 2). In both cases the answer is ⌊m·log₁₀ 2⌋ for m = n or n − 1,
one less than the number of decimal digits of 2ᵐ: `O(1)`.

The formula was checked against the decimal expansion of the exact
fractions for n < 200 and against the digit count of 2ᵐ.

Pitfalls:

- the side matters: x₃ = 0.75 has zero leading sixes and x₄ = 0.625 has one, so
  odd n use 2ⁿ⁻¹ instead of 2ⁿ;
- m·log₁₀ 2 can come close to an integer, but for n up to 10⁵ never
  closer than 1.5·10⁻⁵ (n = 28738), far more than the rounding error of a
  double (tests 08 to 10);
- simulating xₙ in floating point loses the gap to 2/3 after about 50
  steps, long before n = 100000.

## Optimized solutions

Java uses a fixed-point approximation of log₁₀ 2 and integer arithmetic. The approximation gives the exact floor for every allowed input. Submission 11318297 took 0.109 s and used 316 KB.

The approximation truncates log₁₀ 2 to 12 decimal places. Multiplication by m ≤ 10⁵ introduces an error below 10⁻⁷, smaller than the distance to the nearest integer given above.

Python uses a fixed-point approximation of log₁₀ 2 and integer arithmetic. The approximation gives the exact floor for every allowed input. Submission 11318410 took 0.078 s and used 404 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321853 · Go 1.14 x64 №11322280 · Java 1.8 №11322281 · Python 3.12 x64 №11322282 · Rust 1.75 x64 №11322283.

Go uses a fixed-point approximation of the logarithm that preserves the floor over the full input range. It reuses the input buffer to write the answer. Go 1.14 x64, submission 11322854. Time 0.031 → 0.031 s, memory 1060 → 284 KB.

Rust reads the ordinary integer n digit by digit into a u64 through a 64-byte C-runtime buffer. It clears the lowest bit to obtain m, multiplies by the stored constant 301029995663, and divides by 1000000000000. The input contains no scaled decimal; the fixed-point scale belongs only to the logarithm constant. Its C entry point and a six-byte output array avoid Rust standard I/O setup. Rust 1.75 x64, submission 11323310. Time 0.015 → 0.031 s, memory 244 → 48 KB.

## Language notes

All five teaching versions use the same closed form and floating-point log 10; C++, Go, Python and Rust already meet the current cached rating criteria. The separate teaching Java version is retained for clarity; its optimized integer version supplies qualifying Java coverage. All four optimized files qualify. Apply the shared policy in every language, using only time when measured memory is strictly below 1024 KB; teaching Go at 1060 KB still uses both metrics. The paired times and memory values above are Accepted observations, not a claim that lower memory always gives faster execution.

Java reads ASCII digits with System.in.read(), Go uses syscall.Read with a 16-byte array reused for output, Python reads fd 0 as bytes, and Rust uses the C calls described above. All parse the integer n. Each optimized file evaluates `(n & ~1) * 301029995663 / 1000000000000` with integer division (language-specific bit-clear syntax). The largest product is 30102999566300000, safely below the signed 64-bit limit, and the largest answer is 30102, which fits five decimal digits.

The arithmetic takes O(1) time and auxiliary space for the stated bounds and fixed-width values. Counting raw text of length I, parsing takes O(I) time; the Python files and teaching Rust retain O(I) input, while the optimized Go/Rust buffers and Java digit loop use fixed storage. The constant-time table entries describe the mathematical computation, not an unbounded input stream. The floor was independently checked against exact powers of two for all 50000 allowed even exponents and against exact recurrence fractions for 2 ≤ n < 200. All nine source files and their Accepted receipt bindings are unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1605_math.cpp](1605_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 112 KB | 11321853 |
| [1605_math.go](1605_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1060 KB | 11322280 |
| [1605_math.java](1605_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1572 KB | 11322281 |
| [1605_math.py](1605_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.093 s | 444 KB | 11322282 |
| [1605_math.rs](1605_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 244 KB | 11322283 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1605_math_optimized.java](1605_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 316 KB | 11318297 |
| [1605_math_optimized.py](1605_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 404 KB | 11318410 |
| [1605_math_optimized.go](1605_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 284 KB | 11322854 |
| [1605_math_optimized.rs](1605_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 48 KB | 11323310 |
