# 1823. Ideal Gas

[Timus 1823](https://acm.timus.ru/problem.aspx?space=1&num=1823) · difficulty 348 · math

Original problem credited to Benoît Paul Émile Clapeyron and Dmitri Mendeleev, from the XII USU Open Personal Contest, March 19, 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

The ideal gas law pV = nRT links pressure p, amount of gas n, volume V
and temperature T, with R = 8.314. Three of the four values are given;
find the fourth. Volume and temperature must be positive. Print
"error" if the data contradict each other and "undefined" if the value
is not determined uniquely.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

Three lines "X = value" for three different quantities X among p, n, V
and T, each value a non-negative integer up to 1000. The given V and T
are positive.

Units are p in Pa, n in mol, V in m³ and T in K; R = 8.314 J/(mol·K) is the specified constant.

## Output

"X = value" with absolute or relative error at most 10⁻⁶, or "error",
or "undefined".

## Checking

Repository tests compare numeric tokens with |actual-reference| <= 1e-6·max(1,|reference|), reject nonfinite values, and compare nonnumeric tokens exactly.

## Examples

### Example 1

Input:

```
T = 3
V = 4
n = 2
```

Output:

```
p = 12.471000
```

## Solution

Solve pV = nRT for the missing value; the given values are integers,
so every zero test is exact.

- p = nRT/V and n = pV/(RT): V and T are given and positive, so the
  result is always defined, possibly 0.
- V = nRT/p: if p = 0 the equation reads 0 = nRT, which holds for every
  V when n = 0 ("undefined") and for none when n > 0 ("error"). If
  p > 0 and n = 0, V would be 0, which is not allowed ("error").
- T = pV/(nR) works the same way with n in place of p.

Use R = 8314/1000 to keep each result as an exact integer fraction a/b.
Round a/b to six decimal places using integer arithmetic, rounding ties
up, then print the integer and six-digit fractional parts with a literal
decimal point. Java uses `Locale.ROOT` for the digits. The absolute
rounding error is at most 0.0000005, and all intermediate values fit in
signed 64-bit integers under the input bounds.

For I input bytes, reading costs O(I); the bounded arithmetic costs O(1). Both Python and both Rust programs retain O(I) input storage. C++, Go and Java read incrementally with O(1) state: maps hold at most three quantities and buffers have fixed bounds. The canonical three lines have bounded length. The largest scaled numerator is 8.314·10¹⁵; adding half a denominator still fits signed 64 bits.

In the own example, p = 2·8.314·3/4 = 12.471, printed as 12.471000.

Pitfalls:

- zero pressure or zero gas is allowed and is a valid answer when p or
  n is the unknown;
- a computed volume or temperature of zero is an error, not an answer;
- the lines may come in any order;
- test 15 checks ordinary zero-pressure formatting, without forcing a locale. Teaching Java already uses `Locale.ROOT` and the integer format `%d.%06d` with a literal point; compact Java emits digits directly. The old claim that this fixture exposed a default-locale bug was unsupported.

## Optimized solutions

Go and Rust replace the teaching maps with four slots ordered p,V,n,T. Presence is separate from the value, so zero is not confused with a missing quantity. In 1000pV = 8314nT, index XOR 1 selects the same-side partner and XOR 2 the other side. A zero numerator and denominator mean undefined; a zero denominator or a forced zero V/T means error. Otherwise exact integer arithmetic rounds half up to six decimals. Go uses a 64-byte input buffer, 40-byte output buffer and 20-byte digit scratch instead of fmt/map machinery. The longest valid answer needs at most 19 bytes. Rust removes HashMap but still retains its whole input String. Selected paired runs are Go 0.015 s/1116 KB → 0.015 s/776 KB and Rust 0.031 s/424 KB → 0.031 s/208 KB: displayed times tie; memory falls.

Java replaces Scanner/HashMap with four long scalars, sentinel −1, 1024-byte input/output buffers and direct integer digit emission. It preserves the gas equation, zero branches and half-up rounding. Selected runs are 0.093 s/1736 KB → 0.078 s/504 KB. A single displayed tick does not establish a reproducible speedup.

Python preserves the teaching dictionary, arithmetic and zero branches. It reads raw bytes, decodes ASCII, then, after main returns, flushes stdout before os._exit(0). Both Python files retain O(I) input storage. The teaching run is CPython 3.12, 0.078 s/572 KB; the alternative is PyPy 3.10, 0.125 s/284 KB. Both source and runtime differ, so this is not a controlled same-runtime improvement measurement. Lower memory alone does not admit the slower alternative under the current time-only rule below 1024 KB; its star remains.

The teaching C++ and CPython files already supply qualifying implementations without copies. Teaching Java is retained for clarity but fails the memory target; compact Java supplies qualifying coverage. The historical PyPy alternative is retained with its explicitly unmet time target.

## Language notes

Apply the common [rating criteria](../../RATING_CRITERIA.md): ordinary top ten OR top 15%, checking only time below 1024 KB; with 1–10 foreign entries on the exact compiler, use the prescribed first/second/third reference and the larger of its 15% time allowance and one displayed tick. Memory, when applicable, has only the 15% allowance. Exclude foreign times below 0.015 s before selecting cohorts; floor our own shorter times to 0.015 s. First place in every family and a separate 30% improvement rule are obsolete.

In the saved comparison, C++ has 27 eligible current-compiler rivals and time place 1/28; 384 KB means time alone matters. Java has 17 rivals: teaching time 1/18 but memory 13/18 at 1736 KB fails, while compact Java time 1/18 at 504 KB passes. Retained simple versions are not marked as optimization targets.

CPython has four exact-compiler rivals. The prescribed third reference is 10973524 at 0.093 s/516 KB, giving max(0.10695, 0.109) = 0.109 s; teaching CPython at 0.078 s/572 KB passes time alone. PyPy has twelve exact-compiler rivals, so ordinary ranking applies in the current Python-family cohort: time 11/17 fails both top ten and top 15% (limit 3), despite memory place 1/17. This alternative does not prevent the teaching CPython file from covering the family.

Go and Rust have no current foreign entries and fall back to older versions of their own family. Each has one eligible older rival; ordinary ranks are Go time/memory 1/2 and Rust time 2/2. These are fallback cohorts, not small exact-compiler reference cases. Both Go versions qualify (the 1116 KB teaching run also passes memory); both Rust runs are below 1024 KB and qualify by time. No source bytes or Accepted measurements were changed.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1823_math.cpp](1823_math.cpp) | G++ 13.2 x64 | math | O(I) input; O(1) arithmetic; O(1) state | AC | 0.015 s | 384 KB | 11325589 |
| [1823_math.go](1823_math.go) | Go 1.14 x64 | math | O(I) input; O(1) arithmetic; O(1) state | AC | 0.015 s | 1116 KB | 11298046 |
| [1823_math.java](1823_math.java) | Java 1.8 | math | O(I) input; O(1) arithmetic; O(1) state | AC | 0.093 s | 1736 KB | 11298047 |
| [1823_math.py](1823_math.py) | Python 3.12 x64 | math | O(I) input; O(1) arithmetic; O(I) space | AC | 0.078 s | 572 KB | 11298048 |
| [1823_math.rs](1823_math.rs) | Rust 1.75 x64 | math | O(I) input; O(1) arithmetic; O(I) space | AC | 0.031 s | 424 KB | 11325613 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1823_math_optimized.go](1823_math_optimized.go) | Go 1.14 x64 | math | O(I) input; O(1) arithmetic; O(1) state | AC | 0.015 s | 776 KB | 11311181 |
| [1823_math_optimized.rs](1823_math_optimized.rs) | Rust 1.75 x64 | math | O(I) input; O(1) arithmetic; O(I) space | AC | 0.031 s | 208 KB | 11310736 |
| [1823_math_optimized.java](1823_math_optimized.java) | Java 1.8 | math | O(I) input; O(1) arithmetic; O(1) state | AC | 0.078 s | 504 KB | 11325039 |
| [1823_math_optimized.py](1823_math_optimized.py) \* | PyPy 3.10 x64 | math | O(I) input; O(1) arithmetic; O(I) space | AC | 0.125 s | 284 KB | 11325491 |

\* Accepted PyPy alternative with a known unmet time target; the qualifying teaching CPython file covers the family.
