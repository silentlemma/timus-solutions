# 1864. Sharing the Cost of Surplus Juice

[Timus 1864](https://acm.timus.ru/problem.aspx?space=1&num=1864) · difficulty 177 · math

Original problem: folklore (prepared by Daniil Ayzenshteyn), from the Open Ural FU Championship, 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Each of n friends buys aᵢ litres of juice. They share the total equally with a host who bought none. The host distributes 100 roubles among the friends in proportion to the amount each supplied beyond their own consumption. Find each payment rounded down.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

The first line contains integer n (2 ≤ n ≤ 100). The second contains n integers aᵢ (0 ≤ aᵢ ≤ 100) with positive sum.

## Output

Print n integer payments in input order on one line.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
4
9 6 1 4
```

Output:

```
71 28 0 0
```

### Example 2

Input:

```
2
6 9
```

Output:

```
20 80
```

## Solution

Let S be the total juice and c=S/(n+1) each person's consumption, including the host. Friend i supplies max(0,a_i-c) litres for others; the host's 100 roubles are shared proportionally to those positive amounts. Multiply by n+1 to compute exact integer credits e_i=max(0,a_i(n+1)-S). The answer is floor(100 e_i/D), D=sum(e_i). Before clipping, sum(a_i(n+1)-S)=S>0, so D≥S>0. No division by zero is possible. Rounding each share down may leave undistributed money; do not adjust answers to sum to 100.

The simple C++/Go/Java/Rust programs compute S, all credits and their common denominator once: O(n) time, O(n) auxiliary storage for arrays/vectors and any retained output. Simple Python recomputes sum(over) inside the generator for EVERY answer; n sums of n credits make O(n²) time, still O(n) stored values. It is a correct teaching version and remains. Python and simple Rust also retain whole input: O(n+I) peak space and O(I) reading time for I input bytes. Stored magnitudes are bounded by the statement, so this is a fixed-word arithmetic model.

Here S≤10000, a_i(n+1)≤10100, each credit≤10100 and D≤(n+1)S≤1010000. Each numerator 100 e_i≤1010000, so signed 32-bit arithmetic suffices; i64 ports are also safe. Since each e_i≤D, every answer is 0..100. Zero purchases and purchases exactly equal to consumption receive zero.

In the first example S=20, each of five people drinks 4. Positive surpluses are 5 and 2 litres; payouts floor(500/7)=71 and floor(200/7)=28, with two zeros and one rouble left. In the second, S=15 and each drinks 5: surpluses 1 and 4 yield 20 and 80. The host also drinks; omitting him changes the allocation.

## Optimized solutions

The optimized Python implementation sums the credits once before division, cutting the arithmetic from O(n²) to O(n). It flushes the streams before the immediate exit. It retains O(n+I) storage. C++ uses two fixed arrays for at most 100 friends. Go and Java reuse the purchase array for credits and write bytes directly. Each payout needs at most three digits plus one separator. All three take linear time. C++ has constant explicit storage at this capacity, Go and Java use O(n).

## Language notes

For comparison the archive counts times below 0.015 s as 0.015 s. Thus the two C++ results tie on effective time, with less memory in the fixed-array version. The Go versions tie on displayed time and the byte-oriented one uses less memory. Java improves both measurements. Python is faster at a higher memory cost. The basic Rust version meets the criteria directly.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1864_math.cpp](1864_math.cpp) | G++ 13.2 x64 | math | O(n) time; O(n) space | AC | 0.001 s | 180 KB | 11341478 |
| [1864_math.go](1864_math.go) | Go 1.14 x64 | math | O(n) time; O(n) space | AC | 0.031 s | 1096 KB | 11341482 |
| [1864_math.java](1864_math.java) | Java 1.8 | math | O(n) time; O(n) space | AC | 0.156 s | 1680 KB | 11341485 |
| [1864_math.py](1864_math.py) | Python 3.12 x64 | math | O(n²) time; O(n+I) space | AC | 0.078 s | 388 KB | 11341490 |
| [1864_math.rs](1864_math.rs) | Rust 1.75 x64 | math | O(n) time; O(n+I) space | AC | 0.015 s | 228 KB | 11341496 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1864_math_optimized.cpp](1864_math_optimized.cpp) | G++ 13.2 x64 | math | O(n) time; O(1) space | AC | 0.015 s | 112 KB | 11341501 |
| [1864_math_optimized.java](1864_math_optimized.java) | Java 1.8 | math | O(n) time; O(n) space | AC | 0.078 s | 360 KB | 11341502 |
| [1864_math_parsing_implementation_optimized.py](1864_math_parsing_implementation_optimized.py) | Python 3.12 x64 | math, parsing, implementation | O(n) time; O(n+I) space | AC | 0.062 s | 656 KB | 11341507 |
| [1864_parsing_optimized.go](1864_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(n) space | AC | 0.031 s | 800 KB | 11341511 |
