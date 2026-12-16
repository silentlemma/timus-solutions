# 1023. Choosing the move limit that lets the second player win

[Timus 1023](https://acm.timus.ru/problem.aspx?space=1&num=1023) · difficulty 218 · games, number_theory

Original problem from the Second Team Programming Contest for Schoolchildren of the Sverdlovsk Region, October 7, 2000. Original author: Leonid Volkov.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Two players take turns removing from 1 to `L` buttons from a pile of `K`
buttons; whoever takes the last button wins. The first player has chosen
`K` (`3 ≤ K ≤ 10^8`); now the second player chooses `L` with `2 ≤ L < K`.
Find the smallest `L` with which the second player wins against any play of
the first, or print 0 if there is none.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

The only line contains the integer K (3 ≤ K ≤ 10⁸).

## Output

The smallest winning `L`, or 0.

## Checking

The checker compares the answer tokens in order, ignoring whitespace differences.

## Examples

### Example 1

Input:

```
8
```

Output:

```
3
```

### Example 2

Input:

```
35
```

Output:

```
4
```

## Solution

With moves of `1..L`, losing positions for the player to move are
exactly multiples of `L + 1`, including the empty pile. From a positive
multiple every legal move leads to a non-multiple. From a non-multiple,
removing its remainder modulo `L + 1` leaves a multiple; this is a legal
move and never exceeds the pile. Induction therefore proves the claim.
The second player can force a win exactly when `(L + 1)` divides `K`.

We need the smallest divisor `d ≥ 3`, and the answer is `L = d − 1`.
The divisor `d = K` is always legal, so the answer is never zero for
valid input. The simple versions try every integer divisor `3..sqrt(K)`
in order. If none divides, the complementary smaller factor of a divisor
above the square root can only be 1 or 2. Thus the remaining answer uses
`d = K/2` if that is an integer at least 3, otherwise `d = K`.
In particular, `K = 4` must give `d = 4`, not 2. The first discovered
divisor is minimal, proving the result. Time `O(sqrt(K))`, auxiliary
space `O(1)`. All five original Accepted bases are retained unchanged.

## Optimized solutions

Java tests 3 and 4, then only odd candidates starting at 5. Every even divisor above 4 either has 4 as a divisor or has a smaller odd prime factor, so skipping it is safe. Rust scans consecutive candidates and compares d with K/d to avoid squaring. Both use O(√K) time and O(1) space.

## Language notes

Java reads one token and the largest square tested is at most 10001², safely within int. Rust uses byte input and output. Java improved both measurements. Rust used less memory at equal time.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1023_games_number_theory.cpp](1023_games_number_theory.cpp) | G++ 13.2 x64 | games, number_theory | O(sqrt(K)) | AC | 0.015 s | 128 KB | 11278278 |
| [1023_games_number_theory.go](1023_games_number_theory.go) | Go 1.14 x64 | games, number_theory | O(sqrt(K)) | AC | 0.031 s | 1072 KB | 11278279 |
| [1023_games_number_theory.java](1023_games_number_theory.java) | Java 1.8 | games, number_theory | O(sqrt(K)) | AC | 0.109 s | 1576 KB | 11278281 |
| [1023_games_number_theory.py](1023_games_number_theory.py) | Python 3.12 x64 | games, number_theory | O(sqrt(K)) | AC | 0.078 s | 400 KB | 11278280 |
| [1023_games_number_theory.rs](1023_games_number_theory.rs) | Rust 1.75 x64 | games, number_theory | O(sqrt(K)) | AC | 0.015 s | 220 KB | 11278282 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1023_games_number_theory_optimized.java](1023_games_number_theory_optimized.java) | Java 1.8 | games, number_theory | O(sqrt(K)) time; O(1) space | AC | 0.093 s | 344 KB | 11341751 |
| [1023_games_number_theory_optimized.rs](1023_games_number_theory_optimized.rs) | Rust 1.75 x64 | games, number_theory | O(√K) | AC | 0.015 s | 56 KB | 11325081 |
