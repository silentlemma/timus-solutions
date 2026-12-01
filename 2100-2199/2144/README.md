# 2144. Ordering sealed boxes into one sorted row

[Timus 2144](https://acm.timus.ru/problem.aspx?space=1&num=2144) · difficulty 221 · sorting

Original problem by Ivan Smirnov, from the Ural Team Programming Contest 2019.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are n boxes, each holding a fixed row of figure sizes that cannot
be rearranged or reversed. Decide whether the boxes can be put in some
order so that all sizes together form a non-decreasing row. The limits
are 0.5 seconds and 256 MB.

## Input

The first line contains integer n,1≤n≤100. Each of the next n lines contains integer kᵢ,1≤kᵢ≤100, then exactly kᵢ integer sizes 1≤aᵢⱼ≤10000 in their fixed internal order. Boxes cannot be opened, reordered internally or reversed.

## Output

YES or NO.

## Checking

Local exact judging compares COMPLETE output strings after rstrip(). Only trailing whitespace at the end of the whole output is ignored. Leading/internal spaces, case, extra tokens or punctuation remain significant. Print YES or NO; no numeric or floating tolerance.

## Examples

### Example 1

Input:

```
3
2 4 5
1 2
2 5 8
```

Output:

```
YES
```

### Example 2

Input:

```
2
2 2 6
2 4 5
```

Output:

```
NO
```

## Solution

Every box must be non-decreasing internally. Only then may it be replaced by its endpoints (f,l). Adjacent boxes require l≤next f. In any valid order, first values are non-decreasing because f≤l≤next f. For equal first f, every box except possibly the last must have l=f. Sorting by BOTH (f,l) therefore puts constant boxes first and yields a valid order whenever any exists; checking neighbors is necessary and sufficient. Equality is allowed.

Own example 1 has intervals(4,5),(2,2),(5,8); order(2,2),(4,5),(5,8) fits, including equal boundary 5. Example 2 has nested(2,6),(4,5), so neither order works. One internally decreasing box makes the entire answer NO, regardless of its endpoints.

Let M=Σkᵢ,K=max kᵢ,I=input bytes,W=longest input line. Seven comparison-sort implementations take O(I+M+n*log(n+1)) complete worst-case time. Optimized Java instead calls Java 8 Arrays.sort(int[]) on packed primitive keys; its dual-pivot recursion has no heap/depth fallback in the pinned JDK. We state the CONSERVATIVE worst bound O(I+M+n²), not a claim that these n≤100 fixtures attain quadratic behavior. The basic Java long[][] uses the OBJECT/comparator sort, not the primitive-key overload. All table variables are defined here.

Native C++/Go/Java basic sources stream each box and retain only O(n) endpoints/order arrays, including sorting scratch. Simple Python retains full input tokens, one box list plus slices and n pairs:O(I+n+K) peak in the fixed-width integer domain. Basic Rust retains its full String, a temporary Vec of K sizes and n pairs/stable-sort scratch:O(I+n+K). Optimized Python retains a split CURRENT LINE and generator frame until tokens is deleted, plus n packed keys/sort scratch:O(W+n), not input-independent O(n); canonical kᵢ≤100 bounds W. Optimized Java and C-stdio Rust store O(n) keys/pairs plus bounded token/parser storage; sort stack/scratch is included. Five simple versions/comments and all eight Accepted source bytes are preserved.

## Optimized solutions

Only optimized Java and Python pack endpoints:with 14-bit fields, key=(f<<14)|l;1..10000<16384, so numeric order equals lexicographic(f,l), and key≤163850000 fits signed 32 bits. Java StreamTokenizer converts these bounded integers exactly before int arithmetic. Both reject an internal inversion immediately. Python reads line by line rather than retaining the whole input, but keeps the active split line as counted above. Rust optimized stores ordinary endpoint PAIRS, sets okay=false on inversion, continues consuming input, sorts pairs with sort_unstable, then checks neighbors. It neither packs keys nor returns immediately on that inversion. Its C getchar/putchar wrapper and no_main entry preserve the simple algorithm; negative parser support is unused on legal positive fields.

- `2144_sorting_optimized.java`: 0.109 s / 2064 KB; base `2144_sorting.java`: 0.187 s / 6916 KB; relative change: time -41.7%, memory -70.2%.
- `2144_sorting_optimized.py`: 0.078 s / 420 KB; base `2144_sorting.py`: 0.093 s / 1040 KB; relative change: time -16.1%, memory -59.6%.

`2144_sorting_optimized.rs`. Read each box in one pass, checking consecutive sizes while keeping only its first and last values. Sort the n endpoint pairs with an unstable in-place lexicographic sort and check neighboring boxes. Unlike the basic source, do not allocate a separate vector of every size in a box or retain the decoded input. The ordering proof is unchanged. Time O(Σk+n log n), storage O(n). The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

Compared with `2144_sorting.rs`: time 0.015 s → 0.015 s; memory 320 KB → 76 KB.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md):ordinary top 10 OR top 15% across all families, ties sharing ranks and percentages rounded up. For EXACT-compiler 1–10 foreign submissions, reference 1/2/3 plus 15% and at least one displayed tick REPLACES ranks. OUR memory<1024 KB waives memory, otherwise BOTH metrics apply. Exclude our author and foreign times below 0.015 s BEFORE cohort selection; floor only our faster times. No separate first-place,30%-improvement,ID/date or peerless-admission rule. November 18 is dated evidence; paired measurements above are observations, not an alternative rule.

Current C++ basic 168 KB passes time 1/101. Go basic 1328 KB requires BOTH:EXACT 1.14 has FIVE rivals, THIRD#10229980 at 0.078 s/1676 KB gives limits 0.093 s/1927.40 KB; our 0.031 s/1328 KB passes. Java basic time 10/16 passes top 10 but memory 14/16 fails; optimized 2064 KB passes BOTH time 1/16 and memory 5/16. Python basic 1040 KB has time 55/105 and memory 70/105 and fails BOTH; optimized 420 KB uses time only,7/105 passes. These simple non-qualifying versions remain for teaching.

Rust has NO current 1.75 rivals, but THREE older 1.45/1.58 rivals survive the foreign 0.015 s filter. Explicit all-version language fallback therefore uses ORDINARY ranks, NOT the exact-compiler sparse override or a qualitative exception:basic 320 KB and optimized 76 KB both pass time 1/4, with memory waived. This is numerical coverage, not admission by memory improvement. C++/Go/Rust basics already cover their fast sets without duplicate files; Java/Python have distinct qualifying optimized sources. Every table ID/compiler/paired time and memory remains unchanged; no marker changes.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2144_sorting.cpp](2144_sorting.cpp) | G++ 13.2 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.015 s | 168 KB | 11309245 |
| [2144_sorting.go](2144_sorting.go) | Go 1.14 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.031 s | 1328 KB | 11294957 |
| [2144_sorting.java](2144_sorting.java) | Java 1.8 | sorting | O(I+M+n*log(n+1)) | AC | 0.187 s | 6916 KB | 11309246 |
| [2144_sorting.py](2144_sorting.py) | Python 3.12 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.093 s | 1040 KB | 11309247 |
| [2144_sorting.rs](2144_sorting.rs) | Rust 1.75 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.015 s | 320 KB | 11309248 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2144_sorting_optimized.java](2144_sorting_optimized.java) | Java 1.8 | sorting | O(I+M+n²) | AC | 0.109 s | 2064 KB | 11308445 |
| [2144_sorting_optimized.py](2144_sorting_optimized.py) | Python 3.12 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.078 s | 420 KB | 11308442 |
| [2144_sorting_optimized.rs](2144_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.015 s | 76 KB | 11325121 |
