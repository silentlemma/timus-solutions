# 1550. Dean's Pyramid 3

[Timus 1550](https://acm.timus.ru/problem.aspx?space=1&num=1550) · difficulty 594 · geometry

Original problem by Evgeny Krokhalev, from the Eleventh Ural Collegiate Team Programming Championship, Ekaterinburg, April 21, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A regular square pyramid of height H and base side W (both below 10⁴)
has a vertical cylindrical hole of radius R through it, centred over the
point (X, Y) of the base, with the origin at the centre of the base and
the axes along its sides. The hole meets no edge of the pyramid. Find
the volume of the pyramid with the hole, within 10⁻³.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Five real numbers: H and W on the first line, X and Y on the second, and R on the third. The strict bounds are 0 < H,W < 10000, |X| < W/2, |Y| < W/2 and 0 < R < W/2. The vertical cylindrical hole does not intersect any pyramid edge; thus its base disc lies within one face region. The base is centered at the origin and its sides are parallel to the coordinate axes.

## Output

The volume.

## Checking

The statement requests accuracy 10⁻³. Repository tests use float:0.001: exactly one finite numeric token, accepted when |actual − expected| ≤ 0.001·max(1, |expected|). Thus the local comparator permits absolute or relative error 10⁻³ and ignores whitespace between tokens; this relative allowance is a local test rule, not a stronger claim about the judge. All programs print five fractional digits.

## Examples

### Example 1

Input:

```
8 10
3 0
0.5
```

Output:

```
264.15339
```

## Solution

The solid pyramid has volume H·W²/3. Over a point (x, y) of the base
its height is H·(1 − max(|x|, |y|)/(W/2)). Since the hole meets no edge,
its disc lies inside one triangle of the base under a single face, where
the height is a linear function of (x, y). The integral of a linear
function over a disc is its value at the centre times the area, so the
hole removes πR²·H·(1 − max(|X|, |Y|)/(W/2)). `O(1)`.

Pitfalls:

- M_PI is not an ISO C++ constant; this simple source obtains π with acos(−1).

The geometry uses O(1) arithmetic operations and O(1) numeric state for five bounded real values. For I input bytes, reading/parsing takes O(I) in the usual numeric-parser model; input text retained by whole-input readers or long-token fallback paths can require O(I) storage. In particular, optimized Go and Rust start with 256-byte buffers but grow storage for longer input; Java retains its current decimal token. These input costs are separate from the constant-size volume formula and bounded five-place output.

## Optimized solutions

The optimized C++ version uses the same formula with a compile-time constant for π and C input and output. It keeps the calculation in long double and prints five decimal places. Submission 11317021 took 0.015 s and used 136 KB. The simple version took 0.015 s and used 444 KB.

Java uses the same volume formula, with direct decimal parsing and fixed-precision output. Submission 11318321 took 0.093 s and used 464 KB, versus 0.093 s and 1964 KB for the simple version.

Go computes the same volume formula and uses small buffers for decimal input and fixed-precision output. Go 1.14 x64, submission 11322933. Time 0.031 → 0.015 s, memory 1080 → 320 KB.

Python reads the five values as bytes and computes the height fraction from the distance to the nearest base edge. Python 3.12 x64, submission 11322022. Time 0.093 → 0.109 s, memory 444 → 452 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11322273 · Go 1.14 x64 №11322275 · Java 1.8 №11322277 · Python 3.12 x64 №11322278 · Rust 1.75 x64 №11322279.

Rust keeps the volume formula and uses fixed buffers for ordinary inputs and five-place output. Rust 1.75 x64, submission 11323247. Time 0.015 → 0.031 s, memory 244 → 68 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1550_geometry_parsing_optimized.py`. The standalone program flushes both output streams before os._exit(0), avoiding interpreter teardown after the complete answer has been written. This changes process shutdown, not the mathematical algorithm; the simple version remains available.

Accepted #11328762 (Python 3.12 x64): **0.062 s / 740 KB**. Archived comparison: `1550_geometry.py` (Python 3.12 x64) — 0.093 s / 444 KB (#11322278).

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

Every language evaluates the same affine-height integral. Simple sources keep ordinary numeric I/O; distinct versions change input/output buffers or π representation, and the extra Python parsing version flushes before process exit. C++ optimized evaluates in long double; the other implementations use double/float64 or Python float. Decimal parsing preserves signs and fractional inputs. The original Rust fixed-buffer path has a growing fallback, not an unconditional 256-byte input limit. Source-bound table pairs describe observed runs and tradeoffs, not guaranteed timing improvements.

C++, Java, Rust and Python have qualifying exact-source coverage; the faster Python coverage is the parsing variant, while the older distinct Python row retains its missed-target marker. Go has no numeric peer ranking and instead has an individually revalidated source-bound qualitative approval for its optimized program. Its numerical marker remains unresolved; no fictitious rank is assigned.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1550_geometry.cpp](1550_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 444 KB | 11322273 |
| [1550_geometry.go](1550_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.031 s | 1080 KB | 11322275 |
| [1550_geometry.java](1550_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.093 s | 1964 KB | 11322277 |
| [1550_geometry.py](1550_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.093 s | 444 KB | 11322278 |
| [1550_geometry.rs](1550_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.015 s | 244 KB | 11322279 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1550_geometry_optimized.cpp](1550_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 136 KB | 11317021 |
| [1550_geometry_optimized.go](1550_geometry_optimized.go) \* | Go 1.14 x64 | geometry | O(1) | AC | 0.015 s | 320 KB | 11322933 |
| [1550_geometry_optimized.java](1550_geometry_optimized.java) | Java 1.8 | geometry | O(1) | AC | 0.093 s | 464 KB | 11318321 |
| [1550_geometry_optimized.py](1550_geometry_optimized.py) \* | Python 3.12 x64 | geometry | O(1) | AC | 0.109 s | 452 KB | 11322022 |
| [1550_geometry_optimized.rs](1550_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.031 s | 68 KB | 11323247 |
| [1550_geometry_parsing_optimized.py](1550_geometry_parsing_optimized.py) | Python 3.12 x64 | geometry, parsing | O(1) | AC | 0.062 s | 740 KB | 11328762 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
