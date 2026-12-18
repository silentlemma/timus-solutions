# 2204. Choosing exam dates that block the fewest trips

[Timus 2204](https://acm.timus.ru/problem.aspx?space=1&num=2204) · difficulty 640 · dp, two_pointers

Original problem by Ivan Kogut, from the University-Academic Informatics Olympiad 2022.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Each of n exams can be taken on one of two day ranges, and the exams
come in order without overlapping. There are m disjoint trips, also in
order. A trip is lost if it shares a day with a chosen exam range.
Choose the ranges to keep as many trips as possible. The limits are
1 second and 256 MB.

## Input

First line: integers n,m,1≤n,m≤100000. Next n lines: flᵢ frᵢ slᵢ srᵢ, with1≤flᵢ≤frᵢ<slᵢ≤srᵢ≤10⁹ and srᵢ<flᵢ₊₁. Thus BOTH alternatives of every exam are globally ordered and disjoint, first before second. Next m lines: lⱼ rⱼ,1≤lⱼ≤rⱼ≤10⁹ and rⱼ<lⱼ₊₁. All intervals are INCLUSIVE; sharing even one endpoint day cancels a trip. Select exactly one whole alternative per exam. There is no need to sort input or decide whether selected exams can overlap: these guarantees already prevent that.

## Output

The largest number of trips kept.

## Checking

Manifest exact: run_tests.py compares complete output strings after rstrip() on both. Only trailing whitespace is ignored; leading whitespace, leading zeroes, plus signs, fractional notation and extra tokens are not normalized. Print the unique maximum number of kept trips as one integer.

## Examples

### Example 1

Input:

```
2 5
2 2 4 4
10 10 12 12
1 1
3 3
10 10
12 12
20 20
```

Output:

```
4
```

## Solution

Minimize the number of lost trips instead. The trips that meet a day
range form a contiguous block of the sorted trips, found with two
pointers that only move forward, since the ranges come in increasing
order.

The DP keeps, for each option of the current exam, the fewest trips
lost so far and the index of the last trip that this option blocks.
The only overlap between consecutive exams is a single long trip that
meets both chosen ranges: it can only be the last trip blocked by the
previous range and the first one blocked by the next. So when an option
blocks c trips, its cost is c plus the better of the two previous
costs, each reduced by one if its last blocked trip is this option's
first. A trip that reaches across three exams also covers the middle
one, so it is subtracted at each step and still counted once.

The sorted-input inequalities justify advancing the SAME two pointers across both alternatives of every exam, even though only one will be selected. Skip a trip only when its right endpoint<exam left; extend the overlap block while trip left≤exam right. These strict/non-strict comparisons preserve inclusive endpoint conflicts.

Two separated exam ranges can share at most one disjoint trip: it must be the last intersecting the earlier range and the first intersecting the later. If a trip reaches from an older chosen exam to the current one, it covers every intermediate chosen range, so the immediately previous exam cannot have an empty overlap block for that trip. Consequently two previous costs plus their last-trip identities are sufficient; an empty block safely resets the identity. All eight programs already keep only TWO previous choices, not a query-sized DP table. A shared previous trip implies at least one previous cancellation, so subtracting one is safe even for unsigned Rust costs. The answer stays in[0,m].

With I input bytes, complete time O(I+n+m), DP state O(1), endpoint storage O(n+m). Actual peak storage differs: C++ streams input into interval pairs, Java already uses four compact int endpoint arrays and a65536-byte reader; both O(n+m) plus fixed buffers. Basic Go retains ioutil.ReadAll and machine-int interval pairs; basic Rust retains all input bytes and four usize endpoint arrays; basic Python materializes all parsed integers plus trip-endpoint copies. These three require O(I+n+m) storage. The single answer has bounded length.

Own example: first exam is day2 or4, second day10 or12. Trips on1,3,20 are always free; either second choice cancels exactly one of the trips on10 and12. Thus four of five trips remain. The example tests inclusive endpoint conflicts and uses different data from the original statement.

## Optimized solutions

All versions use the SAME linear two-pointer algorithm and two-choice DP. The optimized versions change input retention and endpoint representation, not the number of DP states.

Go changes full ioutil.ReadAll and 64-bit int endpoint pairs on the accepted x64 build to buffered byte reading and pairs of uint32. Rust changes full input Vec<u8> and four usize arrays to a16384-byte reader and Vec<(u32,u32)>. All days≤10⁹ fit32 bits, and2n≤200000 fits index types. Both retain2n exam intervals and m trip intervals, O(n+m) compact storage plus bounded readers, not constant whole-program memory.

Python uses array("I") endpoints instead of full integer lists:4n exam fields and two m-length trip arrays. Its main reads integers from a LINE token iterator, not read().split() over the entire input. If W is the largest input line in bytes, peak O(n+m+W), including the current line/split-token list; canonical exam/trip lines contain only four/two bounded integers. An arbitrarily long reformatted line could make W=I, so this is not an input-independent constant buffer. The advance closure reads both OLD DP costs for both options; the second RHS completes before cost_b is assigned, then cost_a is committed. Pointer movement between alternatives is safe because endpoints are globally ordered.

Paired Accepted observations remain Python basic#11322486 0.562 s/62936 KB versus optimized#11318457 0.578 s/5308 KB; Rust basic#11322492 0.031 s/13984 KB versus optimized#11318466 0.046 s/2416 KB; Go basic#11322481 0.031 s/20324 KB versus optimized#11322475 0.078 s/3348 KB. These observed memory savings come with slower recorded times and do not imply a portable speedup. All five basic sources, comments and eight source files are preserved.

## Language notes

Shared [rating criteria](../../RATING_CRITERIA.md): ordinary top10 OR top15%, shared ties and rounded-up percentage cutoffs. EXACT-compiler1–10 eligible foreign submissions REPLACE ranks with reference first/second/third,15% slack and at least one displayed time tick. Our memory<1024 KB is waived; otherwise BOTH metrics apply. Exclude our author and foreign times<0.015 s before cohort selection; floor only our faster times. No first-place,30%-gain or missing-rival admission shortcut.

C++ basic2280 KB passes BOTH time3/44 and memory1/44. Java has TWO exact1.8 rivals, SECOND#11176948:limits0.89815 s/78558.80 KB admit basic0.125 s/2916 KB in BOTH. Python has ONE exactCPython3.12 rival#11205137:limits0.96945 s/42113.00 KB; basic0.562 s/62936 KB fails memory, optimized0.578 s/5308 KB passes BOTH. Rust has ONE exact1.75 rival#11146531:limits0.17940 s/4880.60 KB; basic0.031 s/13984 KB fails memory, optimized0.046 s/2416 KB passes BOTH.

Go has ZERO foreign submissions across all compiler versions in the complete cached family, so its numerical rating is UNKNOWN. The selected unchanged basic Go#11322481 has an independent individual qualitative revalidation against unchanged C++ basic#11322394 under the complete current contract. Its prior model-assisted batch review is preserved verbatim as historical evidence. The optimized Go star is retained as an unknown numerical rating, not a known failure or invented place. No duplicate source is needed to cover a family already closed by a suitable basic. Every Accepted ID/compiler/time/memory pair remains unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2204_dp_two_pointers.cpp](2204_dp_two_pointers.cpp) | G++ 13.2 x64 | dp, two_pointers | O(I+n+m) | AC | 0.109 s | 2280 KB | 11322394 |
| [2204_dp_two_pointers.go](2204_dp_two_pointers.go) | Go 1.14 x64 | dp, two_pointers | O(I+n+m) | AC | 0.031 s | 20324 KB | 11322481 |
| [2204_dp_two_pointers.java](2204_dp_two_pointers.java) | Java 1.8 | dp, two_pointers | O(I+n+m) | AC | 0.125 s | 2916 KB | 11322461 |
| [2204_dp_two_pointers.py](2204_dp_two_pointers.py) | Python 3.12 x64 | dp, two_pointers | O(I+n+m) | AC | 0.562 s | 62936 KB | 11322486 |
| [2204_dp_two_pointers.rs](2204_dp_two_pointers.rs) | Rust 1.75 x64 | dp, two_pointers | O(I+n+m) | AC | 0.031 s | 13984 KB | 11322492 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2204_dp_two_pointers_optimized.py](2204_dp_two_pointers_optimized.py) | Python 3.12 x64 | dp, two_pointers | O(I+n+m) | AC | 0.578 s | 5308 KB | 11318457 |
| [2204_dp_two_pointers_optimized.rs](2204_dp_two_pointers_optimized.rs) | Rust 1.75 x64 | dp, two_pointers | O(I+n+m) | AC | 0.046 s | 2416 KB | 11318466 |
| [2204_dp_two_pointers_optimized.go](2204_dp_two_pointers_optimized.go) \* | Go 1.14 x64 | dp, two_pointers | O(I+n+m) | AC | 0.078 s | 3348 KB | 11322475 |

\* Optimized Go is Accepted, but has no numerical rating because there are no eligible foreign submissions in the complete language-family cache. The existing marker is retained; the separately reviewed basic Go closes the qualitative assessment.
