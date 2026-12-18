# 1753. Bookshelf

[Timus 1753](https://acm.timus.ru/problem.aspx?space=1&num=1753) · difficulty 335 · geometry

Original problem by Dmitry Ivankov, from the XI USU Open Personal Contest, March 13, 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A shelf of length L has rims of height h at both ends. A book of height
H stands upright at the left rim. Its lower edge is dragged to the
right along the shelf while its side keeps leaning on the top of the
left rim, until the book lies flat. Everything has zero thickness. Find
how far to the left of the left rim the middle of the book gets.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

Integers h, H and L (1 ≤ h < H < L ≤ 1000).

## Output

The largest shift of the middle of the book to the left of the rim,
with an error of at most 10⁻⁵.

## Checking

Repository tests compare numeric tokens with |actual-reference| <= 1e-5·max(1,|reference|), reject nonfinite values, and compare nonnumeric tokens exactly.

## Examples

### Example 1

Input:

```
4 64 100
```

Output:

```
20.784610
```

## Solution

Put the top of the left rim at (0, h) and the foot of the book at
(x, 0). The book lies along the line from the foot through the rim
top, which is r = √(x² + h²) long, so its middle at distance H/2 from
the foot is at horizontal position x(1 − H / 2r). The shift to the left
is f(x) = x(H / 2r − 1).

Its derivative is H·h² / 2r³ − 1, so f grows while r³ < H·h²/2 and
falls after, and the best moment is r = ∛(H·h²/2). That r is never
more than H, so the book still leans on the rim then. If this r is not
above h, which happens exactly when H ≤ 2h, the middle never passes
the rim and the answer is 0; otherwise x = √(r² − h²) and the answer is
f(x). L plays no part, since the book always fits on the shelf. `O(1)`.

In our example H/(2h)=8, so q=2, r=8 and x=4√3. The displacement is 12√3≈20.78460969, giving 20.784610 to six decimal places.

Pitfalls:

- a book at most twice the rim gives 0, not a negative shift;
- the rim is on the left, so the foot moving right pushes the middle
  left only while the book is steep.

Local checks compare the two algebraic forms with high-precision arithmetic and independently maximize the original displacement function numerically. Current fixtures cover the zero branch, the near-2h boundary, an exact interior optimum and independence from shelf length. Every retained source passes the complete suite; local correctness checks are separate from Accepted timing.

## Optimized solutions

`1753_geometry_optimized.java`. Java keeps the same analytic optimum. For foot distance x and r=hypot(x,h), displacement is x*(H/(2*r)-1), whose derivative is H*h*h/(2*r^3)-1. Thus the maximum is zero when H<=2*h; otherwise r=cbrt(H*h*h/2) and x=sqrt(r*r-h*h) give the maximizing displacement. At that point x<H<L, so shelf length does not constrain the result and need not be parsed. The existing cbrt/sqrt double computation is unchanged. Double.toString emits its round-trip decimal without Formatter or Locale initialization. Time and auxiliary space O(1), including the fixed 1024-byte input buffer; the original floating-point teaching source is preserved.

Exact-source Java 1.8 Accepted #11327331 is 0.109 s / 572 KB. The saved 2026-11-20 comparison and current cached cohort both give time 10/37 and memory 4/37. At 572 KB only time is required, and top ten passes; no separate first-place target applies. Previous optimized #11324797 (0.125 s / 984 KB) is a separate historical paired run, not the current source measurement. The teaching Java pair remains 0.109 s / 1816 KB.

- `1753_geometry_optimized.java`: 0.109 s / 572 KB; retained teaching base `1753_geometry.java`: 0.109 s / 1816 KB.

Go and Rust rewrite the same optimum using the ratio q = cbrt(H/(2h)). When H ≤ 2h the displacement is zero. Otherwise set f = (q−1)(q+1) and compute h·f·sqrt(f). This uses the shared factor once and avoids subtracting two large squared lengths. The result is printed directly with six decimal places. Both versions use fixed byte buffers and round to millionths before writing decimal digits. Go uses the standard handles directly. Rust enters through C main and transfers its buffers through the C runtime.

All versions evaluate a constant number of arithmetic, cbrt and sqrt operations for bounded integer dimensions, with O(1) mathematical state; H≤999 keeps the result below H/2<500. The compact Go/Rust forms use 64-byte refillable input buffers, 32-byte output buffers and 20-digit scratch arrays. Rounding to millionths stays below 500000000 and fits u64; the legal printed answer needs at most 11 bytes. Rust exposes a C main and calls CRT/POSIX read/write with live bounded slices, rather than changing the geometric algorithm. Java compact uses its 1024-byte reader and Double.toString, while the simple Java source retains Scanner and Locale.US formatting. The simple Python input line and Rust whole-input String additionally retain I physical input bytes: O(I) peak input storage, not an unbounded-input O(1) claim. Fixed runtime buffers and allocator overhead are separate. Ignoring L is valid because the maximizing foot distance is below H<L. All readable teaching sources remain.

## Language notes

Use the shared [criteria](../../RATING_CRITERIA.md): top 10 OR top 15% for all families, time alone below 1024 KB, and reference comparison instead of ranks with 1–10 exact-compiler rivals. Exclude foreign times below 0.015 s, rather than clamping those rows; use the larger relative or one-tick time allowance. There is no first-place-only or 30%-improvement admission rule.

Current cached cohorts: C++ has 31 rivals; its 132 KB base passes time alone at 1/32. Java has 36: base time 10/37 passes but memory 25/37 fails; the distinct 572 KB compact version passes time alone at 10/37 and covers Java. The base is kept for clarity and is not an optimization target. CPython has two exact rivals, not all ten Python/PyPy entries: second #10576365 (0.093 s/468 KB) gives time limit 0.109 s, so the 0.078 s/400 KB base passes time alone without a duplicate.

Go has no current-compiler rival but one Go 1.3 result after same-language fallback: base time 1/2 and memory 2/2 pass, compact 284 KB passes time alone at 1/2. Rust has no rival even after fallback and has no numerical rank; compact #11311226 has explicit private qualitative approval against exact Accepted C++ #11325580, individually rechecked for this contract. This validates algorithm and storage without assigning a measured rank. The simple Rust source remains. All eight sources, Accepted IDs and paired metrics are unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1753_geometry.cpp](1753_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 132 KB | 11325580 |
| [1753_geometry.go](1753_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.031 s | 1088 KB | 11289561 |
| [1753_geometry.java](1753_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.109 s | 1816 KB | 11289563 |
| [1753_geometry.py](1753_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.078 s | 400 KB | 11289562 |
| [1753_geometry.rs](1753_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.046 s | 236 KB | 11325633 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1753_geometry_optimized.go](1753_geometry_optimized.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.015 s | 284 KB | 11311227 |
| [1753_geometry_optimized.rs](1753_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.015 s | 56 KB | 11311226 |
| [1753_geometry_optimized.java](1753_geometry_optimized.java) | Java 1.8 | geometry | O(1) | AC | 0.109 s | 572 KB | 11327331 |
