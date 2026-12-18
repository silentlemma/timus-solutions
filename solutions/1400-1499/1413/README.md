# 1413. Displacement on an Eight-Direction Keypad

[Timus 1413](https://acm.timus.ru/problem.aspx?space=1&num=1413) · difficulty 180 · simulation

Original problem by Stanislav Vasiliev, from the Ural State University Championship, October 29, 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Start at the origin on a numeric keypad with 8 north and 6 east. Each direction key moves one metre, including diagonals. Key 5 leaves the position unchanged. Stop at the first 0 or the end of input. Find the final displacement.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

A sequence of at most 10⁶ digits from 0 to 9.

## Output

Print the east and north displacements X Y in metres, with absolute or relative error at most 10⁻¹⁰.

## Checking

The checker independently counts opposite keys up to 0 and computes both coordinates with 50-digit decimal arithmetic. It requires two finite decimal numbers and checks each error against 10⁻¹⁰ · max(1, |expected|).

## Examples

### Example 1

Input:

```
69520444
```

Output:

```
1.70710678118655 -0.29289321881345
```

## Solution

Count keys before the first 0. On each axis, let s be the signed number of straight steps and d the signed number of diagonal steps. Each diagonal contributes 1/√2 in magnitude, so the coordinate is z = s + d/√2. Counting in integers avoids rounding at each step. The example uses 6, 9, 5 and 2, then ignores the remaining commands.

For binary64 the coefficient error is below 5·10⁻¹⁷. Including multiplication, the error is below 1.3·10⁻¹⁶·|d| for d ≠ 0. If |z| ≤ 2, cancellation and |s|+|d| ≤ 10⁶ imply |d| ≤ (10⁶+2)/(1+1/√2) < 585789. This leaves less than 7.7·10⁻¹¹ absolute error even after addition and printing 14 decimals. For |z| > 2 the product error is at most 1.3·10⁻¹⁰ and the relative tolerance covers it plus rounding. Ten decimals alone can fail on gen5.

## Optimized solutions

The compact versions count in fixed blocks. Python counts each digit in the useful part of a block. Java uses floor(10¹⁸/√2) = 707106781186547524 and splits the coefficient into two base-10⁹ parts to keep products in long. Floor division propagates borrows for negative coordinates. The error over a million steps is below 10⁻¹². It prints 18 fractional digits.

## Language notes

For n input bytes the worst-case time is O(n). Basic versions may store a full token, line or input and use O(n) space. The block versions use O(1) space.

The recorded runs improve both time and memory in Java and Python. At the effective timing resolution, C++, Go and Rust use less memory without a time penalty. For this comparison times below 0.015 s count as 0.015 s.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1413_simulation.cpp](1413_simulation.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 1836 KB | 11341377 |
| [1413_simulation.go](1413_simulation.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.015 s | 3184 KB | 11341379 |
| [1413_simulation.java](1413_simulation.java) | Java 1.8 | simulation | O(n) | AC | 0.109 s | 5756 KB | 11341380 |
| [1413_simulation.py](1413_simulation.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.078 s | 3032 KB | 11341383 |
| [1413_simulation.rs](1413_simulation.rs) | Rust 1.75 x64 | simulation | O(n) | AC | 0.015 s | 2132 KB | 11341384 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1413_simulation_optimized.go](1413_simulation_optimized.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.015 s | 1016 KB | 11341422 |
| [1413_simulation_optimized.java](1413_simulation_optimized.java) | Java 1.8 | simulation | O(I) time; O(1) auxiliary space | AC | 0.093 s | 376 KB | 11327528 |
| [1413_simulation_optimized.py](1413_simulation_optimized.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.062 s | 540 KB | 11341391 |
| [1413_simulation_optimized.rs](1413_simulation_optimized.rs) | Rust 1.75 x64 | simulation | O(n) | AC | 0.015 s | 240 KB | 11341430 |
| [1413_simulation_optimized.cpp](1413_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.001 s | 96 KB | 11341385 |
