# 1643. Attack of the Dark Fortress

[Timus 1643](https://acm.timus.ru/problem.aspx?space=1&num=1643) · difficulty 425 · bfs

Original problem by Denis Dublennykh, from the USU Junior Contest, October 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

Two armies stand on an n × m map of passable and impassable districts.
In a day an army moves to any of the 8 neighbouring passable districts;
a district with a teleport letter can send it instantly to any district
with the same letter. Once both armies are in one district they join
and move together. Before that, neither may enter the fortress. Find the
fewest days until the joined army reaches the fortress.

Either army may wait instead of moving on a day.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains integers n,m, 1≤n,m≤100. Then come n rows of exactly m characters: `#` blocked, `.` passable, `A`–`Z` passable teleports, `$` and `!` the starting armies, and `*` the fortress. Each of the last three symbols occurs exactly once; those cells are passable except for the fortress restriction before meeting.

## Output

The fewest days, or `Impossible`.

## Checking

The repository uses `judging: tokens`: require one exact decimal integer token or `Impossible`. Leading/trailing whitespace is ignored; extra/missing tokens, a different spelling/case or numeric formatting fail. The answer is a minimum day count, not a route or meeting-cell witness. In particular, diagonal movement is allowed even across blocked orthogonal corners, teleportation takes zero days, waiting is allowed, and the fortress is forbidden until the armies meet.

## Examples

### Example 1

Input:

```
2 3
$A#
!A*
```

Output:

```
2
```

### Example 2

Input:

```
1 3
$*!
```

Output:

```
Impossible
```

## Solution

An army that arrives early can wait, so meeting in district c takes
max(d₁(c), d₂(c)) days, where d₁ and d₂ are the distances of the two
armies with the fortress closed. The joined army then needs d(c) more
days to reach the fortress, and since every move can be reversed (a
step goes both ways, a teleport links its letter in both directions),
d is the distance from the fortress itself. The answer is the minimum of
max(d₁, d₂) + d over all districts except the fortress.

Each distance is one breadth-first search in which teleports cost 0:
a 0-1 BFS, where free moves go first via a stack in Go or the deque's
front elsewhere. When the first district of a letter is processed, it
already has the least distance among that letter's districts, so every letter is spread once.
`O(n · m)` per search, three searches in all.

Pitfalls:

- an army may not pass through the fortress before the meeting (test 06),
  but the joined army may start right next to it;
- a letter's group should be spread only once, or a map full of the same
  letter costs quadratic time;
- the joined army may use teleports too (test 07).

The answers match an independent accepted implementation on 180 random
maps.

## Optimized solutions

C++ and Go store the grid as single-byte char/byte cells in flat arrays. Cell IDs, linked portal membership, queue entries and three distance arrays use unsigned 16-bit elements; the grid itself is not 16-bit. At most V=n·m≤10000 cells give shortest distances at most V−1; 65535 denotes unreachable. First discovering any cell of a letter at day d immediately assigns d to every cell of that letter and enqueues them all. This contracts the zero-cost component before ordinary BFS continues; all remaining transitions cost one day. A later visit sees a finite distance and skips the whole group, so each cell enters the queue once. Queue capacity MAX_CELLS=10000 is sufficient.

Both sources use two searches with the fortress forbidden, then one from the open fortress. The final answer minimizes max(d₁,d₂)+d₃ over non-fortress cells reachable in all three searches. Reversibility supplies the onward distance and the earlier army waits. Finite terms are at most V−1, so the sum is at most 19998 and cannot be confused with sentinel 65535. Time is O(V). Fixed global arrays are allocated for MAX_CELLS even on small maps: O(MAX_CELLS+26) storage, with 110052 bytes of grid/link/head/queue/distance array payload before I/O buffers and scalars. No per-cell heap objects are needed. All ordinary sources remain; Java, Python and Rust reuse their qualifying bases.

## Language notes

Ordinary versions run three 0-1 BFS searches and retain O(V) grid, portal lists and distances. C++/Java/Rust use double-ended queues of coordinate pairs; ordinary Go gives free teleport relaxations priority through a stack before its FIFO queue. Java stores char[][] plus int[][] distances and small int[] coordinate objects; C++ uses nested vectors/coordinate objects, Rust Vec<Vec<u8>> and usize distances/coordinates. Python adds a one-cell wall border, one flat string, boxed lists/distances and a deque; its dictionary/set contain at most 26 letter keys. Python/Rust whole-input text adds O(I) bytes. The optimized Go instead uses the same contracted BFS and 16-bit array payload as optimized C++, plus fixed 256-byte input and 64-byte output buffers; its partial-write loop preserves the whole small answer.

The current cached audit qualifies the Java, Python and Rust bases numerically and optimized C++; no duplicate fast files are needed for those bases. Ordinary C++/Go remain for clarity without an optimized speed requirement. Optimized Go has verified Accepted but no eligible rival even after compiler fallback; a source-bound qualitative review against C++ supplies coverage without inventing a numerical rank. Its existing marker is retained as an unresolved numerical target, not proof of a measured miss. Apply the shared [rating criteria](../../RATING_CRITERIA.md): the same policy for all families, time only strictly below 1024 KB and the documented small-cohort/tick rules. Six source files and their paired Accepted measurements remain unchanged. Rust [1643_bfs.rs](1643_bfs.rs) only relocates the two existing English comments around the reverse BFS call to satisfy the 100-column limit; its non-comment token stream is unchanged. The table’s #11328285, 0.031 s / 1092 KB belongs to the preceding comment layout. It is historical evidence while this final file awaits its own Accepted; no new metric is claimed.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1643_bfs.cpp](1643_bfs.cpp) | G++ 13.2 x64 | bfs | O(n · m) | AC | 0.031 s | 1064 KB | 11328281 |
| [1643_bfs.go](1643_bfs.go) | Go 1.14 x64 | bfs | O(n · m) | AC | 0.031 s | 4792 KB | 11288482 |
| [1643_bfs.java](1643_bfs.java) | Java 1.8 | bfs | O(n · m) | AC | 0.14 s | 2216 KB | 11328282 |
| [1643_bfs.py](1643_bfs.py) | Python 3.12 x64 | bfs | O(n · m) | AC | 0.125 s | 2176 KB | 11288483 |
| [1643_bfs.rs](1643_bfs.rs) | Rust 1.75 x64 | bfs | O(n · m) | AC | 0.046 s | 1104 KB | 11333954 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1643_bfs_optimized.cpp](1643_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O(n·m) | AC | 0.015 s | 220 KB | 11314974 |
| [1643_bfs_optimized.go](1643_bfs_optimized.go) \* | Go 1.14 x64 | bfs | O(n·m) | AC | 0.015 s | 388 KB | 11314986 |

\* Accepted; no comparable rival establishes the numerical target for this Go source. Its source-bound qualitative review is recorded separately; the existing marker is retained.
