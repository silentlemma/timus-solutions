# 1291. Gear-wheels

[Timus 1291](https://acm.timus.ru/problem.aspx?space=1&num=1291) · difficulty 383 · bfs

Original problem by Pavel Egorov, from the Ninth Open Team Programming Contest for Schoolchildren, March 13, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

1 ≤ N ≤ 1000 gears, each with 1 to 1000 teeth, are meshed in pairs, and
the links form no cycle. One gear is driven counterclockwise at a
speed from 1 to 1000. Print the speed of every gear as a reduced
fraction: positive for counterclockwise, negative for clockwise, and
0/1 for a gear that does not turn.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N, then for each gear its number of teeth and the list of gears it is
meshed with, ended by 0. The last line holds the driven gear and its
speed.

Gears are numbered 1 through N. Input record i describes gear i. The final line contains the driven gear index and its integer speed.

## Output

N lines with the speeds as `p/q`, the minus sign before p. The absolute
values of the reduced numerator and denominator are at most `10⁶`.

Output line i gives the speed of gear i.

## Checking

Token comparison (`judging: tokens` in `tests/tests.json`). Each gear contributes
one `p/q` token, so the slash and sign are significant; whitespace between
gear answers is ignored.

## Examples

### Example 1

Input:

```
5
12 2 0
18 3 0
8 4 0
25 0
30 0
3 9
```

Output:

```
6/1
-4/1
9/1
-72/25
0/1
```

## Solution

Two meshed gears pass the same number of teeth per unit of time, so
speed × teeth is equal for both, and they turn in opposite directions.
Going along any chain from the driven gear r, speed × teeth never
changes, so every gear j that the drive reaches turns at

± speed · teeth(r) / teeth(j),

with the sign flipping at every link: + at an even distance from r and
− at an odd one. Since the links form no cycle, the distance is well
defined, and a breadth-first search from r finds its parity. Gears not
reached stand still. Each fraction is reduced by the gcd of
speed · teeth(r) ≤ 10⁶ and teeth(j), which fits in 32 bits. `O(N + L)`,
where L is the number of listed links. Gcd work is bounded by the
fixed tooth limit 1000; with variable tooth bound T it adds `O(N log T)`.
Let `I` and `Z` be input/output bytes and `B` bounded I/O buffers.
BFS arrays, adjacency entries and queue take `O(N+L)` auxiliary space.
Simple C++ and Go stream I/O: `O(N+L+B)`. Java retains its answer
builder: `O(N+L+Z+B)`. Python retains input tokens and output strings:
`O(N+L+I+Z)`; Rust retains the input but streams output: `O(N+L+I+B)`.
With bounded-width numbers in the specified format these are `O(N+L+B)`.
Recursive gcd in Java/Rust adds only `O(log T)` stack space.

Pitfalls:

- gears outside the driven tree print 0/1 (test 03);
- the statement does not promise that a link is listed at both ends,
  so every link is stored both ways (test 04);
- fractions must be reduced (test 05).

Exact rational edge equations independently check every stored/generated
answer. Additional host checks exercise the unchanged Python main on
all forests of up to four labelled gears and 200 seeded random forests.

## Optimized solutions

Go processes mesh links as they arrive with a disjoint-set union structure carrying direction parity. A negative 16-bit entry stores a root component size; other entries pack the parent index and relative direction bit. Path compression and union by size avoid storing adjacency lists. In the driven component every gear has the same signed rim speed up to parity, so its angular speed is ±speed·teeth[driven]/teeth[gear], reduced by gcd. Other components stay still. Fixed byte buffers handle input and output. The Accepted run uses 800 KB versus 1192 KB for BFS, a 32.9% reduction; both take 0.015 s. The simple breadth-first versions remain.

The shared [rating criteria](../../../docs/RATING_CRITERIA.md) apply: below
1024 KB only time is required. The saved source-bound audit admits
C++, Java and Python by ordinary time ranking. Python
(`0.078 s / 988 KB`) is sixth of 22 by time and meets the top-ten rule;
its old star was stale. Rust passes the sparse exact-compiler time
comparison with one eligible rival. Both Go versions pass the saved
ordinary comparison; BFS requires time and memory, DSU only time.
The accepted simple files remain reusable as fast solutions without
identical copies. The paired measurements and all source bytes are unchanged.

DSU uses fixed-capacity arrays for `W = 1000` gears and two 4096-byte
I/O buffers: `O(W+B)` space, or `O(N+B)` when capacity is scaled to N.
Recursive find has `O(log N)` stack depth before compression because
union by size bounds tree height. Packed parent/parity values are at
most 2001 and negative root sizes at least −1000, fitting `int16`.

## Language notes

These notes describe the simple implementations.

- The search uses an explicit queue, so a path of 1000 gears needs no
  deep recursion.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1291_bfs.cpp](1291_bfs.cpp) | G++ 13.2 x64 | bfs | O(N + L) | AC | 0.015 s | 248 KB | 11284578 |
| [1291_bfs.go](1291_bfs.go) | Go 1.14 x64 | bfs | O(N + L) | AC | 0.015 s | 1192 KB | 11284580 |
| [1291_bfs.java](1291_bfs.java) | Java 1.8 | bfs | O(N + L) | AC | 0.078 s | 784 KB | 11284584 |
| [1291_bfs.py](1291_bfs.py) | Python 3.12 x64 | bfs | O(N + L) | AC | 0.078 s | 988 KB | 11284582 |
| [1291_bfs.rs](1291_bfs.rs) | Rust 1.75 x64 | bfs | O(N + L) | AC | 0.015 s | 264 KB | 11284587 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1291_dsu_optimized.go](1291_dsu_optimized.go) | Go 1.14 x64 | dsu | O((N + L) α(N)) | AC | 0.015 s | 800 KB | 11310858 |
