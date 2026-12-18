# 1776. Anniversary Firework

[Timus 1776](https://acm.timus.ru/problem.aspx?space=1&num=1776) · difficulty 465 · dp

Original problem by Alex Samsonov, from the XV Open USU Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

n rockets stand in a row. The first volley launches the two end
rockets. Before each next volley, in every non-empty stretch of
rockets between two launched neighbours one rocket is chosen uniformly
at random, and all chosen rockets fly in that volley. Volleys are ten
seconds apart, and the show ends with the volley that launches the last
rocket. Find the expected length of the show in seconds.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

n (3 ≤ n ≤ 400).

## Output

The expected length with an absolute or relative error of at most
10⁻⁶.

## Checking

The repository float:1e-6 comparator requires exactly one finite numeric token x. Against expected y it accepts |x−y|≤10⁻⁶·max(1,|y|), implementing the absolute-or-relative allowance. Whitespace and equivalent decimal/exponent spellings are accepted; NaN, infinities, missing/extra tokens and excessive error fail. Schedules or random simulations are not output.

## Examples

### Example 1

Input:

```
12
```

Output:

```
56.41093474427
```

## Solution

After the first volley at time zero, m=n−2 inner rockets remain. Let Hᵢ be the number of additional volleys for i rockets, and pⱼ(i)=Pr(Hᵢ≤j). Empty intervals finish immediately: pⱼ(0)=1, while p₀(i)=0 for i>0. A nonempty interval launches one uniformly chosen rocket, leaving independent sizes l and i−1−l. Thus pⱼ(i)=Σₗ₌₀ⁱ⁻¹ pⱼ₋₁(l)·pⱼ₋₁(i−1−l)/i. For i≤j the probability is exactly1, since every nonempty round launches at least one rocket.

The elapsed seconds are10·E[Hₘ]=10·Σⱼ₌₀ᵐ⁻¹(1−pⱼ(m)); the initial volley adds no delay. Base code stores two probability rows and stops after a computed tail falls below10⁻¹⁵. If it executes R≤m rounds, time is O(R·m²), with O(m³) worst case and O(m) live DP space. Copying rows and Python’s temporary slices add linear live space, not a full probability table. A few dozen rounds are observed for these limits, not an asymptotic guarantee.

In exact arithmetic tails are nonincreasing and vanish by m: omitting the remaining terms after tail δ contributes at most10·m·δ, below3.98·10⁻¹² at the cutoff. Floating accumulation has its own rounding; all398 legal n are separately checked against integer permutation-count probability bounds. This does not assume that an asymptotic random-tree height alone proves accuracy. The own example n=12 has ten inner rockets, exact expected duration31985/567 seconds, printed56.41093474427.

## Optimized solutions

Go/Rust compact keep two fixed399-entry rows and evaluate every round1..m, summing the finite tails0..m−1. For each size i, terms l and i−1−l are equal: sum2·p(l)·p(i−1−l) for l<i/2 and add p(i/2)² when i is odd. Size≤round is set exactly1; row zero stays1. Swapping row roles after each round preserves the recurrence without allocating new rows. Time O(m³), live DP O(m); this storage/constant-factor alternative can execute more rounds than an early-stop base, so the name is not a universal speed claim.

Go uses32-byte raw input,64-byte output and two global arrays; Rust uses C getchar/putchar with C main and two stack arrays (6384bytes of probabilities). Seconds≤10m≤3980; scaling by10⁹ gives at most3.98·10¹², safely within int64/u64 and below2⁵³. Integer formatting rounds to nine fractional digits (≤0.5·10⁻⁹ formatting error). At most four integer digits, point, nine decimals and newline fit15bytes;20-digit scratch and Go64output are ample. Rust returns through C main so C stdout is flushed.

Accepted pairs remain Go compact0.015s/308KB versus base0.031s/1228KB; Rust compact0.046s/52KB versus base0.015s/240KB. Rust’s measured time increased while memory fell. All base sources remain; C++/Java/Python reuse qualifying bases without identical duplicates.

## Language notes

C++ assigns the previous vector and reuses capacity; Go appends a fresh copy, Java clones and Rust clones each base round. Python aliases the old row, builds a new row and takes two temporary slices per convolution; peak live storage stays O(m). Python reads a full input line and base Rust the whole String, adding O(I) physical input bytes. All other input/runtime buffers have bounded size here. Eleven-decimal base output contributes at most0.5·10⁻¹¹ formatting error.

Shared [criteria](../../RATING_CRITERIA.md): top10 OR top15%, time alone below1024KB;1–10 exact-compiler foreign results replace rank with a sparse reference and the larger relative/one-tick time allowance. Exclude foreign times below0.015s. C++44rivals:192KB base passes TIME alone1/45; memory2/45 is not required. Java12rivals:1932KB base passes time5/13 and memory4/13. CPython has no exact peer but eight current PyPy results, so ordinary family ranking applies:1296KB base passes BOTH time5/9 and memory4/9; its old star is removed. Do not treat those eight as exact CPython sparse peers.

Go/Rust have no foreign result after language fallback. Individual qualitative reviews compare unchanged compact Go, base Rust and compact Rust with exact Accepted C++; their recurrences, bounded work/storage and formatting are verified without inventing numeric places. Earlier base-Rust and compact-Go model-assisted provenance is preserved; compact-Rust is a new individual review. Their old compact stars are removed on this qualitative evidence. The probability checks cover all398legal inputs, with exact small permutation enumeration and rigorous integer-count tails; native full fixture checks are reported separately.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1776_dp.cpp](1776_dp.cpp) | G++ 13.2 x64 | dp | O(R*m^2), worst O(m^3) | AC | 0.015 s | 192 KB | 11328299 |
| [1776_dp.go](1776_dp.go) | Go 1.14 x64 | dp | O(R*m^2), worst O(m^3) | AC | 0.031 s | 1228 KB | 11289721 |
| [1776_dp.java](1776_dp.java) | Java 1.8 | dp | O(R*m^2), worst O(m^3) | AC | 0.14 s | 1932 KB | 11328301 |
| [1776_dp.py](1776_dp.py) | Python 3.12 x64 | dp | O(R*m^2), worst O(m^3) | AC | 0.265 s | 1296 KB | 11328302 |
| [1776_dp.rs](1776_dp.rs) | Rust 1.75 x64 | dp | O(R*m^2), worst O(m^3) | AC | 0.015 s | 240 KB | 11289726 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1776_dp_optimized.go](1776_dp_optimized.go) | Go 1.14 x64 | dp | O(m³) | AC | 0.015 s | 308 KB | 11315269 |
| [1776_dp_optimized.rs](1776_dp_optimized.rs) | Rust 1.75 x64 | dp | O(m³) | AC | 0.046 s | 52 KB | 11315900 |
