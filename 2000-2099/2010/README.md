# 2010. Attacked Squares on an Empty Board

[Timus 2010](https://acm.timus.ru/problem.aspx?space=1&num=2010) · difficulty 133 · math

Folklore problem, from the Ural Regional Team Programming Contest 2013.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

Place one chess piece at square `(x,y)` of an otherwise empty `n×n`
board. Independently for a king, knight, bishop, rook and queen, count
the squares that the piece attacks in one move. Board coordinates run
from 1 to `n`. The starting square is never counted, and there are no
other pieces to block a ray. The king moves one square in any of the eight directions. A knight changes one coordinate by ±1 and the other by ±2, or vice versa. A bishop moves any positive distance diagonally; a rook any positive distance along a row or column; a queen may use either of those directions. Count only destinations inside the board.

## Input

The first line contains `n`, `1 ≤ n ≤ 100,000,000`. The next line
contains `x y`, with `1 ≤ x,y ≤ n`. Time limit 0.5 seconds,
memory 64 MB.

## Output

Print exactly five lines in the order `King: count`, `Knight: count`,
`Bishop: count`, `Rook: count`, `Queen: count`. Labels are
case-sensitive. The unique labels and integers are compared token by
token.

## Checking

Outputs are compared token by token.

## Examples

```
9
1 6
```

```
King: 5
Knight: 4
Bishop: 8
Rook: 16
Queen: 24
```

On our 9×9 board, (1,6) is on the left edge. The king reaches five neighbors. The knight reaches (2,4), (2,8), (3,5), (3,7). The two nonempty bishop rays have lengths 5 and 3, totaling 8. The rook reaches 8+8=16 squares; the queen reaches 8+16=24.

## Solution

Only distances to the borders matter; never allocate or scan the board.

For the king, the possible first coordinates are `x` and any existing
neighbors `x−1,x+1`. Their count is `a=1+[x>1]+[x<n]`, where brackets
mean 1 if true and 0 otherwise. Similarly define `b=1+[y>1]+[y<n]`.
Every pair is at most one step away, so the answer is `a·b−1`, removing
the starting square. This also gives zero for a one-square board.

For the knight, test each of the eight offsets `(±1,±2)` and `(±2,±1)`.
Count an offset exactly when both destination coordinates lie in `1..n`.
These offsets are distinct and none returns to the origin.

Each bishop ray stops when either coordinate reaches its border. The
four lengths are `min(x−1,y−1)`, `min(x−1,n−y)`, `min(n−x,y−1)` and
`min(n−x,n−y)`. Their sum counts every attacked diagonal square exactly
once: all such squares lie on one of these rays, and the rays meet only
at the excluded origin.

A rook attacks every other square in its row and column. There are `n−1`
in each, and their only intersection is the origin; the answer is
`2(n−1)`. The queen's diagonal and orthogonal attacks are disjoint away
from the origin, so its answer is the bishop's count plus the rook's
count. These arguments account for every legal destination and exclude
every illegal one, proving all five results.

The algorithm performs a fixed number of arithmetic operations and eight
knight checks: time `O(1)`, extra space `O(1)`. The largest possible
answer is at most `4(n−1) ≤ 399,999,996`; the ports use 64-bit integers
or Python integers. Signed destination coordinates make off-board
negative knight positions easy to reject. An alternative is to count the
complete two diagonal lines by intersection with the board and remove
the origin from each.

## Optimized solutions

The optimized C++ solution reads with `scanf` and prints with `printf`
instead of `iostream`, so the program does not carry the stream library
at all; the formulas and the 64-bit arithmetic are the same:
{2010_math_optimized.cpp}.

### Measured gains

The shared [rating criteria](../../RATING_CRITERIA.md) apply to all five families: ordinary top ten or top 15%, replaced by the prescribed reference/tick comparison for 1–10 rivals on the exact compiler. Our memory below 1024 KB is waived. Foreign times below 0.015 s are excluded before cohort selection/counting; only our own faster times are floored. The percentages below describe paired historical measurements, not a separate 30% admission rule. Simple versions remain.

- `2010_math_optimized.cpp`: time reduction +51.61%; memory reduction
  +75.00%; base: `2010_math.cpp`.

`2010_math_optimized.rs`. Count available one-step and two-step directions on each axis. Their independent combinations give the king and knight counts; four diagonal minima give the bishop, 2(N-1) gives the rook, and their sum gives the queen. Emit the five labelled counts directly. Work and auxiliary space are O(1), including board edges and corners. Rust uses the C runtime for input/output, avoiding full decoded input/output String values and Rust formatting. The simple accepted source remains unchanged.

Compared with `2010_math.rs`: time 0.046 s → 0.046 s; memory 236 KB → 60 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`2010_math_parsing_implementation_optimized.go`. Replace the base’s buffered fmt.Fscan and fmt.Printf with a custom int64 token reader and string/integer formatter. The base already streams input; it does not retain the whole input and contains no custom generic branches to remove. The custom reader adds an 8192-byte refill buffer behind its bufio.Reader and handles partial reads and EOF. The only output format used is `%s: %d\n`. Both files use identical board-counting formulas. The current revision only corrects the formatter comment; executable code and the other comments are preserved. It needs a fresh exact-source Accepted. #11328932 and its table measurements describe the previous comment-bearing bytes, not a new receipt.

Accepted #11328932 (Go 1.14 x64): **0.031 s / 908 KB**. Archived comparison: `2010_math.go` (Go 1.14 x64) — 0.046 s / 1120 KB (#11292488).

## Language notes

The unchanged base Java #11304434 (0.109 s / 512 KB) has saved time rank 8/95, and CPython #11292489 (0.093 s / 552 KB) has 5/32; both pass on time with memory waived. Both Rust files have time rank 2/2 under an explicit all-version same-language fallback: no current peers and one Rust 1.25 peer. They qualify numerically without inventing exact Rust 1.75 rivals. Base Go #11292488 (0.046 s / 1120 KB) also passes both metrics: three exact-compiler rivals select the third, #9211252 (0.031 s / 1116 KB), with caps 0.046 s and 1283.40 KB. Thus the unchanged base still covers Go while the comment-only optimized revision awaits Accepted. Optimized C++ #11304435 passes at time rank 1/109; the meaningful slower C++ base remains for clarity. These are cached comparisons, not live standings.

All files exclude the origin and off-board destinations, and handle n=1 with the same formulas. Basic Go needs a minimum helper. Java StreamTokenizer reads bounded integers exactly through double before conversion to long. Basic Rust reads a whole String; Python reads and splits all input bytes, while optimized Rust calls getchar/putchar and combines the independent one-step/two-step directions for its knight count. Arithmetic uses signed 64-bit values or Python integers. Board-counting work and numeric state are O(1); parsing takes O(I) in input bytes, and whole-input Python/basic Rust retain O(I) bytes if whitespace padding is unbounded.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2010_math.cpp](2010_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.031 s | 400 KB | 11292487 |
| [2010_math.go](2010_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.046 s | 1120 KB | 11292488 |
| [2010_math.java](2010_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 512 KB | 11304434 |
| [2010_math.py](2010_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.093 s | 552 KB | 11292489 |
| [2010_math.rs](2010_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 236 KB | 11292492 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2010_math_optimized.cpp](2010_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 100 KB | 11304435 |
| [2010_math_optimized.rs](2010_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 60 KB | 11324982 |
| [2010_math_parsing_implementation_optimized.go](2010_math_parsing_implementation_optimized.go) | Go 1.14 x64 | math, parsing, implementation | O(1) | AC | 0.031 s | 940 KB | 11333032 |
