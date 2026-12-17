# 1195. Who wins an unfinished game of noughts and crosses

[Timus 1195](https://acm.timus.ru/problem.aspx?space=1&num=1195) · difficulty 260 · games

Original problem by Leonid Volkov and Oleg Kats, from the Fifth Team Programming Championship for Schoolchildren, March 2, 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A 3×3 noughts-and-crosses board has exactly three crosses and three
noughts and no complete line yet; crosses moved first, so they move now.
Find the result with best play on both sides.

A winning line consists of three identical marks in one row, one column or either of the two diagonals.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Three lines of `X`, `O` and `#` for an empty cell.

## Output

`Crosses win`, `Ouths win` or `Draw`.

## Checking

The repository checker requires one answer line. It compares the tokens within that line, so spacing within a line is normalized but moving words onto another line is not equivalent. The permitted outputs are `Crosses win`, `Ouths win` and `Draw`.

## Examples

### Example 1

Input:

```
XXO
X#O
O##
```

Output:

```
Ouths win
```

### Example 2

Input:

```
XXO
OOX
###
```

Output:

```
Draw
```

### Example 3

Input:

```
XXO
XOO
###
```

Output:

```
Crosses win
```

## Solution

Only three cells are empty, so the whole game tree has at most
`3·2·1` lines of play. A plain minimax decides it: the side to move tries
every empty cell; a move that completes a line wins, otherwise the result
is the opposite of the opponent's best result from there; a full board is
a draw. `O(1)`.

Pitfalls:

- the side to move is always crosses, because both sides have made three
  moves;
- checking the player who just moved suffices because the other marks have not changed.
- the answer for noughts is spelled `Ouths win`.

## Optimized solutions

The compact C++ version mutates a fixed board and restores the chosen cell before returning. Java and Rust represent each side by a nine-bit mask and test the eight winning masks. Each move consumes an empty square, so the search has at most six complete move orders and needs no memoization. Time and space are O(1) for this board.

All three compact searches stop trying moves as soon as a win is attainable, since no outcome can improve on it. Restoring the board is common to both C++ versions. Compact C++ uses scanf and puts instead of streams. Java reads buffered bytes instead of using Scanner. Rust uses getchar and putchar instead of building a string for the entire input.

## Language notes

C++ used less memory at the same time. Java and Rust finished faster and used less memory. All versions search at most three plies.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1195_games.cpp](1195_games.cpp) | G++ 13.2 x64 | games | O(1) | AC | 0.015 s | 352 KB | 11283475 |
| [1195_games.go](1195_games.go) | Go 1.14 x64 | games | O(1) | AC | 0.015 s | 1084 KB | 11283476 |
| [1195_games.java](1195_games.java) | Java 1.8 | games | O(1) | AC | 0.109 s | 1544 KB | 11283479 |
| [1195_games.py](1195_games.py) | Python 3.12 x64 | games | O(1) | AC | 0.078 s | 560 KB | 11331067 |
| [1195_games.rs](1195_games.rs) | Rust 1.75 x64 | games | O(1) | AC | 0.046 s | 212 KB | 11283480 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1195_games_optimized.cpp](1195_games_optimized.cpp) | G++ 13.2 x64 | games | O(1) | AC | 0.015 s | 100 KB | 11309257 |
| [1195_games_optimized.java](1195_games_optimized.java) | Java 1.8 | games | O(1) | AC | 0.062 s | 356 KB | 11342559 |
| [1195_games_optimized.rs](1195_games_optimized.rs) | Rust 1.75 x64 | games | O(E!) search; O(E) stack | AC | 0.015 s | 64 KB | 11342505 |
