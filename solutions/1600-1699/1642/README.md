# 1642. Exit distances between line barriers

[Timus 1642](https://acm.timus.ru/problem.aspx?space=1&num=1642) · difficulty 96 · implementation

Original problem by Daniil Ayzenshteyn, from the USU Junior Contest, October 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A person stands at 0 on a line with obstacles and an exit at x. They
walk in a chosen direction, leave as soon as they reach the exit, and
turn around at every obstacle. For both starting directions, forward
(increasing) and backward, find the distance walked before leaving, or
report that the exit cannot be reached.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains integers n,x, 0≤n≤100. The second contains n distinct integer obstacle coordinates. The exit and every obstacle are nonzero integers with absolute value at most 1000; no obstacle equals x. In either initial direction the walker is guaranteed eventually to encounter the exit or a barrier.

## Output

Print the forward and backward distances on one line, separated by a space, or print `Impossible`.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
3 4
-6 -2 7
```

Output:

```
4 8
```

### Example 2

Input:

```
4 5
-8 9 2 -3
```

Output:

```
Impossible
```

## Solution

Only the nearest obstacles matter: left, the largest one below 0 (or −∞
if absent), and right, the smallest one above 0 (or +∞ if absent). The
exit is reachable exactly when left < x < right; otherwise
`Impossible`. In both directions the walk is then direct, or one detour:

- x > 0: forward x; backward to left and back, 2 · |left| + x;
- x < 0: forward to right and back, 2 · right + |x|; backward |x|.

The obstacle needed for the detour exists by the promise in the
statement. `O(n)`.

Pitfalls:

- an obstacle between the start and the exit blocks both directions,
  so one answer covers both (the second example, test 06);
- there may be no obstacles at all on the side of the exit.

The answers match an independent accepted implementation on 300 random
lines.

## Optimized solutions

optimized Python implementation. Keep the nearest walls and the same exit distances. A wall strictly between zero and the exit makes escape impossible, permitting immediate termination. Otherwise only the nearest opposite wall is needed for the one-turn route; the promised obstacle guarantees it exists. Read/split the bounded input at once, then use os.write and os._exit(0). O(N) time and O(I) token storage plus constant geometric state; unlike the previous revision this is not a bounded-buffer streaming parser.

optimized Java implementation. Java retains the nearest obstacle on each side of zero and the same two travel distances. Any obstacle strictly between zero and the exit makes escape impossible permanently, so the file prints Impossible and returns immediately. Otherwise, for exit x>0 the distances are x and x-2*left; for x<0 they are 2*right-x and -x. The promised obstacle on the opposite side makes the detour finite. Signed byte parsing and raw numeric/text output replace Scanner and concatenation. Worst-case time O(N), auxiliary space O(1); no obstacle list is stored.

optimized C++ implementation. Keep the nearest barrier on each side in one input pass, then apply the same reachability and two travel-distance formulas. Manual C byte parsing/printing replaces formatted integer conversion, using signed 64-bit intermediates. No obstacle list is retained: O(n) time and O(1) explicit working state.

## Language notes

The nearest-wall argument is unchanged. Basic C++/Go/Java stream values with bounded numerical state. Basic Python retains an integer list and a copied wall slice; basic Rust retains String and Vec<i32>, O(I+n) space. The Python alternative still reads/splits the complete input before its early decision; lazy conversion does not make parsing streamed. It writes with os.write before os._exit. Java has fixed 1024-byte input/output arrays and a ten-byte digit array. The C++ alternative uses C byte I/O and a 20-byte digit array. Once impossibility is proved the remaining walls need not be read. Work is O(n) worst-case plus O(I) physical parsing; streamed alternatives have O(1) explicit state.

The promise supplies the opposite-side wall needed by a reachable detour, so distances are at most 3000 and the sentinel 2000 is never used as a real turning point. Although the numerical bound permits n=0, such an instance with nonzero x cannot satisfy the separate both-directions encounter promise. The algorithm relies on that promise.

The readable basic implementations already provide source-verified qualifying coverage for Rust; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

The paired Python receipts record lower time at higher memory. These observations do not establish a general repeatable speedup.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1642_implementation.cpp](1642_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.031 s | 124 KB | 11303497 |
| [1642_implementation.go](1642_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 1076 KB | 11288477 |
| [1642_implementation.java](1642_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.140 s | 1688 KB | 11288479 |
| [1642_implementation.py](1642_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.093 s | 504 KB | 11288478 |
| [1642_implementation.rs](1642_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.031 s | 228 KB | 11303498 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1642_implementation_optimized.java](1642_implementation_optimized.java) | Java 1.8 | implementation | O(N) time; O(1) auxiliary space | AC | 0.093 s | 416 KB | 11327458 |
| [1642_implementation_optimized.cpp](1642_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 76 KB | 11336103 |
| [1642_implementation_optimized.py](1642_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N) time; O(I) token storage | AC | 0.062 s | 704 KB | 11336017 |
