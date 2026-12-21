# 1495. Smallest multiple using only digits 1 and 2

[Timus 1495](https://acm.timus.ru/problem.aspx?space=1&num=1495) · difficulty 340 · bfs

Original problem by Igor Chevdar, from the Thirteenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 14, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Find the smallest number written only with the digits 1 and 2 that is
divisible by N (1 ≤ N ≤ 10⁶). Print "Impossible" if there is none or if
it is longer than 30 digits.

Time limit: 2 seconds. Memory limit: 256 MB.

## Input

The only line contains one integer N (1 ≤ N ≤ 10⁶).

## Output

The number, or "Impossible".

## Checking

The repository compares the complete output after removing trailing whitespace only. Leading whitespace, changed internal spacing and extra tokens are significant; this is exact-text comparison rather than token comparison.

## Examples

### Example 1

Input:

```
25
```

Output:

```
Impossible
```

### Example 2

Input:

```
7
```

Output:

```
21
```

## Solution

Only the remainder modulo N matters for what can follow a prefix, so
search over remainders breadth-first. Start from the numbers 1 and 2,
and from a number with remainder r go to (10r + 1) mod N and then (10r + 2) mod N.
Shorter numbers are reached first, and within one length the queue
stays in numeric order, so the first number to reach a remainder is the
smallest one with that remainder; any later number with it, and all
its extensions, would be larger. Each of the N remainders is stored
once with its last digit and its parent, and the answer is read back
along the parents once remainder 0 appears. Numbers stop growing at 30
digits. `O(N)`.

Time is O(N) and auxiliary storage is O(N): each remainder is enqueued at most once, with predecessor, last-digit and depth information and a queue in the simple versions. Reconstruction uses at most 30 answer digits. Packed versions combine predecessor/digit in one uint32 entry and infer depth from queue layers, but still use O(N) state. Fixed-width arithmetic is sufficient for remainders; the full decimal answer is reconstructed as text rather than stored in a machine integer.

Pitfalls:

- a number of 1s and 2s never ends in 0 or 5, so multiples of 5 are
  impossible (tests 01, 07, 09);
- the answer can be exactly 30 digits long, as for 999999, which is
  still allowed (test 05);
- r·10 + d stays below 10⁷, but the full answer can exceed 64-bit integer
  ranges; reconstruct it from its digits (tests 05, 08).

## Optimized solutions

The C++, Go and Python variants use the same breadth-first search. Each remainder has one 32-bit entry. Zero marks it unseen, and otherwise the upper bits hold its predecessor plus one and the low bit holds the digit minus one. The queue also uses 32-bit entries and its layer boundaries give the length, so no per-remainder depth is needed.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Go** — less time, less memory.
- **Python 3.12 x64 → PyPy 3.10 x64** — less time, less memory.

## Language notes

The basic versions let BFS detect impossibility. All three optimized versions reject multiples of five before allocating the queue because the last digit cannot be 0 or 5. C++ and Go compute both successor remainders separately. Python uses compact unsigned integer arrays for the queue and parent records. It computes the remainder for digit 1, then increments it and wraps N to zero for digit 2, saving a second division.
## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1495_bfs.cpp](1495_bfs.cpp) | G++ 13.2 x64 | bfs | O(N) | AC | 0.046 s | 14636 KB | 11287220 |
| [1495_bfs.go](1495_bfs.go) | Go 1.14 x64 | bfs | O(N) | AC | 0.093 s | 32440 KB | 11287221 |
| [1495_bfs.java](1495_bfs.java) | Java 1.8 | bfs | O(N) | AC | 0.156 s | 17324 KB | 11287225 |
| [1495_bfs.py](1495_bfs.py) | Python 3.12 x64 | bfs | O(N) | AC | 0.906 s | 62744 KB | 11287224 |
| [1495_bfs.rs](1495_bfs.rs) | Rust 1.75 x64 | bfs | O(N) | AC | 0.062 s | 26080 KB | 11287226 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1495_bfs_optimized.cpp](1495_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O(N) | AC | 0.015 s | 7004 KB | 11310407 |
| [1495_bfs_optimized.go](1495_bfs_optimized.go) | Go 1.14 x64 | bfs | O(N) | AC | 0.046 s | 8964 KB | 11310363 |
| [1495_bfs_optimized.py](1495_bfs_optimized.py) | PyPy 3.10 x64 | bfs | O(N) | AC | 0.14 s | 11808 KB | 11326708 |
