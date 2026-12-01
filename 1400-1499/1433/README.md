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
RGRB
GRRB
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

`1433_combinatorics.rs`. Replace enumeration of all face permutations with a direct tetrahedral-rotation test. Sort four colours to compare multisets. A repeated colour permits exchanging indistinguishable faces to fix parity; otherwise compute the unique colour permutation and require even parity. Fixed four-element arrays give constant time and storage. Preserve the simple permutation search as a separate algorithm.

Compared with `1433_bruteforce.rs`: time 0.031 s → 0.046 s; memory 224 KB → 60 KB.

The teaching versions still enumerate the twelve proper tetrahedron rotations. The new mathematical variants first compare colour multisets. If a colour repeats, swapping two indistinguishable faces changes permutation parity without changing the colouring, so an even representative always exists. Otherwise four distinct colours define a unique permutation; it is a proper rotation exactly when its inversion parity is even. This avoids constructing all rotated colourings. Both branches use a constant number of faces and exact comparisons. The Python version also reads and writes the existing text streams.

- `1433_math.cpp`: 0.015 s / 104 KB; base `1433_bruteforce.cpp`: 0.015 s / 360 KB; relative change: time -0.0%, memory -71.1%.
- `1433_math.java`: 0.093 s / 348 KB; base `1433_bruteforce.java`: 0.125 s / 1568 KB; relative change: time -25.6%, memory -77.8%.
- `1433_math.py`: 0.109 s / 284 KB; base `1433_bruteforce.py`: 0.078 s / 440 KB; relative change: time +39.7%, memory -35.5%.

## Language notes

The shared [criteria](../../RATING_CRITERIA.md) apply without a submission-ID/date cutoff or first-1000-row memory limit. Exclude rivals below 0.015 s and floor only our time. Memory is ignored only strictly below 1024 KB. Ordinary samples use top ten or top 15% with ties and upward-rounded cutoff; small exact-compiler samples use reference/jitter rules. Empty samples establish unknown numeric ranking, not automatic admission.

Saved current comparisons: C++ base/math both pass time 1/49. Go’s one exact rival gives 0.046 s / 1196 KB, passed by 0.031 s / 1084 KB. Java math at 348 KB passes time 2/20; teaching Java fails time 13/20 and memory 12/20. Python base CPython passes its nine-rival time limit 0.078 s; mathematical PyPy passes its separate nine-rival limit 0.12535 s. Both ignore memory below 1024 KB. The raw paired measurements above remain historical observations. Earlier validation notes reported twelve PyPy fixtures and 1600 independent colour-pair checks; that earlier study is not a new all-language run or a rating rule.

Rust has no eligible peer ranking, so its optimized star means numeric qualification is unknown, not failed. The old model-assisted batch review covers simple `1433_bruteforce.rs`, not `1433_combinatorics.rs`.

## Solutions

The earlier qualitative approval of `1433_bruteforce.rs` has been individually revalidated against `1433_math.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1433_bruteforce.cpp](1433_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(1) | AC | 0.015 s | 360 KB | 11286216 |
| [1433_bruteforce.go](1433_bruteforce.go) | Go 1.14 x64 | bruteforce | O(1) | AC | 0.031 s | 1084 KB | 11286217 |
| [1433_bruteforce.java](1433_bruteforce.java) | Java 1.8 | bruteforce | O(1) | AC | 0.125 s | 1568 KB | 11286219 |
| [1433_bruteforce.py](1433_bruteforce.py) | Python 3.12 x64 | bruteforce | O(1) | AC | 0.078 s | 440 KB | 11286218 |
| [1433_bruteforce.rs](1433_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(1) | AC | 0.031 s | 224 KB | 11286220 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1433_math.cpp](1433_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 104 KB | 11309265 |
| [1433_math.java](1433_math.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 348 KB | 11309266 |
| [1433_math.py](1433_math.py) | PyPy 3.10 x64 | math | O(1) | AC | 0.109 s | 284 KB | 11309683 |
| [1433_combinatorics.rs](1433_combinatorics.rs) \* | Rust 1.75 x64 | combinatorics | O(1), four faces | AC | 0.046 s | 60 KB | 11325505 |

\* Accepted; optimized Rust has no eligible peer ranking.
