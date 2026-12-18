# 1180. Who wins when stones are taken in powers of two

[Timus 1180](https://acm.timus.ru/problem.aspx?space=1&num=1180) · difficulty 89 · games

Original problem by Dmitry Filimonenkov, from the Third USU Personal Programming Contest, Ekaterinburg, February 16, 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `1 ≤ N ≤ 10²⁵⁰` stones. Two players take turns removing a power of
two (1, 2, 4, 8, …) stones; whoever takes the last stone wins. Say who
wins with best play, and if it is the first player, the smallest number
of stones the first move can take and still win.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`, a positive decimal integer, 1<=N<=10²⁵⁰, on one line. Its
representation has at most 251 digits; the numerical upper bound
still applies, so arbitrary 251-digit values are not permitted.

## Output

Print the winner (`1` or `2`) on the first line. Only when the first player
wins, print the smallest winning first move on the second line.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
25
```

Output:

```
1
1
```

## Solution

No power of two is divisible by 3, so from a multiple of 3 every move
leaves a pile that is not a multiple of 3. From any other pile, taking 1
or 2 stones, the remainder modulo 3, leaves a multiple of 3. Zero is a
multiple of 3, so the player who always leaves a multiple of 3 takes the
last stone. The second player wins exactly when `N` is divisible by 3;
otherwise the first player wins, and the smallest winning move is
`N mod 3`, because no move of 1 or 2 other than that one leaves a
multiple of 3. `N mod 3` is the digit sum modulo 3. `O(digits)`.

Let D be the number of decimal digits.

Storage facts for the retained implementations, including input and output: C++/Go/Java/Python/Rust (basic): `O(D)`; Java (separate retained alternative): `O(1)`. Here I denotes input bytes; N/n is the item count, D the digit or distinct-name count as defined above, L the relevant text/line length and B fixed I/O storage or a longest-token buffer. Bounded canonical fields can make these input terms constant. The mathematical algorithm and the time bounds in the solution tables are unchanged.

D<=251 bounds the full digit sum by 2259, so native accumulators cannot overflow.

Pitfalls:

- `N` has up to 251 digits, so a 64-bit integer is insufficient;
- the winning move must be the smallest one, and both 1 and 2 are powers
  of two, so the remainder itself is it.

The answers were checked against a direct game search for every `N` up to
399.

## Optimized solutions

The Java streaming variant sums digits as they arrive through System.in.read and emits the short answer without retaining the number string. It uses O(1) algorithmic state and bounded I/O buffers. The readable string-based implementations remain.

## Language notes

The readable basic implementations already provide source-verified qualifying coverage for C++, Python, Rust; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1180_games.cpp](1180_games.cpp) | G++ 13.2 x64 | games | O(digits) | AC | 0.015 s | 384 KB | 11283296 |
| [1180_games.go](1180_games.go) | Go 1.14 x64 | games | O(digits) | AC | 0.015 s | 1104 KB | 11283304 |
| [1180_games.java](1180_games.java) | Java 1.8 | games | O(digits) | AC | 0.125 s | 1568 KB | 11283311 |
| [1180_games.py](1180_games.py) | Python 3.12 x64 | games | O(digits) | AC | 0.078 s | 400 KB | 11283308 |
| [1180_games.rs](1180_games.rs) | Rust 1.75 x64 | games | O(digits) | AC | 0.015 s | 212 KB | 11283312 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1180_games_optimized.java](1180_games_optimized.java) | Java 1.8 | games | O(digits) | AC | 0.093 s | 328 KB | 11303452 |
