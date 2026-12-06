# 1712. Reading a Rotating Grille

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

The manifest uses token comparison: exactly one case-sensitive16-letter password. Surrounding whitespace is ignored; splitting it, changing case or adding a token fails. Stored cases use saved answers and generated cases use the declared basic C++ traversal. The generator checks connected paper. A separate independent validation can plant known passwords by inverse rotations and enumerate connected legal grilles; that is not an extra oracle executed by the bundled runner. The own example uses a connected corner grille and distinct mixed-case letters.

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

## Optimized solutions

optimized Java implementation. Store holes in a 16-bit mask. Each clockwise orientation scans the sixteen cells in reading order and builds the rotated mask in the same pass, using (r,c)->(c,3-r). Input skips whitespace without constructing text rows; output is a seventeen-byte array including newline, flushed before returning. No lookup table or general text formatter is used. Work and storage are O(1) for the fixed 4x4 problem; the teaching traversal remains separate.

All current qualifying language roles use exact-source Accepted evidence and the [shared criteria](../../RATING_CRITERIA.md). Both C++ files qualify; Go passes both metrics against its sparse exact-version reference; optimized Java supplies Java coverage alongside its readable base. Basic CPython covers Python and the distinct PyPy coordinate alternative remains starred. Rust explicitly falls back to older versions of the same family, where both files pass ordinary time ranking; this is not an exact-version sparse-reference comparison. Metrics and receipts remain in the tables.

The Python alternative rotates only hole coordinates by(r,c)->(c,3-r), sorting before each read to preserve row-major order, rather than constructing new grille strings. It gathers password bytes in one bytearray. Work and storage are constant for4x4. It flushes output before os._exit(0); process finalization changes do not guarantee portable time or memory gains. The readable traversal remains.

The C++ alternative reads the two4x4 squares character by character into fixed arrays and emits visible letters with putchar as it traverses each orientation. The current Java mask implementation is described separately above.

optimized Rust implementation. Represent the grille and sheet with fixed 4×4 arrays. Read bytes directly, emit the visible cells in row order for each orientation, and rotate the mask using another fixed array. Four orientations of a fixed-size board take O(1) time and auxiliary space, without nested Vec allocations or a collected answer. Rust uses the C runtime for input/output, avoiding full decoded input/output String values and Rust formatting. The simple accepted source remains unchanged.

## Language notes

Use [RATING_CRITERIA.md](../../RATING_CRITERIA.md) for every family: top 10 or top 15% of required metrics, overridden by the reference rule for 1–10 exact-version rival submissions. Exclude all our submissions before counting rivals; multiple submissions by another author count separately, so these are submission cohorts, not counts of distinct people. Exclude rival times below 0.015 s rather than flooring them; our time is floored there. Memory below 1024 KB means time only. N rivals gives the displayed denominator N+1, including our candidate, with tied ranks shared. No 30% improvement rule or separate first-place target applies.

The PyPy alternative and CPython base are separate runtime observations, not a controlled same-interpreter comparison. Rust fallback includes two Rust1.25 submissions and one Rust1.58 submission; it is a numerical cohort rather than peerless qualitative approval. A qualifying basic file does not need an identical optimized copy.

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
