# 1809. Chapaev and Potatoes

[Timus 1809](https://acm.timus.ru/problem.aspx?space=1&num=1809) · difficulty 598 · implementation

Original problem by Dmitry Ivankov, from the NEERC 2010 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Four potatoes lie on distinct cells of a 20 × 20 board. A potato can
shoot another one if they share a row or a column with no potato
between them. Move as few potatoes as possible to free cells so that
every potato can shoot exactly one other.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

Four lines with the coordinates x and y of the potatoes, from 1 to 20.

## Output

The new coordinates in the same order. Any best answer is accepted.

## Checking

The local checker accepts any optimal final arrangement in the original figure order. It requires exactly eight integer coordinate tokens, four distinct cells inside the 20×20 board, and exactly one visible neighbour for each figure, taking intervening figures into account. It compares the number of changed coordinate pairs with the stored or generated reference arrangement; it does not independently prove the optimum. Whitespace may differ; a different valid optimal arrangement is accepted.

## Examples

### Example 1

Input:

```
3 3
6 6
10 12
10 15
```

Output:

```
3 6
6 6
10 12
10 15
```

## Solution

The visibility graph must be two disjoint pairs. Check zero moves, then try changing each of the four figures to every board cell. The teaching versions test visibility explicitly by looking for blockers. If no one-move arrangement works, search the six choices of two moved figures. For each choice, try both moved cells among the eight orthogonal neighbours of the kept figures, plus a separate vertical pair in a column unused by the kept figures and two consecutive unused rows. Reject cells outside the board or overlaps.

This restricted two-move search is complete across all six choices. If any original pair shares a row or column, keep that pair and place the moved pair in the unused column/rows. Otherwise all four x coordinates, and all four y coordinates, are distinct. Keep the figures with smallest and largest x: their x gap is at least three. Pick an in-board horizontal neighbour of each; the two rows differ and all four columns are distinct, so exactly the intended pairs see each other. Those candidates are in the search. It is not necessary that every arbitrary choice of kept figures admit adjacent partners. Testing zero, one, then two moves therefore minimizes the number moved; a random stress run is not the correctness proof.

In the own example, the last two figures already form a vertical pair. Moving (3,3) to (3,6) pairs it horizontally with (6,6), without creating another visible edge, so one move suffices. Zero moves fail because the first two figures are isolated.

Three or more figures on one row or column are impossible in a valid layout: an interior figure sees the nearest figure in both directions. Hence, after checking distinct cells, counting all same-row or same-column partners gives degree one for every figure if and only if the visibility condition holds. This justifies the compact Java/Rust validators, even though they do not scan blockers.

Pitfalls: four collinear figures are invalid; a figure must not see a member of the other pair. Horizontal and vertical pair segments may cross at an empty cell, as in test07; that does not put any two cross-pair figures on the same row or column. Moves are counted by figure identity in input order, not by the set of occupied cells.

The table O(1) bounds use the fixed four figures and fixed board side20. If the side S were variable, teaching versions and compact Java scan O(S²) one-move candidates; each validity check is constant. Teaching Python additionally materializes all S² cells, so uses O(S²) auxiliary space; other search arrays are constant. Python and both Rust versions retain full input, O(I) input bytes. Compact Rust tests at most seven representative x and seven representative y values per moved figure, so its search work and arrays stay constant for four figures; full-input storage remains O(I). On the actual bounded input these are all constant-size programs.

## Optimized solutions

Compact Java uses BufferedInputStream with byte parsing instead of Scanner, reuses four-coordinate and degree arrays, and rejects duplicate cells while counting shared-row/shared-column degrees. It does not explicitly trace visible neighbours. After zero- and one-move checks fail, it keeps figures0 and1. Choose two different rows occupied by neither. If the kept figures align, put both moved figures in one column occupied by neither; otherwise put one moved figure in each kept figure's column. No unwanted row/column equality is introduced, and the chosen rows/column are within the board (the first free row is at most3, the second at most4, a free column at most3). This directly constructs an optimal two-move answer instead of enumerating two-cell candidates. Accepted #11317164 records0.109s/384KB against teaching #11321915 at0.156s/1780KB; these are observations from paired runs, not a claim that each change separately caused the gain.

Compact Rust counts shared-line degrees using the same equivalence. For a moved coordinate it includes each distinct kept coordinate and one representative from every nonempty gap, including outside the extremes. With three kept values there are at most seven representatives per axis. Equality and order relative to kept figures do not change within a gap, so an existing one-move solution has a representative; the moved figure must also align with some kept figure. Its two-move fallback remains the teaching six-pair adjacency/separate-pair search. Accepted #11322514 records0.046s/228KB versus teaching #11321919 at0.062s/236KB. A one-tick difference alone is not a reproducible speed claim.

## Language notes

All seven judged sources, simple implementations and substantive comments are retained. C++ uses scanf and temporary vectors; Go uses fmt.Scan and copied small slices; teaching Java uses Scanner and cloned arrays; Python builds a400-cell list and keeps its input tokens; both Rust versions read the full input string. Compact Java reduces allocation and constructs the final two-move arrangement directly. Compact Rust reduces the one-move candidate set. No distinct optimized file is needed for C++/Go/Python because their existing accepted teaching files satisfy the cached [rating criteria](../../RATING_CRITERIA.md). Measurements remain attached to the exact selected Accepted sources; local tests are correctness evidence, not judge timings.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1809_implementation.cpp](1809_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 188 KB | 11321917 |
| [1809_implementation.go](1809_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1124 KB | 11321831 |
| [1809_implementation.java](1809_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.156 s | 1780 KB | 11321915 |
| [1809_implementation.py](1809_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.109 s | 848 KB | 11328309 |
| [1809_implementation.rs](1809_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.062 s | 236 KB | 11321919 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1809_implementation_optimized.java](1809_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 384 KB | 11317164 |
| [1809_implementation_optimized.rs](1809_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.046 s | 228 KB | 11322514 |
