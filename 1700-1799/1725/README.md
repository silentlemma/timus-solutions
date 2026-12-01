# 1725. Sold Out!

[Timus 1725](https://acm.timus.ru/problem.aspx?space=1&num=1725) · difficulty 142 · math

Original problem by Denis Dublennykh (prepared by Oleg Dolgorukov), from the Ural Regional Team Programming Contest 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 0.5 seconds. Memory limit: 64 MB.

Vasya sits first in a row of n seats, at seat k; the others come one by
one until the row is full. Each enters from the end with fewer people
already sitting between it and their seat, or, on a tie, from the
nearer end. Find the largest number of people who can trip over
Vasya's legs.

## Input

n and k (1 ≤ k ≤ n ≤ 50, n even).

## Output

The largest number of people who trip over Vasya.

## Checking

The manifest compares tokens exactly: one nonnegative decimal integer, not an arrival plan. Surrounding whitespace and a final newline are ignored; extra or missing tokens, a leading plus sign or leading zeroes do not match the canonical expected spelling. There is no numerical tolerance. For local verification, subset dynamic programming explores every arrival order for all even n≤16 and every k, using the actual occupied-seat counts and the nearer-end tie rule.

## Examples

### Example 1

Input:

```
10 4
```

Output:

```
4
```

## Solution

Call the longer part of the row, beyond Vasya, the far side; it has
max(k − 1, n − k) seats. The answer is that count minus 2, but not
below 0. `O(1)`.

The two seats at the far end never trip. The last seat has nobody
beyond it, and the one before has at most one person beyond it but
Vasya on the other side, and on that tie it is nearer to its own end.

Everyone else on the far side can trip. Seat the two end seats first,
then fill the far side from its end towards Vasya. Each new person
then has only Vasya on the way from Vasya's end and at least two
people on the way from the other end, so they come in past Vasya.

People on the near side can trip too, but only when the near side is
already much fuller than the far side, and then far-side people find
too many people on Vasya's side and stop tripping. This never pays
off.

Our example has six seats to the right of seat 4. Occupy 10 and 9, then 8, 7, 6 and 5: those last four arrivals pass the first sitter. The answer is 4.

Pitfalls:

- with n = 2 or Vasya in the middle of four seats the answer is 0, not
  a negative number;
- the far side may be on either side of Vasya.

The stored programs evaluate the same bounded formula without simulating arrivals: O(1) arithmetic and scalar storage. Values are at most 50 and the answer is at most 47, so the ordinary integer types are sufficient and the clamp prevents negative output. For compact input, all table bounds are O(1). If I denotes physical input bytes including separators, parsing takes O(I); Python read/split and teaching Rust read_to_string retain O(I) input storage, while the character readers keep constant algorithmic state plus runtime I/O buffers. These are payload bounds, not judge RSS claims. The independent subset DP keeps the maximum trips for each occupied-seat mask; it compresses histories with identical future choices, rather than literally enumerating factorially many permutations.

## Optimized solutions

All variants retain the same seat-count formula and meaningful teaching sources. C++ scanf/printf avoids iostream setup; Java reads two small unsigned decimal tokens with System.in.read instead of constructing Scanner. The compact Rust source uses the C runtime, a C entry point and constant digit buffer, preserving the zero clamp. Its signed parser is more general than the legal positive inputs; no full decoded String or formatted output String is retained. The standalone Python variant reads byte tokens, prints, explicitly flushes stdout, then calls os._exit(0). This exit path skips normal interpreter teardown and is specific to a standalone judge process; it changes no asymptotic bound and is not a portable speed guarantee.

Paired Accepted evidence: C++ #11289360 (0.015 s /396 KB) to #11304482 (0.015 s /100 KB): tied time, 296 KB less (74.75%). Java #11289365 (0.125 s /1592 KB) to #11304483 (0.093 s /352 KB): 25.60% lower time and 1240 KB less (77.89%). CPython teaching #11289363 (0.062 s /340 KB) versus PyPy #11324909 (0.125 s /188 KB): 152 KB less, but slower measured time on a different interpreter. This is not a controlled same-interpreter attribution of the gain to os._exit. Rust #11304071 (0.031 s /244 KB) to #11325107 (0.015 s /60 KB): 184 KB less; a one-tick timing difference alone does not establish a reliable speedup. These percentages describe paired historical measurements, not a 30% admission rule. Every time/memory pair belongs to its stated Accepted source.

## Language notes

Apply the shared [rating criteria](../../RATING_CRITERIA.md) to every family: top ten or top 15%, with the exact-compiler 1–10-rival override and memory ignored below 1024 KB. Eligible foreign times below 0.015 s are excluded, not clamped into the rival cohort; ties share a rank. If the current compiler family has no rival, use other versions of that family. A 30% gain over our base and a separate first-place target are not admission rules.

Cached comparison: C++ both <1024 KB compare time alone, rank 1/94. Go has one exact rival #9197275 (0.031 s /1008 KB); limits 0.046 s /1159.20 KB, our 0.031 s /1060 KB passes both. Java optimized 352 KB compares only time, rank 3/111, and passes; teaching Java ranks 66/111 time and 55/111 memory, remains for clarity and is covered by the optimized file. CPython base 340 KB compares time alone, rank 1/34, covering Python. PyPy optimized 188 KB also compares time alone, but rank 27/34 exceeds top ten and the top-15% cutoff 6; its existing star remains. The lower-memory PyPy source is retained and its nonqualifying time is explicit.

Rust has no current rival and falls back to two historical rival submissions (Rust 1.25 and 1.9). Ordinary ranks apply after this fallback: optimized time 1/3, teaching time 3/3; both use <1024 KB and compare time alone, so both pass top ten. The Rust target is therefore verified numerically, not inferred from its memory improvement. All table metrics and markers are preserved. Existing qualifying Go and CPython bases need no identical optimized copy.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1725_math.cpp](1725_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 396 KB | 11289360 |
| [1725_math.go](1725_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1060 KB | 11289361 |
| [1725_math.java](1725_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1592 KB | 11289365 |
| [1725_math.py](1725_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 340 KB | 11289363 |
| [1725_math.rs](1725_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 244 KB | 11304071 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1725_math_optimized.cpp](1725_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 100 KB | 11304482 |
| [1725_math_optimized.java](1725_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 352 KB | 11304483 |
| [1725_math_optimized.py](1725_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 188 KB | 11324909 |
| [1725_math_optimized.rs](1725_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 60 KB | 11325107 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
