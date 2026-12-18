# 2099. One right-angle turn through four points

[Timus 2099](https://acm.timus.ru/problem.aspx?space=1&num=2099) · difficulty 574 · geometry

Original problem by Denis Dublennykh, from the Open Ural FU Personal Contest 2014.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

Can a point flying in a straight line pass A and then B, turn by 90°,
and then fly in a straight line through C and then D? The turning point
may be B or C. The limits are 1 second and 64 MB.

## Input

Four lines contain the three integer coordinates of A,B,C,D in that order. Every coordinate lies in[-1000000,1000000], inclusive. The four points are pairwise distinct; the turn may coincide with B or C, and the visit order A,B,C,D is mandatory.

## Output

`Valid` or `Invalid`.

## Checking

Local judging is exact: run_tests.same compares the COMPLETE actual and expected strings after rstrip(). Only whole-output trailing whitespace is ignored. Case, leading whitespace, spaces inside `Valid`/`Invalid`, and extra output remain significant. Print exactly `Valid` or `Invalid`; no numerical tolerance is involved.

## Examples

### Example 1

Input:

```
1 2 3
2 3 3
5 4 4
7 2 6
```

Output:

```
Valid
```

## Solution

The first line is A + t·AB and the second goes through C with direction
CD, both travelled forwards. The flight works exactly when:

- AB · CD = 0, the turn is a right angle;
- AC · (AB × CD) = 0, the two lines lie in one plane, so being
  perpendicular they meet in a point P;
- P = A + t·AB with t = (AC · AB) / |AB|² (the foot of the second line on
  the first, since CD ⊥ AB) is not before B: AC · AB ≥ |AB|²;
- C is not before P on the second line: (C − P) · CD = AC · CD ≥ 0,
  because the AB part of C − P is orthogonal to CD.

The mixed product equals, up to sign, the determinant of AB, AC and AD.
The determinant is affine in each point, so the maximum absolute
value is attained at cube corners. The corner bound is 1.6·10¹⁹,
which exceeds signed 64 bits. The simple C++ and Rust versions
use 128-bit integers, while Go and Java use big integers.

In the own example AB=(1,1,0), CD=(2,-2,2), and the turning point is P=(4,5,3). It lies after B on the first ray; C=P+CD/2 and D=P+3 CD/2 come in the required order. AB and CD are perpendicular, so the answer is Valid.

Arithmetic over twelve bounded coordinates takes O(1) work and numerical state, including fixed-dimension big integers. Let I be input text bytes. Actual reading is O(I): both Python files and simple Rust retain the full input/split tokens, O(I) space; simple Java Scanner has a conservative O(I) buffer bound, constant on ordinary short input. C++/Go and optimized Java/Rust use bounded I/O and fixed-size coordinate state, O(1) space. This distinguishes total buffering from the constant arithmetic. All dot products have absolute value≤12000000000000; cross components≤8000000000000; the mixed-product bound is 16000000000000000000, requiring signed 128-bit or big integers.

## Optimized solutions

Java splits each coordinate of AC into a quotient and a remainder
in base 65 536. Each component of AB × CD is at most 8·10¹² in
absolute value, so the two sums H and L fit in signed 64 bits.
The product vanishes exactly when L is divisible by 65 536 and
H + L / 65 536 is zero.

Optimized Python inlines vector arithmetic into scalar locals instead of helper calls, temporary vector lists, zip and sum. It rejects a non-right angle first, then checks both forward-order inequalities BEFORE computing the mixed product; the base checks coplanarity before those inequalities. It reads sys.stdin.buffer with a lazy map of integers, but read().split() still retains O(I) input at peak. Both use exact Python integers and the same geometric criterion. The paired .093 s/520 KB base and .078 s/472 KB optimized runs describe individual measurements, not a proven repeatable or asymptotic speedup.

**Timus submissions**

- Simple · G++ 13.2 x64, №11318402 · Java 1.8, №11318403 · Python 3.12 x64, №11318407 · Rust 1.75 x64, №11318409.
- Optimized · Java 1.8, №11318393 · Python 3.12 x64, №11318399.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11318402 · Java 1.8 №11318403 · Python 3.12 x64 №11318407 · Rust 1.75 x64 №11318409 · Go 1.14 x64 №11322396.

Rust evaluates dot products in 64 bits and widens the scalar triple product to 128 bits. Rust 1.75 x64, submission 11323329. Time 0.015 → 0.046 s, memory 232 → 48 KB.

## Language notes

C++ uses __int 128 for the triple product; Go math/big.Int and simple Java BigInteger widen only that calculation. Simple Rust uses i 128 vectors and full read_to_string; optimized Rust uses i 64 dots, i 128 triple product, a 1024-byte native-read parser and fixed 12 coordinates, with EOF completing the final number. A short output write is detected as failure. Optimized Java uses BufferedInputStream and splits AC in base 65536; with |AC_i|≤2000000, truncated |q_i|≤30 and |r_i|≤65535. Thus |H|≤720000000000000 and |L|≤1572840000000000000 fit long, including negative remainders; total is 65536*H+L, so zero iff L%65536==0 and H+L/65536==0. No floating geometry or epsilon is used.

Four simple sources (C++,Go,Java,Rust) only correct one bound comment from 5*10^19 to 1.6*10^19; executable code is unchanged. Their table IDs/measurements remain HISTORICAL evidence of previous bytes and require NEW exact-source Accepted. The other four sources and all meaningful simple versions are preserved. The former Rust approval binds BOTH the old simple Rust and old C++ reference, and must remain unapplied after these byte/Checking changes until fresh Accepted and individual revalidation. No new approval is inferred merely from passing local tests.

Shared [rating criteria](../../RATING_CRITERIA.md): ordinary top 10 OR top 15%;1–10 EXACT rivals instead use reference 1/2/3,15% allowance and minimum one timer tick. Our memory<1024 KB waives memory; otherwise both metrics matter. Exclude our author and foreign sub 0.015 s BEFORE cohort selection; floor our own faster results. No first-place/30%-improvement rule or ID cutoff. Historical rows: C++ time 1/72 qualifies; Go EXACT 2 rivals SECOND#10871477 at 0.031 s/1276 KB caps 0.046 s/1467.40 KB, our 0.031 s/1168 KB passes BOTH. Java 11 exact uses ordinary ranks: base time 10/12 and memory 9/12 meet TOP 10, optimized time 2/12 qualifies with 360 KB and memory waived. Python 43 exact uses ordinary current-family ranks: base time 10/48 and optimized 1/48 qualify time only with 520/472 KB. These numerical observations DO NOT supply Accepted for changed comment bytes. Rust has ZERO foreign rivals even after version fallback, so numerical rank is UNKNOWN; its prior qualitative approval is now held for fresh candidate/reference Accepted. Preserve the existing optimized star without calling unknown a measured failure.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2099_geometry.cpp](2099_geometry.cpp) | G++ 13.2 x64 | geometry | O(I) input + O(1) arithmetic; O(1) space | AC | 0.015 s | 112 KB | 11333987 |
| [2099_geometry.go](2099_geometry.go) | Go 1.14 x64 | geometry | O(I) input + O(1) arithmetic; O(1) space | AC | 0.031 s | 1136 KB | 11333431 |
| [2099_geometry.java](2099_geometry.java) | Java 1.8 | geometry | O(I) input + O(1) arithmetic; O(I) space | AC | 0.125 s | 1668 KB | 11333989 |
| [2099_geometry.py](2099_geometry.py) | Python 3.12 x64 | geometry | O(I) input + O(1) arithmetic; O(I) space | AC | 0.093 s | 520 KB | 11318407 |
| [2099_geometry.rs](2099_geometry.rs) | Rust 1.75 x64 | geometry | O(I) input + O(1) arithmetic; O(I) space | AC | 0.031 s | 228 KB | 11333994 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2099_geometry_optimized.java](2099_geometry_optimized.java) | Java 1.8 | geometry | O(I) input + O(1) arithmetic; O(1) space | AC | 0.093 s | 360 KB | 11318393 |
| [2099_geometry_optimized.py](2099_geometry_optimized.py) | Python 3.12 x64 | geometry | O(I) input + O(1) arithmetic; O(I) space | AC | 0.078 s | 472 KB | 11318399 |
| [2099_geometry_optimized.rs](2099_geometry_optimized.rs) \* | Rust 1.75 x64 | geometry | O(I) input + O(1) arithmetic; O(1) space | AC | 0.046 s | 48 KB | 11323329 |

\* Rust numerical rank is unknown because no rivals exist. The existing marker is retained; the earlier source-bound approval is held for fresh candidate/reference Accepted, not a measured rating failure.
