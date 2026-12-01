# 1885. Passenger Comfort

[Timus 1885](https://acm.timus.ru/problem.aspx?space=1&num=1885) · difficulty 186 · math

Original problem by Denis Dublennykh, from the NEERC 2011 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A plane must climb to h metres within the first t seconds and then keep
that height. It climbs at most v metres per second and may not descend
before reaching h. Passengers' ears are blocked exactly while the plane
climbs faster than x metres per second. Find the least and the greatest
possible time with blocked ears.

Time limit: 1 second. Memory limit: 64 MB. Speed may change instantaneously. Before reaching h the vertical speed is nonnegative; reaching h early is allowed, followed by level flight. The threshold is strict: speed exactly x does not block the ears.

## Input

One line contains four integers h, t, v, x: 5000 ≤ h ≤ 12000, 50 ≤ t ≤ 1200, 1 ≤ x < v ≤ 100 and h ≤ t·v. Heights are in metres, time in seconds, and vertical speeds in metres per second.

## Output

The least and the greatest time, each with absolute or relative error at most 10⁻⁶.

## Checking

The manifest uses float:1 e-6. The runner requires the same number of tokens, finite values, and abs(actual − expected) ≤ 10⁻⁶·max(1, abs(expected)) for each token. Two answers are required in minimum/maximum order; formatting width is not checked. Independent validation uses exact rational vertices of a two-variable linear feasibility region, not a floating C++ answer, and checks every result to absolute error ≤10⁻⁶. CPython and the listed PyPy version are checked separately.

## Examples

### Example 1

Input:

```
7500 300 60 15
```

Output:

```
66.666667 300.000000
```

## Solution

Let B be the total duration of speeds strictly above x, and Z the height gained during those seconds. Every remaining second gains at most x metres, so h ≤ v·B + x·(t−B). Thus B ≥ max(0,h−t·x)/(v−x). If h≤t·x, a climb at h/t≤x gives zero. Otherwise a duration B at v and t−B at x attains the lower bound; instantaneous speed changes make this schedule legal.

For the greatest duration, B≤t and x·B<h whenever B>0, since fast speed is strictly greater than x. The reported upper endpoint is min(t,h/x). If h/t>x, climbing at h/t for all t seconds attains t. If h≤t·x, this endpoint is only a supremum: climb at x+ε≤v for h/(x+ε) seconds, then stay level. As ε tends to zero from above, the duration approaches h/x (including h/x=t at equality) but never attains it. This strict-threshold distinction does not change the requested numerical endpoint.

In our example h−t·x=3000 and v−x=45, so the minimum is 200/3 seconds, rounded in the sample to 66.666667. The constant speed h/t=25 is above 15 and below 60, so the maximum 300 is attained. A speed equal to 15 would not count.

An independent oracle enumerates intersections of the linear bounds 0≤B≤t, x·B≤Z≤v·B and 0≤h−Z≤x·(t−B), then selects the minimum and maximum B among feasible vertices using exact fractions. The lower speed equality in the fast group is a closure used for the supremum, not a claim that speed x blocks ears. Vertex witnesses yield two-speed schedules or their limiting families. Boundary cases include h=t·v, h=t·x, one metre on either side, denominators 1..99 and the full legal speed-pair range.

Arithmetic uses a constant number of bounded operations. With I input bytes, parsing takes O(I) time; all table bounds include it. Basic Python and optimized Python read the whole input line, O(I) storage. Basic Rust retains the whole input String and four parsed doubles, O(I). Basic Java Scanner and C++/Go library readers have a conservative O(I) token-buffer bound. Compact Java's 1024-byte input/64-byte output and Rust's fixed C-I/O state use O(1) auxiliary space. For canonical bounded-width input all eight versions are O(1) in time and space.

## Optimized solutions

Java uses exact integer numerators/denominators and long division to emit twelve fractional digits directly. The absolute truncation error is below 10⁻¹². Both denominators are 1..99 (or 1 for the clipped t), and remainder×10≤980. Every answer≤t≤1200 needs at most 4 integer digits; two outputs need at most 36 bytes including dots and separators, within 64. The 1024-byte parser counts all input bytes. No double, Locale.US or general formatter is used.

Accepted #11327530 is 0.078 s/336 KB. Its downloaded-source binding is verified by the auditor after line-ending normalization; this is not a claim that downloaded bytes are identical before that normalization. Current source bytes remain unchanged. Basic #11291097 is 0.109 s/1788 KB. Older optimized #11324784 at 0.125 s/976 KB is a separate historical pair. The current compact Java row has no asterisk because it meets the shared goal.

Rust's compact source reads four doubles using checked C scanf with static %lf formats, then prints two doubles with a static printf format and six fractional digits. Live `f64` pointers and promoted arguments match the C declarations; no variable format string is used. The `no_main` entry returns through the C runtime. It avoids the basic String/vector/Rust formatter, not the extremal formulas. Both Rust times are 0.046 s; basic uses 248 KB and compact 104 KB. This is a memory/runtime representation change, not measured time improvement.

PyPy's compact Python computes integer numerators and rounds nonnegative divisions to six digits with S=10⁶ and floor((a·S+floor(b/2))/b). The rounding error is at most 0.5·10⁻⁶; clipping the maximum at t cannot increase it. h−t·x is clipped at zero. h≤12000 gives scaled intermediates at most 12000000049, well below signed 64-bit limits; t·S≤1200000000. Integer parts and zero-padded fractions are printed directly with no generic percent formatter or joined result string. Accepted #11309564 is 0.109 s/272 KB on PyPy 3.10; basic #11291095 is 0.078 s/392 KB on CPython 3.12. Thus recorded memory is lower and time higher; preserve both sources.

For the floating versions, input integers, t·x≤118800, subtraction and positive denominator≤99 are exact in `binary64`. The minimum and every un-clipped displayed quotient are≤1200; their division error is at most 2⁻⁴³ seconds. An intermediate h/x may be as large as 12000, but values above t select the exact integer t. The nonzero rational gap from t is at least 1/99, far larger than floating error, so clipping cannot select the wrong side. Printing six fractional digits adds at most 0.5·10⁻⁶, so the total is below 10⁻⁶. No numerical speed estimate substitutes for judge measurements.

## Language notes

All eight sources preserve the same minimum/supremum formulas. Basic Java uses Scanner.nextInt then double arithmetic; Go scans `float64` values, so its decimal leading-zero input is not the integer auto-base path found in other tasks. Python uses integer numerators before division, Rust's base parses four `f64` values from the whole String. Simple C++, Go, Python and Rust already qualify and need no identical optimized copies; Java's basic remains teaching material alongside its compact port.

The [shared policy](../../RATING_CRITERIA.md) applies to every family: time alone strictly below 1024 KB, otherwise both metrics; exclude rival times below 0.015 s, use the exact-version sparse reference with at least one displayed tick and explicitly record old-compiler fallback. There is no separate first-place goal or 30% base-improvement waiver.

Saved C++ has 106 current rivals after excluding 159 below 0.015 s; time 1/107 at 132 KB passes. Go has one exact rival #10212910 at 0.015 s/960 KB, limits 0.031 s/1104 KB; our 0.015 s/1088 KB meets both. Java has 40 rivals: current compact time 2/41 at 336 KB qualifies, memory 1/41 is not required; basic time 13/41 and memory 27/41 at 1788 KB fails and is retained for teaching. The Chinese-only unbound 28/41,14/41 claim is obsolete and removed, not assigned to a historical submission without evidence.

Python has 16 exact CPython and 12 exact PyPy rivals in 28 current-family rivals. Basic CPython time 3/29 at 392 KB qualifies; compact PyPy time 17/29 exceeds top 10 and ceil(15% of 29)=5, so its existing marker remains despite memory 1/29. Rust has no current rivals; explicit fallback to Rust 1.45 x64 and 1.58 x64 gives two eligible old rivals. Both sources have time 3/3 at<1024 KB and pass the ordinary top-ten rule. This is a numerical fallback, not missing ranking or a relative-improvement admission. These are cached comparisons with each ID's own paired measurements.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1885_math.cpp](1885_math.cpp) | G++ 13.2 x64 | math | O(I) including input; O(I) space | AC | 0.015 s | 132 KB | 11308434 |
| [1885_math.go](1885_math.go) | Go 1.14 x64 | math | O(I) including input; O(I) space | AC | 0.015 s | 1088 KB | 11291093 |
| [1885_math.java](1885_math.java) | Java 1.8 | math | O(I) including input; O(I) space | AC | 0.109 s | 1788 KB | 11291097 |
| [1885_math.py](1885_math.py) | Python 3.12 x64 | math | O(I) including input; O(I) space | AC | 0.078 s | 392 KB | 11291095 |
| [1885_math.rs](1885_math.rs) | Rust 1.75 x64 | math | O(I) including input; O(I) space | AC | 0.046 s | 248 KB | 11308435 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1885_math_optimized.py](1885_math_optimized.py) \* | PyPy 3.10 x64 | math | O(I) including input; O(I) space | AC | 0.109 s | 272 KB | 11309564 |
| [1885_math_optimized.java](1885_math_optimized.java) | Java 1.8 | math | O(I) including input; O(1) space | AC | 0.078 s | 336 KB | 11327530 |
| [1885_math_optimized.rs](1885_math_optimized.rs) | Rust 1.75 x64 | math | O(I) including input; O(1) space | AC | 0.046 s | 104 KB | 11325115 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
