# 2148. Bouncing a shot off a round tank between two equidistant players

[Timus 2148](https://acm.timus.ru/problem.aspx?space=1&num=2148) · difficulty 491 · geometry

Original problem by Kirill Meshcheryakov, from the Ural Team Programming Contest 2019.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

A round tank has centre C and radius r. Two players A and B stand
outside it at the same distance from C. Find a point of the tank's
border at which a shot from A bounces to B, with the angle of incidence
equal to the angle of reflection and no part of the path inside the
tank; a grazing shot along a tangent does not count. Print "No way" if
there is none. The limits are 0.5 seconds and 256 MB.

## Input

Three lines of integers:cx cy r; ax ay; bx by. Every coordinate has absolute value≤3000; the radius is POSITIVE,1≤r≤3000. Player positions A and B are DISTINCT and strictly outside the circle, with exactly equal distances to C. These guarantees are essential to the bisector formula and strict feasibility test.

## Output

Print No way if impossible; otherwise print two finite coordinates on one line. Fixed nine decimal places are NOT a requirement of the problem. The five basic programs, optimized C++ and optimized Python emit nine decimals; optimized Java uses ordinary Double-to-string conversion, which may use a different digit count or scientific notation. Every numeric format must meet the geometric tolerances below.

## Checking

Local checker.py compares No way as two case-sensitive tokens when the stored/reference verdict says impossible; this branch does NOT independently prove impossibility. For a point it requires two finite numeric tokens, absolute radial error≤10⁻⁶, absolute difference of incidence/reflection angles≤10⁻⁶ radians, strictly positive cosines to the outward normal, both rays on the exterior tangent side, and player directions on opposite sides of the normal. The exterior projection check has its stated 10⁻⁶ slack; a grazing tangent is rejected by the strict cosine check. Whitespace tokenization is more permissive than the original one-line layout. Reference verdicts need independent validation; no fixed decimal count is compared.

## Examples

### Example 1

Input:

```
4 6 2
1 0
7 0
```

Output:

```
4.000000 4.000000
```

### Example 2

Input:

```
0 0 2
-6 -2
-2 6
```

Output:

```
-1.788854 0.894427
```

## Solution

Since |A − C| = |B − C|, the picture is symmetric about the bisector of
the angle ACB, and the point on that bisector, P = C + r · w / |w| with
w = A + B − 2C, reflects A to B: the normal at P is the bisector
itself. The path A → P stays outside without grazing exactly when A is strictly
beyond the tangent line at P, that is, (A − C) · w > r · |w|; by
symmetry the same then holds for B. With equality the shot grazes the
tangent, and w = 0 means A and B are opposite each other, which makes
the left side 0.

If the condition fails there is no other point either: the border
points visible from A form an arc around A's direction, those visible
from B an arc around B's, and when the bisector point is not strictly
inside both arcs, their interiors do not overlap.

Use integer feasibility first. Equal centre distances give (A−C)·w=|w|²/2, so the strict condition is equivalently |w|²>4 r²; equality is tangency, and w=0 is the opposite-player case. With coordinate bounds, |w component|≤12000, |w|²≤288000000 and |(A−C)·w|≤144000000. Even its square is≤20736000000000000<2⁶³; all native integer tests are safe. Square roots occur only on the feasible branch.

The MIDPOINT OF CHORD AB is M=(A+B)/2. It lies on the angle bisector, but an infinite bisector has no such midpoint, and M is not the reflection point P. In a feasible instance |M−C|>r and P=C+r(M−C)/|M−C| lies strictly between C and M. The optimized Python comment is corrected to this statement and the exact dot identity; its executable AST is unchanged. The revised comment bytes still require a fresh exact-source Accepted.

Own example 1 has C=(4,6),r=2,A=(1,0),B=(7,0),w=(0,−12), so P=(4,4). Own example 2 uses A=(−6,−2),B=(−2,6),C=(0,0),r=2; its bisector gives the retained six-decimal valid answer(−1.788854,0.894427). Examples need not have the same decimal count as the programs.

Let I be input bytes. Complete time O(I+1), fixed-domain geometry O(1) words. Native streaming parsers use bounded storage on these seven bounded fields; optimized Java has a 4096-byte input buffer, C++ optimized a 64-byte output buffer. Full-input Python and Rust require O(I) peak input storage, not input-independent constant memory with arbitrary padding. All are O(1) on canonical bounded fields. Five simple implementations and all explanatory comments are preserved; only the one incorrect English comment changes.

## Optimized solutions

C++ optimized and Python optimized use the equivalent strict squared-length test before computing P. Optimized C++ rounds coordinates times 10⁹ to signed 64-bit and emits integer/fraction digits, avoiding floating printf. |coordinate|≤|C coordinate|+r≤6000, so scaled magnitude≤6·10¹²; its 64-byte output array is sufficient. Optimized Java retains the basic dot/squared feasibility algorithm but replaces Scanner with an actual 4096-byte refill parser and String.format(Locale.US,...) with ordinary numeric conversion. EOF after the last digit is supported.

Current Java basic remains a teaching source. Java optimized Accepted#11328635:0.109 s/504 KB; its archived historical comparison remains basic#11295013:0.14 s/1800 KB. The CURRENT simple table separately records basic#11329309:0.14 s/1812 KB. Python optimized historical#11324242 records 0.093 s/444 KB versus simple#11295012:0.093 s/524 KB. Its new comment-only bytes are awaiting a fresh Accepted; those historical measurements are not relabeled as a new receipt. C++ simple 0.031 s/144 KB and optimized 0.015 s/100 KB remain paired with their own table IDs. Go/Python/Rust readable basics already cover their fast sets without duplicate files.

## Language notes

The shared [rating criteria](../../RATING_CRITERIA.md):ordinary top 10 OR top 15% for all families, shared ties and rounded-up percentages. EXACT-compiler 1–10 foreign rivals REPLACE ranks with reference 1/2/3,15% slack and at least one displayed tick. OUR memory<1024 KB waives memory, otherwise BOTH metrics apply. Exclude our author and foreign times below 0.015 s BEFORE cohort selection; floor only our faster times. No separate first-place,30%-gain,ID/date or no-rival admission rule.

Java has SEVEN exact 1.8 rivals:THIRD#9138124 at 0.140 s/1168 KB yields limits 0.1610 s/1343.20 KB. Basic#11329309 at 0.14 s/1812 KB passes time but FAILS memory; optimized 504 KB passes time only. Thus the former statement that Java reused an admitted base is removed. Go has ONE exact 1.14 rival#10900137 at 0.031 s/1052 KB:limits 0.046 s/1209.80 KB admit our 0.031 s/1136 KB in BOTH. Rust has ONE exact 1.75 rival#11166864 at 0.046 s/512 KB:0.062 s time limit admits our 0.015 s/248 KB, memory waived.

C++ basic 144 KB uses time only but 40/56 fails; optimized 100 KB passes time 1/56. Python simple 524 KB already passes time 5/25, with memory waived despite its 15/25 memory rank. The former optimized Python also had time 5/25 at 444 KB, but its revised comment needs a fresh exact-source Accepted. The basic provides current Python coverage. No star changes or qualitative ledger updates are needed. Preserved C++ optimized evidence is the auditor's verified normalized-line-endings binding, and basic C++/Go/Python use existing verified accepted archives; these are not invented new byte-identical receipts.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2148_geometry.cpp](2148_geometry.cpp) | G++ 13.2 x64 | geometry | O(I+1) | AC | 0.031 s | 144 KB | 11295009 |
| [2148_geometry.go](2148_geometry.go) | Go 1.14 x64 | geometry | O(I+1) | AC | 0.031 s | 1136 KB | 11295011 |
| [2148_geometry.java](2148_geometry.java) | Java 1.8 | geometry | O(I+1) | AC | 0.14 s | 1812 KB | 11329309 |
| [2148_geometry.py](2148_geometry.py) | Python 3.12 x64 | geometry | O(I+1) | AC | 0.093 s | 524 KB | 11295012 |
| [2148_geometry.rs](2148_geometry.rs) | Rust 1.75 x64 | geometry | O(I+1) | AC | 0.015 s | 248 KB | 11329298 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2148_geometry_optimized.cpp](2148_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(I+1) | AC | 0.015 s | 100 KB | 11315372 |
| [2148_geometry_optimized.py](2148_geometry_optimized.py) | Python 3.12 x64 | geometry | O(I+1) | AC | 0.078 s | 492 KB | 11333501 |
| [2148_geometry_optimized.java](2148_geometry_optimized.java) | Java 1.8 | geometry | O(I+1) | AC | 0.109 s | 504 KB | 11328635 |

**Measurement provenance.** Every existing ID/time/memory pair is preserved. The optimized Python table row describes the historical Accepted before its comment-only correction and needs a fresh exact-source Accepted; its unchanged executable AST alone is not judge evidence for the new bytes. The other seven program files are unchanged. Current admission uses the shared [rating criteria](../../RATING_CRITERIA.md).
