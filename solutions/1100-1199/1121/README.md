# 1121. The types of the nearest branches on a street grid

[Timus 1121](https://acm.timus.ru/problem.aspx?space=1&num=1121) · difficulty 354 · bruteforce

Original problem by Leonid Volkov and Alexander Somov, from the USU Open Collegiate Programming Contest, October 2001, Junior Session.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A grid of `H × W` crossings (`1 ≤ H, W ≤ 150`) holds at each crossing a
bit mask of the branch types standing there (types are powers of two, at
most 11 of them; 0 means no branch). Distance is the number of street
segments walked, that is the Manhattan distance. For every crossing with
branches print `-1`; for every empty one print the bitwise union of the
types of its nearest branches, or `0` if none is within distance 5.

Branch types use bits 0 through 10, with codes 1, 2, 4, …, 1024. Each input mask is an integer from 0 to 2047.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`H W`, then `H` lines of `W` masks.

## Output

`H` lines of `W` numbers.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
3 3
1 0 2
0 0 0
0 4 0
```

Output:

```
-1 3 -1
1 4 2
4 -1 4
```

## Solution

Only distances 1 to 5 matter, so for each empty crossing look at the
crossings at distance 1, then 2, and so on: the ring at distance `d` has
`4d` cells, 60 within distance 5. At the first distance where any branch
appears, the answer is the bitwise OR of the masks on that ring; stop
there. The offsets of each ring are listed once in advance.
`O(H · W · 60)`, about 1.4 million checks.

The simple versions retain H*W grid masks and 60 ring offsets: O(HW)
words with fixed reach five. C++/Java/Python/Rust accumulate P output
bytes; Rust also retains a row of strings. Go streams output through
a fixed buffer. Rust retains all I input bytes. Basic Python uses the full buffer temporarily during splitting. Its iterator retains the resulting byte tokens while the grid stores the converted integers. Allow O(I+P) additional peak space for input and output where applicable. The Python BFS
retains HW labels, HW distance bytes and up to HW queue indices, plus
row text: still O(HW), not an offset-ring representation.

Pitfalls:

- the types are combined with OR, not added: two branches of the same type
  at the nearest distance count once (in `3 0 6` the middle gets `7`,
  not `9`);
- only the nearest distance counts, even if farther branches add types;
- branches six or more streets away give `0`, not their types.

The answers were checked against a multi-source BFS from all branches up
to distance 5, where a crossing's nearest types are the union of those of
its neighbours one layer closer, on every test and 40 random maps.

## Optimized solutions

C++ and Go use a flat array of 16-bit masks with a five-cell zero border. Precomputed offsets visit each Manhattan ring without bounds checks. Stop at the first ring whose union is nonzero.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Go** — same time, less memory.
- **Python** — less time, less memory.

## Language notes

Python runs multi-source BFS to depth five, merging masks for equal distances. FIFO order completes each distance layer before its successors expand. It stores byte distances and unsigned short masks.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1121_bruteforce.cpp](1121_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(H·W·60) | AC | 0.031 s | 256 KB | 11279278 |
| [1121_bruteforce.go](1121_bruteforce.go) | Go 1.14 x64 | bruteforce | O(H·W·60) | AC | 0.031 s | 1376 KB | 11279279 |
| [1121_bruteforce.java](1121_bruteforce.java) | Java 1.8 | bruteforce | O(H·W·60) | AC | 0.109 s | 3664 KB | 11279282 |
| [1121_bruteforce.py](1121_bruteforce.py) | Python 3.12 x64 | bruteforce | O(H·W·60) | AC | 0.406 s | 2512 KB | 11279280 |
| [1121_bruteforce.rs](1121_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(H·W·60) | AC | 0.015 s | 628 KB | 11279284 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1121_bruteforce_optimized.cpp](1121_bruteforce_optimized.cpp) | G++ 13.2 x64 | bruteforce | O(H·W·60) | AC | 0.015 s | 160 KB | 11311133 |
| [1121_bruteforce_optimized.go](1121_bruteforce_optimized.go) | Go 1.14 x64 | bruteforce | O(H·W·60) | AC | 0.031 s | 848 KB | 11344195 |
| [1121_bfs_optimized.py](1121_bfs_optimized.py) | Python 3.12 x64 | bfs | O(nm) time and space | AC | 0.109 s | 944 KB | 11331072 |
