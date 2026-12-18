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

Let d be the exponent of 2 dividing n, the maximum number of legal folds; d≤18 under n≤500000, so a root-to-leaf path has at most 19 states. With I input bytes, simple versions and slice-based C++/Go/Rust take O(I+n*(1+d)) time, hence O(I+n*log(n)); copies and scans contribute O(n) per level. Along one recursion path the copied lengths form a geometric sum, so simple auxiliary storage is O(n), not O(n*log(n)); Python/simple Rust also retain O(I) full-input text. Slice versions keep the two faces O(n) plus O(d) stack. Optimized Java builds two prefix arrays and has O(n) game-tree nodes with O(1) uniform checks: O(I+n) time and O(n) storage. The bound is worst-case; short-circuiting can reduce visited nodes. Mode 4 of the generator has n=500000=15625*2^5, allowing FIVE folds, not two.

## Optimized solutions

`2104_games_optimized.java`. Keep the same fold minimax and outcomes Alice/Draw/Bob, but represent each exposed face by an original-side ID, start, direction±1 and length. Two original-side prefix-count arrays answer whether both newly exposed faces are allA or allB in O(1), without substring, reversal or repeated scans. Each recursive branch halves the length, so the search has O(n) nodes in the worst case and O(log n) stack depth; prefix construction also takes O(n). Total storage O(n). An odd current length still draws before a new fold; uniform colors win only after a fold, preserving the original game semantics and early minimax cutoffs.

Compared with `2104_games.java`: time 0.125 s → 0.125 s; memory 14 904 KB → 5 032 KB.

The C++, Go and Rust variants represent a face by a slice of the original strip and a reversal flag. A fold takes two subslices and flips the orientation of one. The exposed halves together contain exactly the cells of the chosen face, so a single scan of that face detects a uniform color. The minimax still takes O(n log n) time and uses only O(log n) stack space beyond the input.

The accepted Rust 1.75 x64 run takes 0.046 s versus 0.015 s for the base and uses 1 152 KB versus 2132 KB.

Current coverage distinguishes teaching files from qualifying ones. Java uses 2104_games_optimized.java: time 5/27 and memory 1/27 both pass top 10; the simple Java file has time 5/27 but memory 24/27 and fails. Its teaching-only star is removed. Python has 4 EXACT CPython 3.12 rivals: THIRD#10587512 at 0.671 s/47528 KB gives caps 0.77165 s/54657.20 KB; the single simple/fast file 0.265 s/3968 KB passes BOTH and needs no star or identical copy. C++ optimized time 1/46 and memory 2/46 pass; base time 23/46 and memory 12/46 fail. Go has 2 EXACT rivals: SECOND#10537351 at 0.906 s/5832 KB gives caps 1.04190 s/6706.80 KB. Optimized 0.015 s/1896 KB passes BOTH; base 0.046 s/8076 KB fails memory despite time rank 1/3. Rust has ZERO foreign rivals even after all-version fallback, so numerical ranking is UNKNOWN. Its unchanged simple source is covered by individual algorithm review against the unchanged Accepted optimized C++ reference; the distinct optimized Rust source is retained with its existing unknown-ranking marker, not called a measured failure.

## Language notes

Shared [rating criteria](../../RATING_CRITERIA.md): ordinary top 10 OR top 15%, ties share a rank and the percent cutoff rounds up. With 1–10 EXACT-compiler rivals, reference 1/2/3 plus 15% and at least one timer tick REPLACES ranks. Our memory<1024 KB waives memory; otherwise both metrics must pass. Every current row here uses at least 1024 KB, so BOTH metrics apply. Exclude our author and foreign times below 0.015 s BEFORE cohort selection; floor only our own faster times. No separate first-place goal,30%-improvement alternative or ID/date cutoff. Preserve all paired Accepted measurements and meaningful simple versions. New full Input/Checking constraints require an individually renewed Rust review; numerical rank remains unknown.

The Java fast entry calls nextInt and then read directly; its unused generic token/line/output helpers do not store all replies or affect this algorithm. Prefix counts use O(n) memory and oriented ranges, with a fixed 1024-byte input buffer. C++ string_view, Go slices over one 2*n byte allocation and Rust slices over one 2*n vector retain orientations without copying branches. Go io.ReadFull/Rust read_exact consume contiguous row characters; EOF immediately after the final character is valid. The saved Java comparison below is historical and remains paired with its original source measurement:

`2104_games_optimized.java`: time place 5/27, memory place 1/27 in this comparable sample.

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
| [2104_games_optimized.go](2104_games_optimized.go) | Go 1.14 x64 | games | O(I+n*(1+d)) time; O(n) space | AC | 0.015 s | 1896 KB | 11310428 |
| [2104_games_optimized.rs](2104_games_optimized.rs) \* | Rust 1.75 x64 | games | O(I+n*(1+d)) time; O(n) space | AC | 0.046 s | 1152 KB | 11310427 |
| [2104_games_optimized.java](2104_games_optimized.java) | Java 1.8 | games | O(I+n) time; O(n) space | AC | 0.125 s | 5032 KB | 11325036 |

\* Optimized Rust has no eligible foreign rivals, so its numerical rank is unknown. The existing marker is retained; the simple Rust source has separate individual qualitative approval. This is not evidence of a measured ranking failure.
