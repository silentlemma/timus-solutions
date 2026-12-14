# 1110. All residues whose N-th power gives a remainder Y

[Timus 1110](https://acm.timus.ru/problem.aspx?space=1&num=1110) · difficulty 53 · bruteforce

Original problem from the Bulgarian National Olympiad in Informatics, Day 1.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given `N`, `M` and `Y` (`0 < N < 999`, `1 < M < 999`, `0 < Y < 999`),
find every integer `X` in `[0, M − 1]` with `X^N mod M = Y`.

The three input values N, M and Y are integers.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

`N M Y` on one line.

## Output

All such `X` in increasing order, separated by spaces, or `-1` if there
are none.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
2 10 9
```

Output:

```
3 7
```

## Solution

There are fewer than a thousand candidates, so try each `X` and compute
`X^N mod M` by repeated squaring, reducing modulo `M` after every
multiplication. `O(M log N)`.

During repeated squaring, result*b^e remains congruent to the original
X^N modulo M. Multiplying result for an odd exponent and then squaring
b while halving e preserves this invariant; e=0 gives the exact
remainder. Every X in 0..M-1 is tested exactly once, so the retained
values are precisely all roots, already ordered. The empty result
therefore justifies -1. The N=1 case takes constant work per candidate.

The power routine uses O(1) arithmetic words. Simple C++ stores O(M) root integers; simple Go/Rust store root strings and the joined answer, while simple Java stores an answer builder. Simple Python retains integer roots and formatted output. With P output bytes these answers use O(M+P), which is O(M) here because each root has at most three digits. Python/Rust retain I input bytes. Optimized C++ emits roots directly with O(1) state; optimized Java retains O(M) flags/output bytes; optimized Python retains root strings and its joined answer. Optimized Go appends decimal roots directly into one O(M) byte answer and uses a fixed 4096-byte input buffer, without retaining full input or separate root strings. Fixed library buffers are additional.

Pitfalls:

- `Y` may be `M` or larger; a remainder never is, so the answer is then
  `-1`;
- `X^N` itself is astronomically large: reduce at every step, and keep
  the products below `M²`, which fits in 32 bits;
- with `N = 1` the answer is `Y` alone whenever `Y < M`.

The answers were checked against plain repeated multiplication, `N`
multiplications for every `X`.

## Optimized solutions

optimized Java implementation. Java keeps exhaustive modular root search with repeated squaring, but pairs x with M-x: their Nth powers are equal for even N and opposite modulo M for odd N. One exponentiation therefore checks both residues; zero is handled separately, and Y>=M has no roots. A boolean array records the roots, then a bounded raw byte buffer emits them in increasing order, or -1. Since M<999, each root has at most three decimal digits and a 4*M byte answer buffer suffices. Time O(M log N), auxiliary space O(M). The direct integer parser remains; no answer table or new number-theoretic solver is introduced.

optimized Python implementation. Both Python sources already use
three-argument pow and one joined answer. The optimized source stores
root strings directly instead of an integer list converted at printing,
reads through stdin.buffer, writes without a final newline, explicitly
flushes and calls os._exit(0). Root tests and ascending order are
unchanged; an empty list still emits -1. This changes output/runtime
handling, not the exhaustive modular algorithm. The paired table receipts record lower time at higher memory for optimized Python. A single displayed tick does not by itself establish a general speedup.

The optimized C++ version prints each modular root as soon as the ascending search finds it, instead of collecting the roots in a vector. It preserves increasing output order and prints -1 when no root exists.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

The Go alternative reads tokens incrementally through a fixed 4096-byte buffer instead of retaining the whole input. It serializes answers with strconv into one byte buffer and writes it once, avoiding fmt and generic value interfaces. The ascending modular-root search and repeated-squaring power are unchanged. The output contains at most M bounded-width numbers: O(M) answer storage in addition to the fixed input buffer. Time is O(I+M log N), where I is input bytes.

## Language notes

- Python uses the built-in three-argument `pow`; the other languages
  carry a small power function.

The source revisions discussed above have now received their own Accepted results. The solution tables list the final source-matched submission IDs and paired time/memory measurements; earlier observations describe previous revisions. All meaningful simple implementations remain available.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1110_bruteforce.cpp](1110_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(M log N) | AC | 0.015 s | 196 KB | 11279202 |
| [1110_bruteforce.go](1110_bruteforce.go) | Go 1.14 x64 | bruteforce | O(M log N) | AC | 0.015 s | 1104 KB | 11279203 |
| [1110_bruteforce.java](1110_bruteforce.java) | Java 1.8 | bruteforce | O(M log N) | AC | 0.109 s | 1568 KB | 11279205 |
| [1110_bruteforce.py](1110_bruteforce.py) | Python 3.12 x64 | bruteforce | O(M log N) | AC | 0.078 s | 352 KB | 11279204 |
| [1110_bruteforce.rs](1110_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(M log N) | AC | 0.015 s | 212 KB | 11279206 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1110_bruteforce_optimized.cpp](1110_bruteforce_optimized.cpp) | G++ 13.2 x64 | bruteforce | O(M log N) | AC | 0.015 s | 128 KB | 11303557 |
| [1110_bruteforce_optimized.java](1110_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(M log N) time; O(M) auxiliary space | AC | 0.078 s | 324 KB | 11335478 |
| [1110_bruteforce_optimized.py](1110_bruteforce_optimized.py) | Python 3.12 x64 | bruteforce | O(M log N) | AC | 0.062 s | 624 KB | 11335534 |
| [1110_bruteforce_optimized.go](1110_bruteforce_optimized.go) | Go 1.14 x64 | bruteforce | O(M log N) | AC | 0.015 s | 812 KB | 11339554 |
