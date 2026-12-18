# 1433. Tetrahedra

[Timus 1433](https://acm.timus.ru/problem.aspx?space=1&num=1433) · difficulty 264 · bruteforce, math

Original problem by Pavel Egorov and Stanislav Vasiliev, from the Seventh Ural State University Open Personal Contest, February 25, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Two regular tetrahedra of the same size have each face painted R, G, B
or Y. The colours are listed in the same order for both: the base, the
front left face, the front right face and the back face. Print "equal"
if one tetrahedron can be turned to look exactly like the other, and
"different" otherwise.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Two lines of four letters.

## Output

"equal" or "different".

## Checking

Repository tests compare the whole output exactly after removing trailing whitespace only. The result is the lowercase word equal or different; leading whitespace, extra tokens and any other characters fail. This is exact mode, not token comparison.

## Examples

### Example 1

Input:

```
YGGB
GYGB
```

Output:

```
equal
```

## Solution

A turn of a tetrahedron permutes its four faces, and the turns give
exactly the 12 even permutations: a turn about an axis through a corner
moves three faces in a cycle, a half turn about an axis through two
opposite edges swaps two pairs, and an odd permutation, such as one
swap, would be a mirror image. So try all 24 orders of the faces, keep
those with an even number of inversions, and check whether one of them
turns the first colouring into the second. `O(1)`.

Pitfalls:

- mirror images are different: with four distinct colours, swapping two
  faces is not a turn (tests 03, 11);
- with a repeated colour every arrangement of the same colours is equal,
  since swapping the two equal faces fixes the parity (tests 05, 07, 08,
  12).

## Optimized solutions

Compare colour multiplicities first. C++ and the direct Python version sort copies. Java counts frequency differences in 26 slots and tracks repeated colours with a bit mask. Different multisets are impossible to match. For identical multisets, one repeated colour allows an odd matching to become even by exchanging equal faces. Otherwise each target face identifies a unique source position. Count inversions of these four indices and accept exactly when the count is even. This takes O(1) time and space.

## Language notes

C++ and Java use the parity test in their optimized versions. C++ used less memory at equal time and Java improved both measurements. The basic table also illustrates both approaches in Python. The direct PyPy parity test used less memory but took longer than the CPython enumeration. Rust is assessed qualitatively because comparable Rust submissions are absent.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1433_bruteforce.cpp](1433_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(1) | AC | 0.015 s | 360 KB | 11286216 |
| [1433_bruteforce.go](1433_bruteforce.go) | Go 1.14 x64 | bruteforce | O(1) | AC | 0.031 s | 1084 KB | 11286217 |
| [1433_bruteforce.java](1433_bruteforce.java) | Java 1.8 | bruteforce | O(1) | AC | 0.125 s | 1568 KB | 11286219 |
| [1433_bruteforce.py](1433_bruteforce.py) | Python 3.12 x64 | bruteforce | O(1) | AC | 0.078 s | 440 KB | 11286218 |
| [1433_bruteforce.rs](1433_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(1) | AC | 0.031 s | 224 KB | 11286220 |
| [1433_math.py](1433_math.py) | PyPy 3.10 x64 | math | O(1) | AC | 0.109 s | 284 KB | 11309683 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1433_math_optimized.cpp](1433_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 112 KB | 11342494 |
| [1433_math_optimized.java](1433_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 336 KB | 11342534 |
