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
5
ABCGOR
BGACSV
GCBAWY
CAGBRO
ORSVWY
```

Output:

```
4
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
The optimized Java program uses O(C⁴) counters and a bounded input buffer. Optimized Rust alone processes three canonical rings per cube and retains the input, using O(C⁴ + I) space. Go counts all 24 orientations.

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

Encode four colours as a base-ten index into 10,000 counters. Java counts the 24 ordered rings, which are distinct on a cube because its colours differ. Rust considers three opposite-face pairs and identifies rings up to rotation and reversal. Turning a cube upside down reverses the ring.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Rust** — less time, less memory.
- **Java** — less time, less memory.

## Language notes

Java precomputes the face permutations. Rust rotates the least colour to the first position and places its smaller neighbour second.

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
| [1127_bruteforce_optimized.rs](1127_bruteforce_optimized.rs) | Rust 1.75 x64 | bruteforce | O(N + C⁴) | AC | 0.015 s | 220 KB | 11311098 |
| [1127_bruteforce_optimized.java](1127_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(24·N+10000) | AC | 0.093 s | 576 KB | 11325009 |
