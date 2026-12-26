# 2104. Folding a two-sided strip until it shows one colour

[Timus 2104](https://acm.timus.ru/problem.aspx?space=1&num=2104) · difficulty 375 · games

Original problem by Nikita Sivukhin, from the Ural FU Junior Championship 2016.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A 1 × n strip has colours A and B on its squares, on both sides. Alice
and Bob take turns, Alice first; a turn folds the strip in half (only
when its length is even), inwards or outwards. If after a turn the strip
shows a single colour on both sides, A means Alice wins and B means Bob
wins, whoever made the fold. If the player to move cannot fold and
nobody has won, it is a draw. Who wins with best play? The limits are
2 seconds and 64 MB.

Each player first seeks a win. If a win cannot be forced, that player prefers a draw to a loss.

## Input

The first line contains integer n,1 ≤ n ≤ 500000. The next two lines each contain exactly n uppercase letters A/B, describing the two faces. Characters directly below each other are opposite sides of the SAME square; the second row is not initially reversed.

## Output

`Alice`, `Bob` or `Draw`.

## Checking

Local judging is exact: run_tests.same compares the COMPLETE actual and expected strings after rstrip(). Only whole-output trailing whitespace is ignored. Case, leading whitespace, internal spaces and extra output remain significant. Output exactly Alice, Bob or Draw. A uniform initial odd strip still draws: winning is checked only AFTER a legal fold.

## Examples

### Example 1

Input:

```
4
BBAB
BBBA
```

Output:

```
Bob
```

### Example 2

Input:

```
5
ABABA
BABAB
```

Output:

```
Draw
```

### Example 3

Input:

```
6
AAAAAA
BABABB
```

Output:

```
Alice
```

## Solution

A fold puts the right half on top of or below the left half. One way the
outside faces are the left half of the top side and the reversed right
half of the top side; the other way they are the reversed right half of
the bottom side and the left half of the bottom side. The faces that end
up inside are never seen again. So every position has at most two moves,
each halving the length, and the game has at most log₂ n ≈ 19 levels.

A plain minimax over this tree is enough: after each fold check whether
the new strip shows one colour; otherwise recurse with the other player
to move, and an odd length is a draw. Each player takes the result that
is best for their own side, stopping as soon as a move wins. Level k has
at most 2ᵏ strips of length n / 2ᵏ, so the work is O(n log n).

In the own first example, folding from the top gives BB/BA, while folding from the bottom gives AB/BB. In either case Bob can select the uniform BB face and win. In the second, length 5 admits no first fold, hence Draw. In the third Alice selects the uniform A face and wins after the first fold, at length 3.

Let d be the exponent of 2 dividing n, the maximum number of legal folds; d≤18 under n≤500000, so a root-to-leaf path has at most 19 states. With I input bytes, simple versions and slice-based C++/Go take O(I+n*(1+d)) time, hence O(I+n*log(n)); copies and scans contribute O(n) per level. Along one recursion path the copied lengths form a geometric sum, so simple auxiliary storage is O(n), not O(n*log(n)); Python/simple Rust also retain O(I) full-input text. Slice versions keep the two faces O(n) plus O(d) stack. Optimized Java builds two prefix arrays and has O(n) game-tree nodes with O(1) uniform checks: O(I+n) time and O(n) storage. The bound is worst-case; short-circuiting can reduce visited nodes. Mode 4 of the generator has n=500000=15625*2^5, allowing FIVE folds, not two.

## Optimized solutions

C++ represents faces as oriented string views, and Go uses oriented slices over one allocation of 2n bytes. Each fold exposes the left half and mirrored right half of the selected side; the other side becomes internal and never affects a later position. Logical orientation is stored separately so branches share the input without copying. A uniform selected face wins immediately. Java instead stores the original side, start, direction and length, and uses prefix counts of A to check uniformity in O(1). The total Java bound is O(I+n), while scanning slice views takes O(I+n(1+d)), where d is the exponent of two dividing n. The retained optimized runs improve time, or tie time with lower memory, over their corresponding basic versions. Source comments explain the Go views; any change to that source requires a new Accepted.

## Language notes

All five simple implementations remain available. The basic Rust source has an individual algorithm review against the Accepted C++ reference because no eligible foreign Rust submissions exist; no numerical rank is claimed. Its slower additional slice variant is preserved privately. The Java input path uses nextInt and direct read; unused generic helpers do not change this algorithm. Go reads each contiguous row with io.ReadFull; EOF just after the final row character is valid. Use the shared [rating criteria](../../../docs/RATING_CRITERIA.md) and source-bound qualitative review where a numerical cohort is absent.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2104_games.cpp](2104_games.cpp) | G++ 13.2 x64 | games | O(I+n*(1+d)) time; O(n) space | AC | 0.046 s | 3812 KB | 11325592 |
| [2104_games.go](2104_games.go) | Go 1.14 x64 | games | O(I+n*(1+d)) time; O(n) space | AC | 0.046 s | 8076 KB | 11294757 |
| [2104_games.java](2104_games.java) | Java 1.8 | games | O(I+n*(1+d)) time; O(n) space | AC | 0.125 s | 14904 KB | 11325571 |
| [2104_games.py](2104_games.py) | Python 3.12 x64 | games | O(I+n*(1+d)) time; O(I+n) space | AC | 0.265 s | 3968 KB | 11294760 |
| [2104_games.rs](2104_games.rs) | Rust 1.75 x64 | games | O(I+n*(1+d)) time; O(I+n) space | AC | 0.015 s | 2132 KB | 11294764 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2104_games_optimized.cpp](2104_games_optimized.cpp) | G++ 13.2 x64 | games | O(I+n*(1+d)) time; O(n) space | AC | 0.015 s | 1424 KB | 11310425 |
| [2104_games_optimized.go](2104_games_optimized.go) | Go 1.14 x64 | games | O(I+n*(1+d)) time; O(n) space | AC | 0.031 s | 1916 KB | 11345739 |
| [2104_games_optimized.java](2104_games_optimized.java) | Java 1.8 | games | O(I+n) time; O(n) space | AC | 0.125 s | 5032 KB | 11325036 |
