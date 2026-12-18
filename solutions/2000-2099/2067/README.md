# 2067. Pairs that no third point can join

[Timus 2067](https://acm.timus.ru/problem.aspx?space=1&num=2067) · difficulty 326 · geometry

Original problem by Alexey Danilyuk, prepared by Alexey Danilyuk and Alexander Borzunov, from the Ural Regional Team Programming Contest 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

n distinct points (sᵢ, rᵢ) are given. For two points v, u let p(v, u)
be the distance between them, and for three points let p(v, u, w) be
half the sum of the three pairwise distances. Two different points v, u
form a best pair when p(v, u) ≥ p(v, u, w) for every point w. Find all
best pairs. The limits are 2 seconds and 64 MB.

## Input

The number of points n, 2 ≤ n ≤ 2·10⁵, then n lines with the integers
sᵢ and rᵢ, −10⁸ ≤ sᵢ, rᵢ ≤ 10⁸. No two points coincide.

## Output

The number of best pairs, then the pairs, one per line, as the numbers
of their points in the input order. The pairs and the two numbers of a
pair may come in any order. The original output guarantee is at most 10⁵ pairs. The geometric proof below gives the stronger bound of zero or one for these distinct points.

## Checking

A checker compares the number of pairs and the set of pairs, with the
two numbers of each pair in any order.

## Examples

### Example 1

Input:

```
4
1 5
-3 -3
3 9
0 3
```

Output:

```
1
3 2
```

### Example 2

Input:

```
4
0 0
2 2
5 5
6 7
```

Output:

```
0
```

## Solution

Multiply the condition by 2: p(v, u) ≥ p(v, u, w) means
p(v, u) ≥ p(v, w) + p(w, u). The triangle inequality says the opposite,
so equality must hold, and that happens exactly when w lies on the
segment vu (for w = v or w = u it holds trivially). So v and u are a
best pair exactly when every point lies on the segment between them.

If the points are not all on one line, there is no best pair. If they
are, the only candidates are the two extreme points of the line, and
they do work: every other point lies between them. Two points are always
collinear, so n = 2 gives the single pair 1 2.

Collinearity is checked exactly with the cross product
(p₂ − p₁) × (pᵢ − p₁) = 0, whose terms reach 4·10¹⁶ and fit 64-bit
integers. The extremes are the smallest and the largest point in the
order by s and then by r. Everything takes O(n), except Python's sort: O(n log n).

In the own examples, the first four points satisfy y=2x+3. Their endpoint IDs are 2 and 3; the shown reversed order 3 2 is valid. In the second input the first three points lie on y=x, but(6,7) does not, so no pair works.

## Optimized solutions

`2067_geometry_optimized.py`. Keep the geometric condition that a best pair exists only when all distinct points are collinear. Use the first two promised distinct points as anchors, stream the rest and test exact integer cross-products. Track lexicographic minimum/maximum point IDs during that scan instead of storing coordinate arrays and sorting all points. In a collinear set those extremes are the unique best pair. Stop on the first noncollinear witness. Time O(n), auxiliary space O(B) for 4096-byte chunks and bounded coordinate tokens; point and pair order flexibility is preserved.

Compared with `2067_geometry.py`: time 0.421 s → 0.203 s; memory 62 116 KB → 6 124 KB.

C++ and Go use the first two points to fix the line and process the remaining points as they are read. A nonzero cross product immediately rules out a best pair. Otherwise keep the indices with minimum and maximum x, or minimum and maximum y for a vertical line. This keeps O(n) time and uses O(1) extra space.

Only the listed Java base [2067_geometry.java](2067_geometry.java) directly closes its fast role, with saved time/memory ranks 3/45 and 3/45. The simple CPython source is retained for teaching: seven EXACT CPython 3.12 rivals select third #11152177 (0.359 s/57156 KB), limits 0.41285 s/65729.40 KB; its 0.421 s misses time. The distinct PyPy streaming source passes its own FIVE EXACT PyPy 3.10 comparison, third #10919719 (0.968 s/16652 KB), limits 1.11320 s/19149.80 KB; its 0.203 s/6124 KB passes both. The simple Rust source also stays for teaching: TWO EXACT Rust 1.75 rivals select SECOND #10820624 (0.25 s/5316 KB), limits 0.2875 s/6113.40 KB, so simple 0.046 s/10484 KB fails memory despite time rank 1/3. Rust parsing 0.031 s/60 KB passes time alone under that same reference. Suitable bases are reused without duplicate files; these conclusions come from saved snapshots, not new judge measurements.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`2067_parsing_optimized.rs`. NativeOutput provides only unsigned numeric formatting for the positive one-based endpoint IDs. The pair count is fixed text 1 or 0, with native writes; no signed output writer exists or is needed. Signed coordinates belong to NativeNumbers input parsing: negative accumulation supports the signed minimum, optional signs and EOF, scanning a complete digit run inside each checked 4096-byte block and committing the cursor at token/block boundaries. The geometric decision and its lazy point stream are unchanged; the 256-byte output buffer only holds at most 16 bytes for a valid answer, since IDs<=200000 have at most six digits. Distinguish this signed INPUT conversion from unsigned OUTPUT formatting; meaningful simple versions and their own receipts remain.

Accepted #11329221 (Rust 1.75 x64): **0.031 s / 60 KB**. Archived comparison: `2067_geometry.rs` (Rust 1.75 x64) — 0.046 s / 10484 KB (#11325667).

## Language notes

The 18 November 2026 comparison is historical, without ID/date cutoff. Current admission follows the shared [rating criteria](../../RATING_CRITERIA.md): top ten OR top 15% for all required metrics in all families; below 1024 KB compare time alone. For 1–10 exact-compiler rivals, replace ranks with the selected reference min(3,count),15% allowance and at least one displayed time tick; take the larger time limit, not their sum. No separate first-place target or 30%-improvement route applies. Teaching algorithms and paired source-bound measurements are retained.

FOREIGN submissions faster than 0.015 s are excluded BEFORE counting/selecting compiler cohorts or comparing memory; they are not raised to 0.015 s. Only OUR time is floored at 0.015 s. Prefer current compilers; if there are no rivals, record fallback to all versions of the same language. Here Go has ZERO current rivals and falls back to ONE Go 1.3 receipt: ordinary ranks apply, not an exact-Go 1.14 relative comparison. Its base 8768 KB passes time 1/2 and memory 2/2 under top ten; optimized 900 KB passes time 1/2 alone. C++ streaming 96 KB passes time 1/52; its 0.296 s teaching base fails. Rust/Python use the mandatory exact-version comparisons above, not ordinary small-denominator top-ten ranks.

`2067_geometry_optimized.py`: time place 1/13, memory place 3/13 in this comparable sample.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2067_geometry.cpp](2067_geometry.cpp) | G++ 13.2 x64 | geometry | O(n) | AC | 0.296 s | 2864 KB | 11325661 |
| [2067_geometry.go](2067_geometry.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.281 s | 8768 KB | 11294402 |
| [2067_geometry.java](2067_geometry.java) | Java 1.8 | geometry | O(n) | AC | 0.125 s | 3720 KB | 11325646 |
| [2067_geometry.py](2067_geometry.py) | Python 3.12 x64 | geometry | O(n log n) | AC | 0.421 s | 62116 KB | 11325664 |
| [2067_geometry.rs](2067_geometry.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.046 s | 10484 KB | 11325667 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2067_geometry_optimized.cpp](2067_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(n) | AC | 0.015 s | 96 KB | 11310454 |
| [2067_geometry_optimized.go](2067_geometry_optimized.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.031 s | 900 KB | 11310455 |
| [2067_geometry_optimized.py](2067_geometry_optimized.py) | PyPy 3.10 x64 | geometry | O(n) time; O(B) space | AC | 0.203 s | 6124 KB | 11325495 |
| [2067_parsing_optimized.rs](2067_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(n) | AC | 0.031 s | 60 KB | 11329221 |
