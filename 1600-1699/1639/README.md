# 1639. Chocolate 2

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

## Acceptance update

Refreshed files: [1639_parsing_implementation_optimized.rs](1639_parsing_implementation_optimized.rs). Their new exact-source Accepted results are listed in the solution tables. Earlier comparison measurements and rankings for these files refer to preceding source snapshots and are retained as historical evidence. The cached audit confirms qualifying coverage in every available language. Teaching versions are retained for clarity; a source that also serves as the fast version must meet the performance criterion.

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

Java reads the two numbers manually with `System.in.read` instead of Scanner, and tests whether m·n is even. Accepted #11303628 is 0.109 s / 372 KB versus the teaching #11288464 at 0.125 s / 1608 KB. The times differ by about one displayed timer tick; this one pair does not prove a stable speedup.

Python reads byte tokens and tests m·n directly: #11301875 is 0.078 s / 404 KB, versus 0.078 s / 412 KB for the teaching file. Both remain available.

Go [1639_games_optimized.go](1639_games_optimized.go) reads the whole input with ioutil.ReadAll, scans decimal bytes with an index and calls os.Stdout.WriteString with the chosen fixed answer. It has no reusable output buffer and performs no decimal output conversion. #11328578 is 0.031 s / 908 KB versus #11288462 at 0.031 s / 1132 KB. Full-input storage remains O(I).

Rust [1639_parsing_implementation_optimized.rs](1639_parsing_implementation_optimized.rs) reads through a fixed 4096-byte native buffer and writes the fixed answer with a loop handling partial writes. Its current exact-source #11330235 is 0.031 s / 48 KB. Earlier #11329177 was 0.031 s / 52 KB for the preceding snapshot; teaching #11303478 is 0.046 s / 236 KB. These are separate paired measurements, not mixed metrics. The platform-specific native calls keep their existing safety/error checks.

## Language notes

The game invariant gives O(1) bounded arithmetic and state; m·n≤2500 fits even 16 unsigned bits. For I raw input bytes, parsing takes O(I). Teaching C++/Go/Java stream values with fixed numeric state; teaching Python holds a line, teaching Rust a complete String, and optimized Python/Go read all input, requiring O(I) storage. Native Rust keeps a fixed input buffer and fixed answer bytes instead.

The current cached audit finds qualifying teaching C++, Python and Rust and qualifying optimized Go/Java; all four optimized alternatives qualify. Preserve simple Go/Java for clarity without requiring the optimized speed target. The common [rating criteria](../../RATING_CRITERIA.md) apply to every family, including time only strictly below 1024 KB and the stated small-cohort/tick rules. No first-place-only requirement or duplicated base file is needed. All nine source files, meaningful comments and paired table measurements remain unchanged.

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
