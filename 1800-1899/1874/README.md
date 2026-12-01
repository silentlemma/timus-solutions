# 1874. Football Goal

[Timus 1874](https://acm.timus.ru/problem.aspx?space=1&num=1874) · difficulty 199 · geometry

Original problem by Fedor Fominykh, from the Ural Regional Team Programming Contest 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A goal is built from a vertical birch, the ground and two sticks of
lengths a and b: the birch is one post, and the sticks make the other
post and the crossbar. The goal may be any quadrilateral. Find its
largest area. The birch is taller than a + b.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

One line contains two integers a and b (1≤a,b≤10000), the stick lengths. The birch height is strictly greater than a+b.

## Output

The largest area, with at least six digits after the decimal point.

## Checking

The manifest selects float:1 e-6. The actual repository comparator requires the same number of whitespace-separated tokens. For each numeric token, both values must be finite and |actual−expected|≤10^-6·max(1,|expected|). The factor uses the expected value, so this is an absolute/relative tolerance, not a fixed six-decimal absolute checker or a requirement on the printed decimal width. The task still requests at least six fractional digits. Independent high-precision checks separately require the computed area to have absolute error below 10^-6; a loose relative comparison on large areas is not used as proof of six-decimal accuracy.

## Examples

### Example 1

Input:

```
3 4
```

Output:

```
14.735281374
```

## Solution

The quadrilateral has a right angle where the birch meets the ground.
Its diagonal c from the top of the birch side to the far end on the
ground splits it in two. One part is a right triangle with hypotenuse
c, whose area is at most c²/4, reached when its legs are equal. The
other part is the triangle of the two sticks with angle t between
them. Then c² = a² + b² − 2 ab·cos t, and the total is
(a² + b² − 2 ab·cos t)/4 + ab·sin t/2. Its derivative vanishes when
sin t + cos t = 0, so t = 135°, and the area is
(a² + b² + 2√2·ab)/4. `O(1)`.

Our unequal-stick example a=3,b=4 gives 25/4+6√2≈14.735281374. The compact six-decimal versions may print 14.735281, which also satisfies the precision requirement.

The stationary point is the global maximum: sin t−cos t≤√2 on 0≤t≤π, with equality at 135°. The right triangle can simultaneously have equal legs c/√2, and c≤a+b is less than the available birch height. This proves attainability as well as the upper bound. The formula is symmetric in a,b.

Pitfalls:

- the goal need not be a rectangle; the right angle at the foot of the
  birch is the only fixed part;
- the angle between the sticks is 135°, not 90°: a right angle there
  gives only (a + b)²/4;
- the birch is tall enough by the statement, so its height never
  limits the answer.

Independent checks bracket sqrt(2) with exact integer-square-root arithmetic, verify absolute output error, and search the unsimplified angle objective. All current stored and generated cases are checked separately from the relative-error runner.

## Optimized solutions

The compact sources retain the same area formula and all readable versions. Java reads the positive integers across 32-byte blocks, reuses that array for six-decimal output, computes (a²+b²)·250000 exactly as a long, and rounds the cross term once using CROSS_SCALE=707106.7811865475. Both a²+b²≤2·10^8 and ab≤10^8 fit int; scaled terms fit long and the whole area is below 121 million. Go/Python compute the double formula, scale by 10^6, add 0.5 and convert to an integer, then emit six fractional positions including zeros. No answer table is used. A conservative binary 64 error budget, including decimal rounding, stays below 0.6·10^-6 absolute throughout the input domain; the bound includes arithmetic roundoff, rather than assuming that scaled<2^47 alone proves accuracy. Independent high-precision checks supplement this bound.

- `1874_geometry_optimized.go`: 0.031 s / 304 KB; base `1874_geometry.go`: 0.031 s / 1136 KB; relative change: time -0.0%, memory -73.2%.
- `1874_geometry_optimized.java`. The simple Java run #11290975 used 0.140 s and 1832 KB. The earlier optimized run #11308337 used 0.109 s and 544 KB. The new run #11328166 used 0.093 s and 344 KB.
- `1874_geometry_optimized.py`: 0.140 s / 316 KB; base `1874_geometry.py`: 0.078 s / 452 KB; relative change: time +79.5%, memory -30.1%.

`1874_geometry_optimized.rs`. Keep the same closed-form area calculation in f 64 and print nine fractional digits directly with printf. The optimization changes input/output representation, not the geometric formula or its precision class. Arithmetic and auxiliary conversion state remain O(1); total parsing time is O(I). Rust uses the C runtime for input/output, avoiding full decoded input/output String values and Rust formatting. The simple accepted source remains unchanged.

Compared with `1874_geometry.rs`: time 0.031 s → 0.046 s; memory 236 KB → 112 KB.

The formula and bounded numeric output require O(1) arithmetic work and storage. Counting I input bytes gives O(I) total parsing time, shown in the tables. Basic Python retains one line, basic Rust retains the input String and parsed vector, and compact PyPy retains all input: O(I) storage. Basic Java Scanner has a safe O(I) input-buffer bound. C++/Go conversion state and compact Go 256/128/32-byte arrays, Java 32-byte array and Rust C-stdio state have O(1) auxiliary storage for the two bounded tokens. Rust compact scanf/printf prints nine fractional digits; its lower memory but slower recorded run does not imply an acceleration.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten OR top 15% for all families; time alone strictly below 1024 KB. For 1–10 exact-compiler rivals choose the prescribed first/second/third reference with 15% tolerance and at least one displayed time tick. Exclude foreign times below 0.015 s before cohort selection and disclose old-compiler fallback. The former non-C++ first-place and 30%-improvement admission wording was historical, not the current rule. All Accepted IDs and same-run metric pairs are preserved.

C++ has 68 current rivals: time 1/69 at 132 KB passes time alone. Go has one exact rival 10908153 at 0.031 s/992 KB: caps 0.046 s/1140.80 KB when memory applies. Base 0.031 s/1136 KB passes both; compact 0.031 s/304 KB passes time alone. Java has 60 current rivals: base time 34/61 and memory 39/61 at 1832 KB misses the target and is retained for teaching; compact time 2/61 at 344 KB passes. Its memory 1/61 is descriptive, not required below 1024 KB.

CPython has eight exact rivals, third 11230354 at 0.093 s/416 KB, giving a 0.109 s time cap. Base 0.078 s/452 KB passes time alone. PyPy has 11 exact rivals, so its compact time 16/20 in the current combined family cohort misses top ten and top 15%; memory 1/20 cannot waive that. Its historical asterisk remains; the basic CPython source already covers the family.

Rust has no current rival but THREE eligible historical results: Rust 1.25,1.45 x64 and 1.58 x64. Ordinary all-version fallback gives time 4/4 for both base 0.031 s/236 KB and compact 0.046 s/112 KB. Both pass top ten by time alone; this is a known fallback rank, not peerless qualitative approval or a measured-improvement waiver. The compact source is smaller but slower. Cached cohorts are identified as such, without claiming a newly fetched 18 November calendar slice.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1874_geometry.cpp](1874_geometry.cpp) | G++ 13.2 x64 | geometry | O(I) | AC | 0.015 s | 132 KB | 11309209 |
| [1874_geometry.go](1874_geometry.go) | Go 1.14 x64 | geometry | O(I) | AC | 0.031 s | 1136 KB | 11290968 |
| [1874_geometry.java](1874_geometry.java) | Java 1.8 | geometry | O(I) | AC | 0.140 s | 1832 KB | 11290975 |
| [1874_geometry.py](1874_geometry.py) | Python 3.12 x64 | geometry | O(I) | AC | 0.078 s | 452 KB | 11290970 |
| [1874_geometry.rs](1874_geometry.rs) | Rust 1.75 x64 | geometry | O(I) | AC | 0.031 s | 236 KB | 11309210 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1874_geometry_optimized.go](1874_geometry_optimized.go) | Go 1.14 x64 | geometry | O(I) | AC | 0.031 s | 304 KB | 11309758 |
| [1874_geometry_optimized.java](1874_geometry_optimized.java) | Java 1.8 | geometry | O(I) | AC | 0.093 s | 344 KB | 11328166 |
| [1874_geometry_optimized.py](1874_geometry_optimized.py) \* | PyPy 3.10 x64 | geometry | O(I) | AC | 0.140 s | 316 KB | 11309748 |
| [1874_geometry_optimized.rs](1874_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(I) | AC | 0.046 s | 112 KB | 11325114 |

\* The optional compact PyPy source is Accepted but misses its numerical time target; the simple CPython source already covers the family. Basic Java remains for teaching, while compact Java qualifies.
