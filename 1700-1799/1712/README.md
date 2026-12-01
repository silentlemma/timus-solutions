# 1712. Cipher Grille

[Timus 1712](https://acm.timus.ru/problem.aspx?space=1&num=1712) · difficulty 86 · implementation

Original problem by Alex Samsonov, prepared by Alexander Ipatov, from the NEERC 2009 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 0.5 seconds. Memory limit: 64 MB.

A 4 × 4 grille has four windows. Laid on a 4 × 4 sheet, it shows four
cells, and the next four letters of a 16-letter password are written
into them in reading order. Then the grille turns 90° clockwise, and
this repeats four times, so every cell gets exactly one letter. Given
the grille in its starting position and the filled sheet, recover the
password.

## Input

Four lines of the grille, with X for a window and . for paper, then
four lines of the sheet: Latin letters of both cases.

Each input row has exactly four characters with no internal spaces. The four holes form a valid grille: its four orientations expose every sheet cell exactly once. The remaining paper is one connected piece under side adjacency. These are input guarantees, not properties the programs must reject or repair.

## Output

The password, 16 letters.

## Checking

The manifest uses `judging: tokens`: require exactly one case-sensitive 16-letter password token. Surrounding whitespace is ignored; splitting the password, changing case or adding a token fails. Independent local checks plant known passwords using inverse rotations and verify all connected legal grilles; the generator also checks connected paper. Our displayed example uses a connected corner grille and distinct mixed-case letters; the former example remains test 11.

## Examples

### Example 1

Input:

```
XX..
XX..
....
....
AbEf
CdGh
MnIj
OpKl
```

Output:

```
AbCdEfGhIjKlMnOp
```

## Solution

Replay the writing. In each of the four positions, collect the letters
under the windows row by row and left to right, then turn the grille.
A clockwise turn moves the cell (r, c) to (c, 3 − r), so the turned
grille has at (r, c) what the old one had at (3 − c, r). `O(1)`.

Pitfalls:

- within one position the letters follow the reading order of the
  windows, not the order in which they were found in the previous
  position;
- the turn is clockwise: turning the other way reads the same cells in
  a different order (test 04 has all four windows in one corner);
- the input has no spaces, so reading words works in every language.

Independent local validation constructs known plaintexts and checks every connected valid grille; it does not claim a new execution of an archived Accepted program.

## Optimized solutions

`1712_implementation_optimized.java`. Store holes in a 16-bit mask. Each clockwise orientation scans the sixteen cells in reading order and builds the rotated mask in the same pass, using (r,c)->(c,3-r). Input skips whitespace without constructing text rows; output is a seventeen-byte array including newline, flushed before returning. No lookup table or general text formatter is used. Work and storage are O(1) for the fixed 4x4 problem; the teaching traversal remains separate.

Historical Java runs #11327758 (0.093 s / 384 KB) and #11303503 (0.109 s / 348 KB) belong to preceding revisions. The current mask traversal and I/O revision has its own receipt: #11334244, 0.093 s / 332 KB. Its thirteen fixtures and all 184 connected legal grilles passed locally; only the judge result is used as performance evidence.

The current exact-source Accepted is #11334244: 0.093 s / 332 KB. Under the shared policy this result passes; memory below 1024 KB requires time only. The separate teaching source is preserved.

`1712_implementation_optimized.py`. Keep the four clockwise grille rotations, but rotate only hole coordinates (r,c)->(c,3-r), not four newly constructed grid strings per turn. Sort the holes before each read to preserve row-major order and collect password bytes in one bytearray. For the fixed 4×4 input both work and storage are bounded constants; the valid-grille promise is unchanged. The Accepted row identifies the actual judge runtime and its paired time/memory. Output is flushed before os._exit(0) skips interpreter teardown; the measured memory improvement is runtime-specific and does not imply an asymptotic speedup.

Compared with `1712_implementation.py`: time 0.078 s → 0.14 s; memory 492 KB → 256 KB.

Historical previous-revision description and measurements: The optimized solutions (C++, Java) read the two squares character by
character into fixed 4 × 4 arrays instead of reading words, and print
the letters of the password as they are found (C++) or collect them in a
byte array of 17 bytes (Java). Java also reuses one array for the turned
grille instead of allocating a new one for every turn. C++: 84 KB
instead of 348 KB, with the same time; Java: 0.109 s instead of 0.140 s
and 348 KB instead of 1568 KB.

`1712_implementation_optimized.rs`. Represent the grille and sheet with fixed 4×4 arrays. Read bytes directly, emit the visible cells in row order for each orientation, and rotate the mask using another fixed array. Four orientations of a fixed-size board take O(1) time and auxiliary space, without nested Vec allocations or a collected answer. Rust uses the C runtime for input/output, avoiding full decoded input/output String values and Rust formatting. The simple accepted source remains unchanged.

Compared with `1712_implementation.rs`: time 0.031 s → 0.046 s; memory 236 KB → 52 KB.

## Language notes

Use [RATING_CRITERIA.md](../../RATING_CRITERIA.md) for every family: top 10 or top 15% of required metrics, overridden by the reference rule for 1–10 exact-version rival submissions. Exclude all our submissions before counting rivals; multiple submissions by another author count separately, so these are submission cohorts, not counts of distinct people. Exclude rival times below 0.015 s rather than flooring them; our time is floored there. Memory below 1024 KB means time only. N rivals gives the displayed denominator N+1, including our candidate, with tied ranks shared. No 30% improvement rule or separate first-place target applies.

C++ both sources below 1024 KB pass time 1/107 (106 eligible current-compiler rival submissions). Go has 3 exact rivals, selects third #9181645 (0.046 s /980 KB), limits 0.062 s and 1127 KB; our 0.031 s /1076 KB passes both. The current exact-source Accepted is #11334244: 0.093 s / 332 KB. Under the shared policy this result passes; memory below 1024 KB requires time only. The separate teaching source is preserved.

CPython teaching 0.078 s /492 KB covers Python with time 1/43. The separate PyPy version 0.140 s /256 KB has time 36/43 and misses the goal, so its existing asterisk stays; memory rank 1/43 cannot rescue it. These are different paired runtimes, not a controlled same-interpreter speedup. Rust has no current-compiler rival but 3 eligible older same-family submissions: 2 Rust 1.25 and 1 Rust 1.58. Recorded compiler fallback gives ordinary time 3/4 for both Rust sources; both use less than 1024 KB and pass top 10. The exact-version sparse override does not apply to these older-version rivals. Rust admission is numerical under fallback, not a peerless improvement exception. Bases that qualify need no duplicate.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1712_implementation.cpp](1712_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 348 KB | 11303500 |
| [1712_implementation.go](1712_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1076 KB | 11289216 |
| [1712_implementation.java](1712_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.140 s | 1568 KB | 11289222 |
| [1712_implementation.py](1712_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 492 KB | 11303501 |
| [1712_implementation.rs](1712_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.031 s | 236 KB | 11303502 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1712_implementation_optimized.cpp](1712_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 84 KB | 11303634 |
| [1712_implementation_optimized.java](1712_implementation_optimized.java) | Java 1.8 | implementation | O(1), fixed 4x4 grille | AC | 0.093 s | 332 KB | 11334244 |
| [1712_implementation_optimized.rs](1712_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.046 s | 52 KB | 11324863 |
| [1712_implementation_optimized.py](1712_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(1), fixed 4×4 grid | AC | 0.14 s | 256 KB | 11325478 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
