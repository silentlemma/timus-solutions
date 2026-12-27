# 1793. Tray 2

[Timus 1793](https://acm.timus.ru/problem.aspx?space=1&num=1793) · difficulty 403 · geometry

Original problem by Sofia Tekhazheva, from the Ural Regional Team Programming Contest 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A tray has an a × b bottom and vertical borders of height d. Two plates
are truncated cones of the same height h, each with a bottom radius and
a larger top radius. Can both plates stand with their whole bottoms on
the tray?

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

Exactly eight positive integers, each≤1000: first line a, b, d; next line r₁, R₁; next line r₂, R₂; last line common height h. For both plates rᵢ<Rᵢ. The bottom disks must lie flush against the tray bottom; the plates are upright.

## Output

"YES" if the plates can be placed, otherwise "NO".

## Checking

Exactly one uppercase token YES or NO. Exact token comparison ignores whitespace; lowercase, another spelling and extra/missing tokens fail. The program uses an exact integer decision, so there is no floating-point output tolerance. Tangency is allowed.

## Examples

### Example 1

Input:

```
32 36 15
3 8
7 12
10
```

Output:

```
YES
```

### Example 2

Input:

```
31 36 15
3 8
7 12
10
```

Output:

```
NO
```

## Solution

At height z the plate radius is r+(R−r)z/h. Only heights up to min(d, h) meet the tray walls, so the required side clearance is w=r+(R−r)min(d, h)/h. Its centre lies in [w, a−w]×[w, b−w], a nonempty rectangle exactly when both diameters fit. Because w≥r, this also keeps the bottom disk on the tray. Above the walls the plate may overhang.

The sum of the two cross-section radii increases with z and is largest at their common top, R₁+R₂. Therefore the centre distance must be at least R₁+R₂. Over the two allowed rectangles, the greatest horizontal separation is a−w₁−w₂ and the greatest vertical separation b−w₁−w₂; opposite corners attain both simultaneously. This proves necessity and sufficiency, not just a candidate placement. Inclusive comparisons allow touching walls or each other.

Scale by h: Wᵢ=rᵢh+(Rᵢ−rᵢ)min(d, h). Check 2 max(W₁, W₂)≤min(a, b)h, then (ah−W₁−W₂)²+(bh−W₁−W₂)²≥((R₁+R₂)h)². All inputs are integers, so neither division, roots nor epsilon are needed. Wᵢ≤Rᵢh≤10⁶ and scaled diameters≤2·10⁶. Even versions evaluating squared distances before rejecting a plate have |dx|, |dy|≤2·10⁶, sum of squares≤8·10¹²; the required squared distance≤4·10¹². Use signed 64-bit final products. The optimized C++ safely computes bounded linear terms in int before assigning long long for squares.

Eight input fields give O(1) geometric work/state. Python and both Rust implementations retain whole physical input, O(L) time/storage in input length L; incremental native parsers retain bounded storage while still reading O(L) bytes. In our own examples the wall radius sum is 20: centre differences 12, 16 give exact distance 20 and YES; narrowing the first tray side by one gives 11²+16²=377<400 and NO. Independent rational arithmetic enumerates all 16 pairs of allowed-rectangle corners rather than reusing the scaled-distance shortcut.

## Optimized solutions

All five teaching sources remain. Optimized C++ rejects individual-fit failures before the final products and uses scanf/puts. Go uses the same exact geometry with a 64-byte refill buffer, positive integer parsing, standard handles and EINTR/short-write handling. Neither retains the whole input, and the output is a short YES/NO line.

Optimized Java uses FastInput with a 1024-byte buffer. The main routine calls nextLong directly for all eight fields, without cached tokens or UTF-8 String construction on this path. Teaching Java remains for readability but misses the applicable fast criterion; optimized Java supplies qualifying coverage.

Readable Python and Rust already qualify. The distinct Rust C-entry implementation retains the whole input String/vector, directly invokes the solver and explicitly flushes stdout before returning to C. Its direct signed decimal accumulator follows the guaranteed token bounds. These changes concern entry, parsing and output overhead; they do not change the geometric algorithm or whole-input storage.

The paired receipts in the tables show equal recorded C++ time with less optimized memory. The optimized Go, Java and Rust receipts record lower time and memory than their corresponding bases. Judge noise remains relevant, so these observations do not isolate the effect of any single implementation change.

## Language notes

Shared [criteria](../../../docs/RATING_CRITERIA.md): top 10 OR top 15% for all families, time alone below 1024 KB, prescribed sparse reference for 1–10 exact peers and larger relative/one-tick time limit. Apply the shared [rating criteria](../../../docs/RATING_CRITERIA.md). Memory strictly below 1024 KB is exempt; otherwise both metrics apply. Exact-compiler small cohorts use their designated reference and tick-aware time limit. A qualifying basic implementation closes its language family without a duplicate.

Cached C++ has 26 peers, both time 1/27 pass. Java has 30: teaching base time 25/31 and memory 17/31 FAIL; optimized time 8/31 passes top 10 with 504 KB memory ignored. The older blanket claim that Java/Python/Rust bases all pass both ranking metrics was false. CPython has TWO exact peers (not all seven Python-family entries): second at 0.093 s /824 KB gives time cap 0.109 s; base 0.078 s /432 KB passes time alone. Rust has ONE exact peer at 0.031 s /456 KB, cap 0.046 s; base 0.046 s /216 KB and C-entry 0.031 s /172 KB both pass time alone. Do not replace these sparse tests with family ranks or duplicate files.

Go has no foreign result even after same-language fallback. The unchanged compact source is individually reviewed against exact Accepted compact C++ for wall-clearance geometry, corner maximization, exact tangency, signed arithmetic and bounded input/output. This qualitative admission supplies fast coverage without inventing a numeric place or failure. The previous model-assisted record is preserved verbatim; its obsolete star and unused footnote are removed on the new individual proof. All snapshots are cached, not live rankings.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1793_geometry.cpp](1793_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 368 KB | 11325581 |
| [1793_geometry.go](1793_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.031 s | 1076 KB | 11289865 |
| [1793_geometry.java](1793_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.156 s | 1592 KB | 11289867 |
| [1793_geometry.py](1793_geometry.py) | Python 3.12 x64 | geometry | O(1) geometric work; O(L) input time/storage | AC | 0.078 s | 432 KB | 11289866 |
| [1793_geometry.rs](1793_geometry.rs) | Rust 1.75 x64 | geometry | O(1) geometric work; O(L) input time/storage | AC | 0.046 s | 216 KB | 11325607 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1793_geometry_optimized.cpp](1793_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 104 KB | 11310893 |
| [1793_geometry_optimized.go](1793_geometry_optimized.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.015 s | 312 KB | 11311212 |
| [1793_geometry_optimized.java](1793_geometry_optimized.java) | Java 1.8 | geometry | O(1) | AC | 0.109 s | 504 KB | 11324814 |
| [1793_geometry_implementation_optimized.rs](1793_geometry_implementation_optimized.rs) | Rust 1.75 x64 | geometry, implementation | O(1) geometric work; O(L) input time/storage | AC | 0.031 s | 172 KB | 11328965 |
