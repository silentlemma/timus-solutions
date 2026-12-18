# 1794. Choosing a Starting Position in a Circle

[Timus 1794](https://acm.timus.ru/problem.aspx?space=1&num=1794) · difficulty 197 · implementation

Original problem by Vladislav Isenbaev (prepared by Oleg Dolgorukov), from the Ural Regional Team Programming Contest 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

n students sit in a circle, numbered 1 to n clockwise, and will speak
one after another clockwise. Student i would like to speak aᵢ-th.
Choose who speaks first so that as many students as possible speak
exactly at the turn they want. Any best choice is accepted.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

The first line contains n (2 ≤ n ≤ 10⁵). The second gives n integers a₁, …, aₙ (1 ≤ aᵢ ≤ n) in clockwise order.

## Output

The number of the student who starts.

## Checking

The checker reads one decimal index in 1..n and recomputes the scores. It accepts any maximum, even if the stored sample uses a different starting position. The second example illustrates a tie.

## Examples

### Example 1

Input:

```
5
3 4 3 4 2
```

Output:

```
4
```

### Example 2

Input:

```
6
6 1 2 6 1 2
```

Output:

```
5
```

## Solution

If student k starts, student i speaks at turn ((i−k) mod n)+1. Solving for the start that gives the desired turn aᵢ yields exactly one vote, k=((i−aᵢ) mod n)+1. Each satisfied wish corresponds to exactly one such vote and conversely, so counting votes and selecting a maximum is optimal. Reading n wishes is necessary: O(n) time and O(n) counters, without sorting starts or trying every rotation.

## Optimized solutions

C++ reads blocks of bytes and uses zero-based counters. The difference i−aᵢ is strictly between −n and n, so adding n once to a negative result replaces two remainder operations. Both recorded time and memory decreased.

## Language notes

Python already gives a nonnegative remainder. Rust uses rem_euclid. Python and Rust keep the input in memory, whereas Go scans words and Java reads bytes. Every version uses O(n) space for bounded-width input and keeps the first maximum.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1794_implementation.cpp](1794_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.078 s | 572 KB | 11341612 |
| [1794_implementation.go](1794_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 2436 KB | 11341610 |
| [1794_implementation.java](1794_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 796 KB | 11341609 |
| [1794_implementation.py](1794_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.125 s | 8248 KB | 11341608 |
| [1794_implementation.rs](1794_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.046 s | 2128 KB | 11341611 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1794_implementation_optimized.cpp](1794_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 520 KB | 11308385 |
