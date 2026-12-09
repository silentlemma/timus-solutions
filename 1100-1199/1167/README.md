# 1167. Splitting a line of black and white horses into stables with the least unhappiness

[Timus 1167](https://acm.timus.ru/problem.aspx?space=1&num=1167) · difficulty 136 · dp

Original problem by Mugurel Ionut Andreica, from the Romanian Open Contest, December 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`1 ≤ N ≤ 500` horses, each black or white, stand in a line. Split the line
into exactly `K` non-empty consecutive groups (`1 ≤ K ≤ N`), one per
stable. A stable with `i` black and `j` white horses has unhappiness
`i·j`. Find the least possible total unhappiness.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Integer N and K, 1<=K<=N<=500, then N colours (1 black, 0 white).

## Output

The least total unhappiness.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
8 3
1
0
0
1
1
0
1
0
```

Output:

```
4
```

## Solution

Let `best[s][i]` be the least unhappiness of the first `i` horses in `s`
stables. The last stable takes some horses `j..i−1`, so
`best[s][i] = min over j of best[s−1][j] + cost(j, i)`, where the cost is
black times white, read off prefix counts of black horses. That is
`O(K·N²)` in all, about 20 million steps at the limits, which is fine for
compiled languages but slow for Python.

The cost has a useful property. For `a ≤ b ≤ c ≤ d`, write `x`, `y`, `z`
for the pieces `a..b`, `b..c`, `c..d`; then
`cost(a, d) + cost(b, c) − cost(a, c) − cost(b, d) = Bx·Wz + Bz·Wx ≥ 0`,
with `B` and `W` the black and white counts. By this quadrangle
inequality, the best last split never moves left when `i` grows. So each
layer is filled by divide and conquer: find the best split for the middle
`i`, then the left half only searches splits up to it and the right half
only splits from it. Each layer costs `O(N log N)`, all of them
`O(K·N log N)`.

The recurrence uses two DP rows and black-prefix counts: O(N) words rather than a full K-by-N table. Every published implementation already evaluates divide-and-conquer layers. Native recursion and Python depth-first work stacks hold O(log N) frames, so live DP/prefix/stack storage remains O(N). Python and basic Rust additionally retain I input bytes or tokens, giving O(N+I) total data. Optimized Rust reads incrementally through the C runtime and retains no input String or token vector, with O(1) additional input state. Optimized C++ reserves three fixed 501-element arrays regardless of N. Reusing rows reduces cumulative allocations, not the O(N) live-data bound.

Pitfalls:

- the stables must all be used, so `best[s][i]` only exists for `i ≥ s`;
- with no stables yet, only `best[0][0] = 0` is possible, and every other
  start must count as unreachable.

The answers were compared with the plain `O(K·N²)` recurrence on
400 random inputs of up to 40 horses and on every test.

## Optimized solutions

optimized Rust implementation. Keep the same monotone divide-and-conquer DP and black-prefix segment cost. Reuse two u16 layers instead of allocating an i64 layer per stable; u32 temporaries evaluate candidate sums. For N≤500 every feasible mixed-pair total is at most 62500, below sentinel 65535. Preserve the same nonempty-group bounds and O(KN log N) time, with O(N) storage including recursion.

Compared with basic Rust implementation: time 0.031 s → 0.031 s; memory 244 KB → 64 KB.

The optimized C++ solution keeps the prefix counts and the two layers in
fixed `int` arrays of 501 entries, enough since `N ≤ 500`, instead of
vectors, and swaps the pointers to the two layers instead of assigning a
fresh layer and copying it back after every stable:
optimized C++ implementation.

The optimized Go solution allocates the two layers once and swaps them
after every stable instead of making a new slice per stable. The stale
values left in the reused layer do no harm, since layer `s` reads only
the positions from `s − 1` on, which the previous layer has just
written. It removes the per-layer slice allocations:
optimized Go implementation.

The optimized Java solution allocates the two layers once and swaps them
after every stable instead of creating a new array per stable. The stale
values left in the reused layer do no harm, since layer `s` reads only
the positions from `s − 1` on, which the previous layer has just
written. The loop then allocates nothing: optimized Java implementation.

The optimized Python solution cuts the work of the interpreter. If `K`
is at least the number of single-colour runs, it prints 0 at once: every
run gets its own stable, and runs can be split further at no cost until
there are exactly `K` stables, which is possible since `K ≤ N`. The
first layer is the cost of one stable, computed directly. Layer `s` only
fills the positions up to `N − K + s`, since every later stable needs a
horse of its own. The cost is inlined into the innermost loop, and empty
ranges never go on the stack: optimized Python implementation.

### Measured gains

The paired changes below are recorded measurements, not an
independent 30% admission rule. Use the shared
[rating criteria](../../RATING_CRITERIA.md); the source-bound cache
confirms all ten retained versions under their applicable metrics.
Below 1024 KB only time is compared; simple Go/Java require both
metrics. Simple versions remain unchanged. Negative reduction
means increased cost.

- optimized C++ implementation: time reduction +0.00%; memory reduction
  +44.90%; base: basic C++ implementation.

- optimized Go implementation: time reduction +0.00%; memory reduction
  +65.79%; base: basic Go implementation.

- optimized Java implementation: time reduction +12.80%; memory reduction
  +67.49%; base: basic Java implementation.

- optimized Python implementation: time reduction +59.38%; memory reduction
  -25.36%; base: basic Python implementation.

## Language notes

The source-bound saved audit confirms both Rust versions and the
other four families. Their existing Accepted files suffice for
coverage; a qualifying base needs no identical optimized copy.
Historical paired measurements remain separate from current policy.

- basic Rust implementation.

- All languages run the same divide and conquer; Python uses an explicit
  stack instead of recursion.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1167_dp.cpp](1167_dp.cpp) | G++ 13.2 x64 | dp | O(K·N log N) | AC | 0.015 s | 196 KB | 11283090 |
| [1167_dp.go](1167_dp.go) | Go 1.14 x64 | dp | O(K·N log N) | AC | 0.031 s | 3204 KB | 11283095 |
| [1167_dp.java](1167_dp.java) | Java 1.8 | dp | O(K·N log N) | AC | 0.125 s | 1464 KB | 11283098 |
| [1167_dp.py](1167_dp.py) | Python 3.12 x64 | dp | O(K·N log N) | AC | 0.421 s | 552 KB | 11283096 |
| [1167_dp.rs](1167_dp.rs) | Rust 1.75 x64 | dp | O(K·N log N) | AC | 0.031 s | 244 KB | 11283104 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1167_dp_optimized.cpp](1167_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(K·N log N) | AC | 0.015 s | 108 KB | 11304442 |
| [1167_dp_optimized.go](1167_dp_optimized.go) | Go 1.14 x64 | dp | O(K·N log N) | AC | 0.031 s | 1096 KB | 11304443 |
| [1167_dp_optimized.java](1167_dp_optimized.java) | Java 1.8 | dp | O(K·N log N) | AC | 0.109 s | 476 KB | 11304444 |
| [1167_dp_optimized.py](1167_dp_optimized.py) | Python 3.12 x64 | dp | O(K·N log N) | AC | 0.171 s | 692 KB | 11304446 |
| [1167_dp_optimized.rs](1167_dp_optimized.rs) | Rust 1.75 x64 | dp | O(KN log N) time; O(N) space | AC | 0.031 s | 64 KB | 11325518 |
