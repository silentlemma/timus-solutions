# 1127. The tallest tower of cubes whose four sides are each one colour

[Timus 1127](https://acm.timus.ru/problem.aspx?space=1&num=1127) · difficulty 323 · bruteforce

Original problem by Ekaterina Vasilyeva, from the Sixth Ural State University Collegiate Programming Contest, October 21, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `N` cubes (`1 < N ≤ 1000`); each face of a cube has a colour
(one of 10 letters), and the six faces of a cube all differ. The faces
are given as front, right, left, back, top, bottom. Stack as many cubes
as possible, each turned any way, so that each of the four side faces of
the tower is a single colour. Print the height.

Time limit: 0.4 seconds. Memory limit: 64 MB.

## Input

`N`, then `N` lines of six distinct uppercase colour letters from
`A B C G O R S V W Y` (azure, blue, cyan, green, orange, red, scarlet,
violet, white, yellow), in the face order above.

## Output

The greatest height.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
4
GYVABW
AOCGYV
CABVGO
OVYWGA
```

Output:

```
3
```

## Solution

A tower is determined by the ring of colours on its sides: front, right,
back, left. A cube fits a ring if one of its 24 orientations shows
exactly that ring. Since its six colours differ, a cube shows each ring
in at most one orientation, so counting, for every ring, the cubes that
can show it gives the height of the tallest tower with that ring. The 24
orientations are generated once from two quarter turns, one about the
vertical axis and one about the left-right axis, as permutations of the
six face positions. `O(24·N)`.

Let R be the number of distinct ordered side rings seen. Each needs
four distinct colours, so R <= min(24N, C(C-1)(C-2)(C-3)), C=10.
All bases store O(R) counters and a fixed set of 24 rotations. Python
also retains O(N) cube tokens and I input bytes at the split peak; Rust
retains I input bytes. Other bases process cubes one at a time with
bounded input buffers. Hash-map updates have expected O(1) cost; the
C++ ordered map costs O(log(R+1)) per update. With the fixed ten-colour
alphabet this is bounded, as assumed by the O(24N) table entries.
Optimized flat tables use O(C⁴) counters plus bounded rotation, colour
and input state; Go/Rust process three canonical rings per cube.

Pitfalls:

- the turns must be rotations, not reflections: a quarter turn moves the
  front to the right, the right to the back, and so on, keeping the
  handedness;
- a mirror image of a cube still fits: turned upside down about the
  front-back axis it shows the same ring of sides, only top and bottom
  swapped, and those do not matter;
- in a fixed orientation, the top and bottom colours do not matter.

The answers were checked against a separate construction of the 24
rotations as the signed permutation matrices with determinant +1 acting
on the face normals, on every test.

## Optimized solutions

`1127_bruteforce_optimized.java`. Keep all 24 proper cube rotations and the maximum common ordered side ring. Generate rotations in fixed primitive arrays; assign each of the ten color symbols an ID 0..9 and pack four side IDs in base ten. One int[10000] replaces the HashMap of ring Strings, boxed counts and object-based rotation sets. Each cube has six distinct face colors, so its 24 rings are distinct and direct increments cannot count that cube twice for one ring. Time O(24*N+10000), including zeroing the counter table; storage is 10000 integer counters plus fixed rotation/color state and byte input, independent of N.

Compared with `1127_bruteforce.java`: time 0.171 s → 0.093 s; memory 6664 KB → 576 KB.

Go and Rust count the three side rings obtained by choosing each pair of opposite faces as top and bottom. Since all six colours of a cube differ, a ring has a unique smallest colour. Rotate to it and choose the smaller direction to identify equivalent rings. Encode four colours in base C = 10 and count them in a flat array of 16-bit counters.

The accepted Go 1.14 x64 run takes 0.046 s versus 0.031 s for the base and uses 896 KB versus 1344 KB.

The exact-source cached audit confirms simple C++/Python/Rust by time
only below 1 MiB; simple Go meets both small-cohort metrics. Simple
Java fails the current target and is covered by optimized Java, which
passes by time only at 576 KB. Optimized Go also passes by time only
at 896 KB, despite being slower than its base; optimized Rust passes
by time only at 220 KB. Keep the teaching versions unstarred and reuse
qualifying bases without identical copies.

## Language notes

The 18 November 2026 notes describe a historical snapshot. Current
comparisons discard rival times below 0.015 s before cohort selection,
while our own smaller times are floored only for comparison. Paired
Accepted measurements remain raw. Use the shared current policy.

`1127_bruteforce_optimized.java`: time place 1/31, memory place 1/31 in this comparable sample. Historical snapshot of 18 November 2026.

Current admission uses the shared [rating criteria](../../RATING_CRITERIA.md):
ordinary top-ten/top-15% comparisons or the exact-compiler small-cohort
reference when applicable, with time only below 1 MiB. A 30% gain and a
separate first-place language target are not admission criteria. Keep
meaningful teaching versions without optimization-target stars.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1127_bruteforce.cpp](1127_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(24·N) | AC | 0.015 s | 300 KB | 11279333 |
| [1127_bruteforce.go](1127_bruteforce.go) | Go 1.14 x64 | bruteforce | O(24·N) | AC | 0.031 s | 1344 KB | 11279335 |
| [1127_bruteforce.java](1127_bruteforce.java) | Java 1.8 | bruteforce | O(24·N) | AC | 0.171 s | 6664 KB | 11279344 |
| [1127_bruteforce.py](1127_bruteforce.py) | Python 3.12 x64 | bruteforce | O(24·N) | AC | 0.093 s | 768 KB | 11279338 |
| [1127_bruteforce.rs](1127_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(24·N) | AC | 0.031 s | 440 KB | 11279345 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1127_bruteforce_optimized.go](1127_bruteforce_optimized.go) | Go 1.14 x64 | bruteforce | O(N + C⁴) | AC | 0.046 s | 896 KB | 11311096 |
| [1127_bruteforce_optimized.rs](1127_bruteforce_optimized.rs) | Rust 1.75 x64 | bruteforce | O(N + C⁴) | AC | 0.015 s | 220 KB | 11311098 |
| [1127_bruteforce_optimized.java](1127_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(24·N+10000) | AC | 0.093 s | 576 KB | 11325009 |
