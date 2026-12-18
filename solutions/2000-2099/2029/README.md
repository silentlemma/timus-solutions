# 2029. Distance to an arbitrary disk state

[Timus 2029](https://acm.timus.ru/problem.aspx?space=1&num=2029) · difficulty 601 · math

Original problem by Nikita Sivukhin and Édouard Lucas, from the Ural Regional Team Programming Contest 2014.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are three pegs `A`, `B`, `C` and `n` disks of distinct sizes 1
through `n`. Initially every disk is on `A`, with smaller disks above
larger ones. A move takes one top disk to another peg, which must be
empty or have a larger disk on top. Find the minimum moves to a given
target assignment. String position `i`, numbered from one, specifies the
peg of disk size `i`: the smallest disk is written first. The order
within each peg is determined by size, so every string over `A,B,C` is a
valid state.

Constraints: `1 ≤ n ≤ 50`, 1 second, 64 MB. The statement guarantees any
existing answer is at most `10^18`; in fact all allowed states are
reachable and need at most `2^n-1` moves.

## Input

The first line contains `n`, the second exactly `n` uppercase letters
`A`, `B`, `C`.

## Output

Print the minimum number of moves. The format permits `-1` for an
unreachable state, but the proof below shows that every legal input here
is reachable.

## Checking

Outputs are compared token by token.

## Examples

```
5
AAAAA
```

```
0
```

```
5
CCCCC
```

```
31
```

```
6
CBAABC
```

```
45
```

## Solution

Consider a subproblem where all `m` smaller disks start on one peg `s`.
Inspect disk `m`, the largest remaining disk. If its target peg is also
`s`, leave it in place and solve the smaller subproblem with the same
start peg. Otherwise let its target be `d` and the remaining peg be `u`.
Transfer all `m-1` smaller disks from `s` to `u`, move disk `m` to `d`,
then solve the smaller target starting from corner `u`. The first two
parts cost `(2^(m-1)-1)+1 = 2^(m-1)`.

Why is this optimal? First recall the whole-tower transfer cost
`T(m)=2^m-1`. Before the first move of disk `m`, every smaller disk must
form a tower on the third peg, requiring at least `T(m-1)` moves. After
its last move onto the destination, another `T(m-1)` moves are needed
for the smaller tower. One largest-disk move and the usual recursive
construction give `T(m)=2T(m-1)+1`.

The construction for an arbitrary target inductively uses at most `2^m-1` moves:
either only smaller disks move, or the transfer and largest move cost `2^(m-1)`
followed by at most `2^(m-1)-1` moves. This also proves reachability.

Smaller-disk moves remain legal regardless of the largest disk's
location, since all of them fit on it or on a bare peg. If the largest
disk visits the same peg twice, remove its moves between those visits
while keeping every smaller-disk move. The result is still legal and
strictly shorter, with the same ending state. Thus its peg route in an
optimal solution is simple. If its start and target agree, it never
moves. If they differ, the only simple alternatives are one direct move
or two through `u`. The two-move route `s→u→d` first requires the
smaller tower from `s` to `d`, then from `d` to `s`, plus two largest
moves: at least `2T(m-1)+2 = 2^m` moves. This is already worse than the
direct construction. Hence the largest disk moves exactly once when its
target differs, and the recurrence above is optimal.

Implement the recurrence iteratively. Start with `source = A` and answer
zero, scanning string indices from `n-1` down to 0. If the target at
index `i` differs from `source`, add `2^i` and replace `source` with the
third peg. Otherwise do nothing. Encode pegs as 0, 1, 2; for distinct
pegs the third is `3-source-target`. Here `source` is the start corner
of the remaining smaller subproblem.

The first sample already equals the start, giving zero. The second transfers a whole five-disk tower to C, giving 2^5-1=31. For CBAABC, the largest-first scan adds 32+8+4+1=45; disks 5 and 2 already match their current smaller subproblem’s source.

Time is `O(n)` and the scan uses `O(1)` state. Buffered input storage is
`O(n)`. No move sequence or exponential state graph is constructed by
the submitted programs.

Pitfalls:

- The input is smallest first, while the calculation runs largest first.
- Update the source peg of the smaller subproblem only when adding a
  contribution.
- Do not restrict the target to one fixed optimal route from an all-`A`
  to an all-`B` tower.
- Use an integer 64-bit shift. `2^50-1 = 1125899906842623` exceeds 32-bit range.
- The generic unreachable case never occurs for a valid assignment in
  this problem.

## Language notes

C++ uses `1LL`, Go `int64(1)`, Java `1L`, and Rust `1_u64` before
shifting. Python integers are exact. Peg indices fit ordinary integers;
Rust's unsigned third-peg calculation is safe inside the distinct-peg
branch. No floating-point powers are needed.

## Optimized solutions

The optimized C++ version uses a fixed buffer for the at most 50 peg labels. Scanning from the largest disk down, it appends one bit to the answer at each step. That bit is one exactly when the target peg differs from the current source peg. The time is O(n), with O(1) state besides the input buffer. The metrics come from submission 11316969.

**Timus submissions for the simple versions**

Java 1.8 №11317028 · G++ 13.2 x64 №11322304 · Go 1.14 x64 №11322305 · Python 3.12 x64 №11322306 · Rust 1.75 x64 №11322307.

The Python version reads the peg labels as bytes and builds the answer one bit at a time, from the largest disk to the smallest. Python 3.12 x64, submission 11320817. Time 0.078 → 0.093 s, memory 460 → 360 KB.

Go scans the peg labels backwards and constructs the move count one bit at a time. Go 1.14 x64, submission 11322415. Time 0.031 → 0.031 s, memory 1228 → 804 KB.

Rust determines the answer one bit at a time, processing the target pegs from the largest disk down. Rust 1.75 x64, submission 11323324. Time 0.031 → 0.031 s, memory 236 → 52 KB.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2029_math.cpp](2029_math.cpp) | G++ 13.2 x64 | math | O(n) | AC | 0.015 s | 420 KB | 11322304 |
| [2029_math.go](2029_math.go) | Go 1.14 x64 | math | O(n) | AC | 0.031 s | 1228 KB | 11322305 |
| [2029_math.java](2029_math.java) | Java 1.8 | math | O(n) | AC | 0.109 s | 344 KB | 11317028 |
| [2029_math.py](2029_math.py) | Python 3.12 x64 | math | O(n) | AC | 0.078 s | 460 KB | 11322306 |
| [2029_math.rs](2029_math.rs) | Rust 1.75 x64 | math | O(n) | AC | 0.031 s | 236 KB | 11322307 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2029_math_optimized.cpp](2029_math_optimized.cpp) | G++ 13.2 x64 | math | O(n) | AC | 0.015 s | 116 KB | 11316969 |
| [2029_math_optimized.py](2029_math_optimized.py) \* | Python 3.12 x64 | math | O(n) | AC | 0.093 s | 360 KB | 11320817 |
| [2029_math_optimized.go](2029_math_optimized.go) | Go 1.14 x64 | math | O(n) | AC | 0.031 s | 804 KB | 11322415 |
| [2029_math_optimized.rs](2029_math_optimized.rs) \* | Rust 1.75 x64 | math | O(n) | AC | 0.031 s | 52 KB | 11323324 |

\* The marked versions have room to improve in the ratings.
