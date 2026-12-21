# 1823. Recovering a missing gas variable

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

For I input bytes, reading costs O(I); the bounded arithmetic costs O(1). The Python and both Rust programs retain O(I) input storage. C++, Go and Java read incrementally with O(1) state: maps hold at most three quantities and buffers have fixed bounds. The canonical three lines have bounded length. The largest scaled numerator is 8.314·10¹⁵; adding half a denominator still fits signed 64 bits.

In the own example, p = 2·8.314·3/4 = 12.471, printed as 12.471000.

Pitfalls:

- zero pressure or zero gas is allowed and is a valid answer when p or
  n is the unknown;
- a computed volume or temperature of zero is an error, not an answer;
- the lines may come in any order;
- test 15 checks ordinary zero-pressure formatting, without forcing a locale. Teaching Java already uses `Locale.ROOT` and the integer format `%d.%06d` with a literal point; compact Java emits digits directly. The old claim that this fixture exposed a default-locale bug was unsupported.

## Optimized solutions

Go and Rust replace the teaching maps with four slots ordered p,V,n,T. Presence is separate from the value, so zero is not confused with a missing quantity. In 1000pV = 8314nT, index XOR 1 selects the same-side partner and XOR 2 the other side. A zero numerator and denominator mean undefined; a zero denominator or a forced zero V/T means error. Otherwise exact integer arithmetic rounds half up to six decimals. Go uses a 64-byte input buffer, 40-byte output buffer and 20-byte digit scratch instead of fmt/map machinery. The longest valid answer needs at most 19 bytes. Rust removes HashMap but still retains its whole input String. Selected paired runs are Go 0.015 s/1116 KB → 0.015 s/776 KB and Rust 0.031 s/424 KB → 0.031 s/208 KB: displayed times tie; memory falls.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Go** — same time, less memory.
- **Rust** — same time, less memory.
- **Java** — less time, less memory.

## Language notes

Java uses four long variables with −1 for a missing quantity. It writes digits directly to a bounded buffer and uses the same integer rounding as the other fast versions.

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
