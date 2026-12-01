# 1286. Starship from the VAZ plant

[Timus 1286](https://acm.timus.ru/problem.aspx?space=1&num=1286) · difficulty 654 · number_theory

Original problem by Alexander Klepinin, from the Ural State University Personal Contest 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A ship at integer point (x, y) can only jump like a generalized knight:
by (±p, ±q) or by (±q, ±p). Can it reach (x1, y1)? All numbers are
integers with absolute value at most 2 · 10⁹.

Time limit: 1 second. Memory limit: 64 MB.

## Input

p and q, then x and y, then x1 and y1.

## Output

`YES` or `NO`.

## Checking

As in `tests.json`, output exactly one case-sensitive `YES` or `NO`
token according to reachability. Surrounding whitespace is ignored;
extra tokens do not match.

## Examples

### Example 1

Input:

```
6 10
-3 5
13 21
```

Output:

```
YES
```

### Example 2

Input:

```
6 10
-3 5
13 23
```

Output:

```
NO
```

## Solution

Let g = gcd(|p|, |q|). Every jump changes both coordinates by multiples
of g, so the offset (dx, dy) must be divisible by g. Dividing everything
by g leaves coprime steps a and b. Two jumps (a, b) and (a, −b) add up
to (2a, 0), and likewise (2b, 0) is reachable, so by Bézout (2, 0) and
(0, 2) are. Then:

- if a and b are both odd, every jump changes x + y by an even amount,
  so dx/g + dy/g must be even; and the jump (a, b) shifted by multiples
  of (2, 0) and (0, 2) gives (1, 1), so every such point is reachable;
- otherwise, say a is odd and b even: the jump (a, b) shifted the same
  way gives (1, 0), the jump (b, a) gives (0, 1), and every point is
  reachable.

When p = q = 0 the ship cannot move at all. Set
`U = max(2, |p|, |q|)` and let `I` count input bytes and `B` fixed
I/O buffers. The gcd/divisibility algorithm takes `O(log U)` arithmetic
operations, or `O(I + log U)` including parsing; the bound stays valid
for zero steps. This is a word-arithmetic bound, not a bit-complexity
claim for unbounded Python integers. Under the stated input limits,
steps, offsets up to 4·10⁹, and sums up to 8·10⁹ all fit signed 64 bits.
Simple Java and Rust use `O(log U)` recursive gcd frames. Simple Rust
also retains the input, for `O(I+B+log U)` space; Java uses
`O(B+log U)`. Simple Python uses `O(I+B)` peak text/token storage, while
C++ and Go use bounded buffers and a constant number of arithmetic
words. With six bounded input integers, these bounds have fixed limits.

Pitfalls:

- p and q may both be zero (tests 03, 04), and one of them may be zero
  (test 05);
- steps may be negative (test 11);
- the offset reaches 4 · 10⁹, beyond 32 bits (tests 08, 09);
- in C-like languages the remainder of a negative odd number is −1, so
  oddness is tested with `% 2 != 0`.

An independent integer-lattice basis certifies all test answers. It is
also checked against breadth-first search for every step pair in `0..4`
and every target with both coordinates in `[-8,8]`, including the boundary.

## Language notes

- All languages compute the same gcd and parity test. C++, Go, Java and
  Rust use signed 64-bit integers; Python uses arbitrary-precision integers.

## Optimized solutions

Optimized Go, Java and Python express the normalized parity condition
using remainders modulo twice the gcd, keeping original coordinate
units. Go uses a 64-byte refill buffer and direct `syscall` reads/writes;
Java parses signed bytes through `BufferedInputStream` instead of
`Scanner`, and makes gcd iterative. Python reads/splits binary input
from descriptor 0 instead of decoded text; it still reads the complete
input, so peak storage is `O(I+B)`. These changes reduce conversion
overhead rather than changing the mathematical test.

Rust instead compares trailing-zero counts of the absolute steps to
detect whether both normalized steps are odd. Its binary gcd uses
`u32` values (safe for |p|,|q| ≤ 2·10⁹), while offsets and sums remain
`i64`. It uses a C entry point and platform-specific C read/write calls
with a 128-byte refill buffer, keeping six parsed values without a
decoded input string. Go and Rust trade high-level stream convenience
for explicit platform I/O. The optimized native versions use constant
arithmetic storage plus fixed buffers, with no recursive gcd stack.

Python 3.12 x64, submission 11318499. Time 0.109 → 0.078 s, memory 400 → 436 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11322401 · Go 1.14 x64 №11322465 · Java 1.8 №11322466 · Python 3.12 x64 №11322467 · Rust 1.75 x64 №11322468.

Java 1.8, submission 11322444. Time 0.093 → 0.093 s, memory 1560 → 360 KB.

Go 1.14 x64, submission 11322469. Time 0.015 → 0.015 s, memory 1068 → 304 KB.

Rust uses binary GCD for divisibility and compares powers of two to decide whether both normalized steps are odd. Rust 1.75 x64, submission 11323306. Time 0.015 → 0.015 s, memory 208 → 52 KB.

The saved audit admits C++ and optimized Python by ordinary time
ranking, and optimized Java plus both Rust versions by the sparse
exact-compiler time comparison; all these receipts use less than
1024 KB. Simple Java and Python remain teaching versions despite
missing their required comparisons. Go has no numerical reference;
a prior model-assisted qualitative approval exists for its unchanged
optimized source. Adding Checking changes that approval’s English
statement hash, so its binding needs explicit follow-up rather than
automatic renewal. The existing Go marker is retained; unknown
numerical ranking is distinct from failure. All exact source hashes
and paired Accepted measurements are unchanged.

## Solutions

The earlier qualitative approval of `1286_number_theory_optimized.go` has been individually revalidated against `1286_number_theory.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1286_number_theory.cpp](1286_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(I + log U) | AC | 0.015 s | 112 KB | 11322401 |
| [1286_number_theory.go](1286_number_theory.go) | Go 1.14 x64 | number_theory | O(I + log U) | AC | 0.015 s | 1068 KB | 11322465 |
| [1286_number_theory.java](1286_number_theory.java) | Java 1.8 | number_theory | O(I + log U) | AC | 0.093 s | 1560 KB | 11322466 |
| [1286_number_theory.py](1286_number_theory.py) | Python 3.12 x64 | number_theory | O(I + log U) | AC | 0.109 s | 400 KB | 11322467 |
| [1286_number_theory.rs](1286_number_theory.rs) | Rust 1.75 x64 | number_theory | O(I + log U) | AC | 0.015 s | 208 KB | 11322468 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1286_number_theory_optimized.py](1286_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(I + log U) | AC | 0.078 s | 436 KB | 11318499 |
| [1286_number_theory_optimized.java](1286_number_theory_optimized.java) | Java 1.8 | number_theory | O(I + log U) | AC | 0.093 s | 360 KB | 11322444 |
| [1286_number_theory_optimized.go](1286_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(I + log U) | AC | 0.015 s | 304 KB | 11322469 |
| [1286_number_theory_optimized.rs](1286_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(I + log U) | AC | 0.015 s | 52 KB | 11323306 |

\* Go is Accepted; no numerical ranking reference is available. Its prior qualitative review requires the statement-binding follow-up described above; this marker does not assert a measured failure.
