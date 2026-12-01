# 1777. Anindilyakwa

[Timus 1777](https://acm.timus.ru/problem.aspx?space=1&num=1777) · difficulty 128 · simulation

Original problem by Ivan Burmistrov, from the XV Open USU Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Three piles of stones of different sizes lie in a field. Each person in
turn finds two piles whose sizes differ least and brings a new pile of
exactly that difference; all piles stay. The questions stop with the
person who finds two piles of equal size. How many people are asked?

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The three different sizes x₁, x₂, x₃ (1 ≤ xᵢ ≤ 10¹⁸).

## Output

The number of people asked.

## Checking

Exact token comparison: output one canonical positive integer, the number of people including the final equality finder. Whitespace is ignored; leading zeroes, signs, fractions, wrong values and extra/missing tokens fail when they differ from the expected token. No numerical tolerance applies.

## Examples

### Example 1

Input:

```
21 8 13
```

Output:

```
6
```

## Solution

Retain all piles, sort them and take the smallest adjacent difference. A closest pair is adjacent in sorted order. Count the person before testing for gap zero; otherwise append that positive gap. This also counts the extra person after a newly added pile duplicates an existing size.

There is a worst-case bound, independent of random experiments. Let gⱼ be the minimum gap for person j. Old piles remain, so gaps do not increase. If positive consecutive gaps gⱼ and gⱼ₊₁ are appended, the later set contains both piles; hence gⱼ₊₂≤|gⱼ−gⱼ₊₁|. If gⱼ₊₁≤gⱼ/2, monotonicity gives gⱼ₊₂≤gⱼ/2; otherwise their difference is smaller than gⱼ/2. Thus the minimum gap at least halves every two further turns until termination. For A=max(xᵢ)≤10¹⁸, g₁≤A−1<2⁶⁰, so the zero-gap turn arrives by person121. This is a conservative proven upper bound; the observed85-person Fibonacci fixture is not claimed to be the exact global maximum.

For s people, at most s+2≤123 piles are retained. Repeated sorts/scans cost O(s² log s) time and O(s) auxiliary pile/sort storage; equivalently s=O(log A). C++/Go/Java/Rust bases sort each round; Python also builds an O(s) temporary slice for adjacent pairs. Base Rust retains the physical input String and Python reads a whole line: add O(I) input space where relevant. All pile values and differences stay within10¹⁸ and fit signed64.

Our own example21,8,13 yields minimum gaps5,3,2,1,1,0. Five new piles are added and the sixth person detects equality. Independent all-pairs simulation checks counts and the two-turn inequality, including the85-person fixture and input permutations; full stored-source tests are separate from historical judge timings.

## Optimized solutions

[1777_simulation_optimized.cpp](1777_simulation_optimized.cpp) keeps only the two smallest piles a≤b and current minimum g. Since g≤b−a<b, inserting g changes no neighbour pair outside a/b and leaves all other piles irrelevant to future minimum updates. The next minimum is min(g,|g−a|,b−g); keep the two smallest of a,b,g. Each turn is O(1), total O(s)=O(log A) time and O(1) auxiliary state. When g=a, the next gap is zero and the final equality finder is counted.

Java keeps the same state but simplifies the formula: if g<a, b−g≥a−g, so next=min(g,a−g); otherwise g−a≤g, so next=min(g−a,b−g). Its integer parser avoids Scanner and its fixed1024-byte output/10-digit scratch comfortably fit the at-most121 answer. No fixed count of turns is assumed.

Rust compact keeps a sorted dynamic vector, scans adjacent gaps and uses binary_search to insert at the correct position. If g already exists, it counts the following equality finder and returns without physically appending the duplicate. Scans/shifts give O(s²) time, O(s) storage, with s≤121 now proved rather than assumed from the85-person observation. C getchar/putchar and normal return through C main avoid a decoded input String/formatted output String;20-digit output scratch is sufficient.

Paired Accepted observations remain: C++ compact0.015s/100KB versus base0.015s/192KB, memory47.92%lower; Java exact#11327759 is0.109s/404KB versus base0.14s/1704KB. Previous optimized#11304426 at0.14s/440KB is a separate historical pair. Rust compact0.031s/76KB versus base0.046s/252KB. Measured reductions are not a separate30%admission rule, a first-place target or a portable speed guarantee. All simple sources remain.

## Language notes

Use the shared [criteria](../../RATING_CRITERIA.md): top10 OR top15% for every family; time alone below1024KB. With1–10 exact-compiler foreign results use a sparse reference instead of rank, with the larger relative/one-tick time allowance. Exclude foreign times below0.015s, do not clamp them upward. Earlier18November snapshots are historical observations; neither a separate first-place target nor30%improvement admission applies.

Current cache: C++79peers, both base192KB and compact100KB pass time1/80 alone. Go has three exact peers, third#9176121(0.031s/992KB), limits0.046s/1140.80KB: base0.031s/1124KB passes BOTH; the time limit comes from a full displayed tick. Java76peers: base time38/77 memory37/77 fails, compact404KB time8/77 passes alone; no separate first-place asterisk remains. CPython has14exact peers, ordinary family comparison among22Python/PyPy: base436KB time9/23 passes alone.

Rust has no current-compiler rival, so use the documented same-language fallback: TWO Rust1.25 foreign results. Base252KB and compact76KB each pass TIME alone at3/3 under top10. Thus compact Rust admission has numeric fallback evidence; it does not depend on an empty sample, a measured30%reduction or a peerless manual review. Its dynamic storage and proven step bound preserve correctness independently of that rating. Tables retain all real Accepted IDs and their paired time/memory values.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1777_simulation.cpp](1777_simulation.cpp) | G++ 13.2 x64 | simulation | O(s^2 log s) for s steps | AC | 0.015 s | 192 KB | 11304057 |
| [1777_simulation.go](1777_simulation.go) | Go 1.14 x64 | simulation | O(s^2 log s) for s steps | AC | 0.031 s | 1124 KB | 11289732 |
| [1777_simulation.java](1777_simulation.java) | Java 1.8 | simulation | O(s^2 log s) for s steps | AC | 0.140 s | 1704 KB | 11304058 |
| [1777_simulation.py](1777_simulation.py) | Python 3.12 x64 | simulation | O(s^2 log s) for s steps | AC | 0.093 s | 436 KB | 11289733 |
| [1777_simulation.rs](1777_simulation.rs) | Rust 1.75 x64 | simulation | O(s^2 log s) for s steps | AC | 0.046 s | 252 KB | 11304059 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1777_simulation_optimized.cpp](1777_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(s) for s steps | AC | 0.015 s | 100 KB | 11304425 |
| [1777_simulation_optimized.java](1777_simulation_optimized.java) | Java 1.8 | simulation | O(s) for s simulation steps; O(1) auxiliary state | AC | 0.109 s | 404 KB | 11327759 |
| [1777_simulation_optimized.rs](1777_simulation_optimized.rs) | Rust 1.75 x64 | simulation | O(s²) for s steps | AC | 0.031 s | 76 KB | 11324872 |
