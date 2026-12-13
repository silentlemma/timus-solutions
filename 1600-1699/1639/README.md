# 1639. Parity of Chocolate Breaks

[Timus 1639](https://acm.timus.ru/problem.aspx?space=1&num=1639) · difficulty 32 · games

Original problem by Alexander Pronchenkov (prepared by Ivan Burmistrov), from the USU Junior Contest, October 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Two players alternately split a rectangular m×n grid of unit cells. A move chooses one current rectangular piece and breaks it into two along a full groove. Passing is forbidden; a player with no legal move loses, when all pieces are 1×1. Determine whether moving first or second guarantees victory.

Time limit: 1 second. Memory limit: 64 MB.

## Input

One line contains two integers m and n (1 ≤ m, n ≤ 50).

## Output

`[:=[first]` if moving first wins, otherwise `[second]=:]`.

## Checking

The repository uses `judging: tokens`: require exactly one token equal to `[:=[first]` or `[second]=:]`, as appropriate. Leading/trailing whitespace is ignored. Case, brackets and punctuation are significant; extra or missing tokens and a different spelling fail. It does not accept a strategy or an alternative witness.

## Examples

### Example 1

Input:

```
3 6
```

Output:

```
[:=[first]
```

### Example 2

Input:

```
5 7
```

Output:

```
[second]=:]
```

## Solution

Every move turns one piece into two, so it raises the number of pieces
by exactly one. The game starts with one piece and ends with m · n, so
it always lasts m · n − 1 moves, whatever the players do. The first
player makes the last move, and wins, exactly when m · n − 1 is odd,
that is, when m · n is even. `O(1)`.

Pitfalls:

- no strategy matters, so there is nothing to search;
- a 1 × 1 bar allows no move, so the first player loses at once
  (test 03).

## Optimized solutions

Java reads the two numbers manually with `System.in.read` instead of Scanner, and tests whether m·n is even.

Python reads byte tokens and tests the parity of m*n directly.

The optimized Go version reads the whole input with ioutil.ReadAll, scans decimal bytes with an index and calls os.Stdout.WriteString with the chosen fixed answer. It has no reusable output buffer and performs no decimal output conversion. Full-input storage remains O(I).

The optimized Rust version reads through a fixed 4096-byte native buffer and writes the fixed answer with a loop handling partial writes. The platform-specific native calls keep their existing safety/error checks.

## Language notes

The game invariant gives O(1) bounded arithmetic and state; m·n≤2500 fits even 16 unsigned bits. For I raw input bytes, parsing takes O(I). Teaching C++/Go/Java stream values with fixed numeric state; teaching Python holds a line, teaching Rust a complete String, and optimized Python/Go read all input, requiring O(I) storage. Native Rust keeps a fixed input buffer and fixed answer bytes instead.

Paired table comparisons with the shared time floor: Java: lower recorded time and memory; Python: equal comparison time and lower recorded memory; Go: equal comparison time and lower recorded memory; Rust: lower recorded time and memory. These observations support the retained roles; specialized parsing/output adds implementation detail, and individual runs do not establish repeatable causal speedups.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1639_games.cpp](1639_games.cpp) | G++ 13.2 x64 | games | O(1) | AC | 0.015 s | 120 KB | 11288461 |
| [1639_games.go](1639_games.go) | Go 1.14 x64 | games | O(1) | AC | 0.031 s | 1132 KB | 11288462 |
| [1639_games.java](1639_games.java) | Java 1.8 | games | O(1) | AC | 0.125 s | 1608 KB | 11288464 |
| [1639_games.py](1639_games.py) | Python 3.12 x64 | games | O(1) | AC | 0.078 s | 412 KB | 11288463 |
| [1639_games.rs](1639_games.rs) | Rust 1.75 x64 | games | O(1) | AC | 0.046 s | 236 KB | 11303478 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1639_games_optimized.java](1639_games_optimized.java) | Java 1.8 | games | O(1) | AC | 0.109 s | 372 KB | 11303628 |
| [1639_games_optimized.py](1639_games_optimized.py) | Python 3.12 x64 | games | O(1) | AC | 0.078 s | 404 KB | 11301875 |
| [1639_games_optimized.go](1639_games_optimized.go) | Go 1.14 x64 | games | O(1) | AC | 0.031 s | 908 KB | 11328578 |
| [1639_parsing_implementation_optimized.rs](1639_parsing_implementation_optimized.rs) | Rust 1.75 x64 | parsing, implementation | O(1) | AC | 0.031 s | 48 KB | 11330235 |
