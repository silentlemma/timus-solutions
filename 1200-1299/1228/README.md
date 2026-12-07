# 1228. The bounds of an array from its index multipliers

[Timus 1228](https://acm.timus.ru/problem.aspx?space=1&num=1228) · difficulty 109 · math

Original problem from the Central Russia regional quarterfinal of the ACM ICPC 2002–2003, Rybinsk, October 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

An `n`-dimensional array `array[0..k1, 0..k2, …, 0..kn]`, `n ≤ 20`, is
laid out with the last index changing fastest, so element
`X[i1, …, in]` has number `1 + D1·i1 + … + Dn·in` for some multipliers
`Di`. Given the multipliers and the total number of elements `s`, find
the upper bounds `k1, …, kn`.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains n (1 ≤ n ≤ 20) and s (1 ≤ s < 2³¹ − 1). Each of the next n lines contains one multiplier D1, …, Dn, in order.

## Output

`k1, …, kn` (`0 < ki ≤ 1000`) separated by spaces or line breaks.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
4 180
90
18
6
1
```

Output:

```
1 4 2 5
```

## Solution

Stepping index `i` by one skips a whole block of the dimensions after
it, so `D(i−1) = Di · (ki + 1)`, and the whole array is one block of the
first dimension: `s = D1 · (k1 + 1)`. Reading the multipliers with `s` in
front, every bound is one less than the quotient of two neighbours:
`k1 = s/D1 − 1` and `ki = D(i−1)/Di − 1`. `O(n)`.

With bounded integer strides, arithmetic takes O(n) time. Basic C++/Go/Java store n+1 values, O(n) entries. Basic Python parses the whole input temporarily, then retains integer arrays and answer text; basic Rust retains its input String as well. Their peak space is O(I+n) for I input bytes. Optimized C++/Rust stream each ratio with O(1) arithmetic state and I/O buffers. Optimized Java accumulates O(n) output text. Optimized Python retains a bounded token block and O(n) answer text, O(n+B+T) space for block B and longest token T. Optimized Go retains both its sizes array and input bytes, O(I+n).

Pitfalls:

- The last multiplier is 1. For the first division use s as the predecessor of D1, so k1=s/D1−1; later use the previous multiplier as numerator.
- All products remain below 2³¹−1, so signed 32-bit integers suffice for the arithmetic.

The bounds were checked by multiplying `ki + 1` back into `s` on 59 generated
arrays, and compared with a separately written solution on every test.

## Optimized solutions

The optimized C++ solution reads the multipliers one at a time and keeps
only the previous one, printing each bound as soon as its divisor
arrives, instead of storing `s` and all the multipliers in a
`std::vector`: {optimized C++ implementation}.

The optimized Java solution parses the numbers digit by digit straight
from `System.in` instead of creating a `Scanner`, and keeps only the
previous multiplier instead of an array of all of them:
{optimized Java implementation}.

optimized Python implementation. Keep the same consecutive-ratio reconstruction: start with total size s and output previous/current-1 for each next multiplier. The final multiplier is processed in the same way; valid input supplies exact positive ratios. There are O(n) bounded-integer divisions. The 65536-byte chunk tokenizer carries only the unfinished token across reads, avoiding the complete decoded input and all input integers. It still builds the list of answer strings and joins it: O(n) output storage plus bounded parser storage under the token-size limits. The standalone judge program explicitly flushes stdout before os._exit(0), skipping normal interpreter finalization. The resource observations depend on the complete implementation and runtime; they do not isolate an exit-related memory gain. The exit change alone does not improve asymptotic complexity, and its runtime benefit is not a portable guarantee. The simple version remains unchanged.

optimized Rust implementation. Keep the same consecutive-ratio reconstruction: start with total size s and output previous/current-1 for each next multiplier. The final multiplier is processed in the same way; valid input supplies exact positive ratios. There are O(n) bounded-integer divisions. Read and emit each ratio immediately, retaining only previous and current. No input vector, per-answer strings or joined output are needed: O(1) auxiliary state. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Go implementation. Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a reused output buffer. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

## Language notes

The exact-source audit qualifies both C++ versions, optimized Go/Java, simple CPython and both Rust versions. Readable Go and Java remain teaching alternatives. Basic Go needs both time and memory comparisons and misses its memory reference; optimized Go is below the memory-waiver threshold and qualifies on time. The optional PyPy implementation is assessed by its current table marker; basic CPython already covers Python. Rust qualifies numerically through the same-language compiler fallback. Apply the shared [rating criteria](../../RATING_CRITERIA.md), using one qualifying implementation per language.

The readable Rust proof comment states the full multiplier relation: a dimension multiplier times that dimension size equals the preceding multiplier, or the total size for the first dimension. The arithmetic and meaningful teaching version are preserved.

The source revisions discussed above have now received their own Accepted results. The solution tables list the final source-matched submission IDs and paired time/memory measurements; earlier observations describe previous revisions. All meaningful simple implementations remain available.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1228_math.cpp](1228_math.cpp) | G++ 13.2 x64 | math | O(n) | AC | 0.015 s | 200 KB | 11283732 |
| [1228_math.go](1228_math.go) | Go 1.14 x64 | math | O(n) | AC | 0.001 s | 1136 KB | 11283735 |
| [1228_math.java](1228_math.java) | Java 1.8 | math | O(n) | AC | 0.125 s | 1616 KB | 11283739 |
| [1228_math.py](1228_math.py) | Python 3.12 x64 | math | O(n) | AC | 0.078 s | 424 KB | 11283737 |
| [1228_math.rs](1228_math.rs) | Rust 1.75 x64 | math | O(n) | AC | 0.015 s | 208 KB | 11331096 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1228_math_optimized.cpp](1228_math_optimized.cpp) | G++ 13.2 x64 | math | O(n) | AC | 0.001 s | 128 KB | 11304270 |
| [1228_math_optimized.java](1228_math_optimized.java) | Java 1.8 | math | O(n) | AC | 0.062 s | 352 KB | 11304271 |
| [1228_math_optimized.py](1228_math_optimized.py) \* | PyPy 3.10 x64 | math | O(n) | AC | 0.109 s | 196 KB | 11338286 |
| [1228_math_optimized.rs](1228_math_optimized.rs) | Rust 1.75 x64 | math | O(n) | AC | 0.015 s | 52 KB | 11324870 |
| [1228_math_optimized.go](1228_math_optimized.go) | Go 1.14 x64 | math | O(n) | AC | 0.031 s | 988 KB | 11330997 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
