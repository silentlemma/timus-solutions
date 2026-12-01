# 2183. Flipping the signs of one segment to raise the minimum

[Timus 2183](https://acm.timus.ru/problem.aspx?space=1&num=2183) · difficulty 687 · binary_search, dp

Original problem by Artyom Abaturov, from the Ural Team Programming Contest 2024.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Change the signs of all numbers in exactly one non-empty segment of an
array so that its minimum becomes as large as possible, and print that
minimum. The array has a negative number. The limits are 1 second and
256 MB.

## Input

Two lines: integer n, 1≤n≤100000, then n integers −10⁹≤aᵢ≤10⁹. At least one element is strictly negative. Exactly ONE non-empty contiguous segment must be flipped; zero operations and disjoint flips are not allowed.

## Output

The largest possible minimum.

## Checking

The manifest uses exact judging. run_tests.py compares complete output strings after rstrip() on both: trailing whitespace is ignored, but leading whitespace, leading zeroes, plus signs, decimal notation and extra tokens are not normalized. Print the unique optimal minimum as one decimal integer.

## Examples

### Example 1

Input:

```
3
-1 4 -3
```

Output:

```
-1
```

### Example 2

Input:

```
3
2 -6 -9
```

Output:

```
2
```

## Solution

Ask whether a minimum of at least x is possible. Every number below x
must be flipped, so the segment has to cover all of them, and every
number inside the segment must become at least x, that is, be at most
−x. A longer segment only adds conditions, so it is enough to test the
shortest one, from the first to the last number below x. If no number
is below x, a single number at most −x still has to be flipped, which
holds whenever the smallest number is at most −x.

Define V=10⁹ and C=2V+1=2000000001, the number of candidate integer thresholds in [−V,V]. Upper-midpoint binary search needs at most31 feasibility checks. Complete time O(I+n log C), where I is input bytes, and auxiliary space O(n) for the retained array in C++/Go/Java; Rust additionally retains a full input String, O(I+n). The single output integer has bounded length. Values, negation and DP minima remain in [−V,V]; native32-bit DP is safe, while binary-search implementations use64-bit arithmetic. No search over unbounded numeric precision is claimed.

The own first example −1,4,−3 has optimum−1: flip only the final−3, leaving−1,4,3. Covering both negatives would also flip4 and create−4. The second example2,−6,−9 flips the two negatives, producing2,6,9 and optimum2; the untouched2 bounds it.

## Language notes

All families follow the shared [rating criteria](../../RATING_CRITERIA.md): ordinary top10 OR top15%, shared ties and percentages rounded up. Exact-compiler1–10 eligible foreign submissions REPLACE ranks with reference first/second/third,15% slack and at least one displayed time tick. Our memory<1024 KB is waived; otherwise BOTH metrics apply. Exclude our author and foreign times<0.015 s before cohort selection; floor only our faster times. No first-place,30%-gain or missing-peer admission shortcut.

C++ optimizedDP96 KB passes time1/55; basic binary964 KB and plainDP116 KB both fail time46/55 with memory waived. Java has TWO exact1.8 rivals, SECOND#10920939: limits0.12535 s/1812.40 KB. Basic binary0.14 s/1296 KB and DP0.14 s/416 KB fail time; optimized binary0.109 s/1208 KB passes BOTH, so its higher memory is acceptable. Python has ONE exactCPython3.12 rival#11243065: limits0.59225 s/13873.60 KB, admitting0.109 s/8144 KB in BOTH. Rust has TWO exact1.75 rivals, SECOND#10884266: limits0.078 s/8027.00 KB. Basic binary0.046 s/3660 KB passes BOTH, DP0.046 s/208 KB passes time only. Suitable basics need no duplicate.

Go has ZERO eligible foreign submissions across ALL compiler versions in the complete cached family: its numerical rating remains UNKNOWN, not a proven failure or first place. Selected unchanged GoDP Accepted#11317402 has an independent individual qualitative revalidation against unchanged C++ optimizedDP#11326641 for the complete current contract. The prior model-assisted batch review is preserved verbatim as historical evidence. Existing Go star is retained without claiming a numerical rank. The C++ plainDP and JavaDP stars denote known time failures; no marker is changed.

## Optimized solutions

For the streaming numeric DP let U be the minimum of the untouched prefix; E the best prefix minimum with a non-empty flipped segment ending at the current element; W the best prefix minimum with one flip used anywhere so far. Initially U=a₁,E=W=−a₁, enforcing a non-empty flip even for n=1. For next value v, E′=min(−v,max(E,U)), W′=max(E′,min(v,W)), U′=min(v,U). The choices respectively extend/start the segment and keep it active/end it before v. Max/min distribute on a totally ordered value domain, so retaining only each state optimum loses no feasible better result. Return W. C++/Go/Java/Rust implement this recurrence directly. Python keeps the ended-before-current state separately, updates it BEFORE the active state, and finally takes max(active,ended); this is equivalent, without flipping v twice.

All DP programs take full O(I+n) time. Streaming native DP uses O(1) state plus bounded input buffering; Python uses full read().split(), so its actual peak input/token storage is O(I+n), despite three numeric states. C++ plain DP calls scanf; optimized DP has a16384-byte fread parser and still prints with printf. Its declared Output helper is unused, so no output-buffer object is allocated. Go DP uses bufio.Reader, Java DP BufferedInputStream, Rust DP a locked BufRead parser preserving the sign across refill. These variants do not store the array.

Java binary-search base uses StreamTokenizer over BufferedReader/InputStreamReader, NOT Scanner. The optimized binary-search source replaces that token reader with GoalInput, an actual reusable4096-byte byte buffer, while retaining long[] and the same possible(x)/binary search. nextToken stores bounded integers in double nval, which is exact here since magnitudes≤10⁹<2⁵³. Both sources use System.out.println; neither uses Formatter, so no Formatter-removal gain is claimed. EOF without final newline is supported. Existing extra GoalInput helper methods are not the executed main path.

All11 Accepted source bytes, comments and five basic programs remain unchanged, including the shorter unbuffered C++ DP. Paired observations stay C++ optimized#11326641 0.015 s/96 KB versus plainDP#11317399 0.093 s/116 KB; Java optimized binary#11328647 0.109 s/1208 KB versus base#11321932 0.14 s/1296 KB. These are judge observations, not a portable runtime guarantee.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2183_binary_search.cpp](2183_binary_search.cpp) | G++ 13.2 x64 | binary_search | O(I+n log C) | AC | 0.093 s | 964 KB | 11321929 |
| [2183_binary_search.go](2183_binary_search.go) | Go 1.14 x64 | binary_search | O(I+n log C) | AC | 0.031 s | 3500 KB | 11322055 |
| [2183_binary_search.java](2183_binary_search.java) | Java 1.8 | binary_search | O(I+n log C) | AC | 0.14 s | 1296 KB | 11321932 |
| [2183_binary_search.rs](2183_binary_search.rs) | Rust 1.75 x64 | binary_search | O(I+n log C) | AC | 0.046 s | 3660 KB | 11321934 |
| [2183_dp.py](2183_dp.py) | Python 3.12 x64 | dp | O(I+n) | AC | 0.109 s | 8144 KB | 11321738 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2183_dp.cpp](2183_dp.cpp) \* | G++ 13.2 x64 | dp | O(I+n) | AC | 0.093 s | 116 KB | 11317399 |
| [2183_dp_optimized.cpp](2183_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(I+n) | AC | 0.015 s | 96 KB | 11326641 |
| [2183_dp.go](2183_dp.go) \* | Go 1.14 x64 | dp | O(I+n) | AC | 0.031 s | 1008 KB | 11317402 |
| [2183_dp.rs](2183_dp.rs) | Rust 1.75 x64 | dp | O(I+n) | AC | 0.046 s | 208 KB | 11317407 |
| [2183_dp.java](2183_dp.java) \* | Java 1.8 | dp | O(I+n) | AC | 0.14 s | 416 KB | 11317412 |
| [2183_binary_search_optimized.java](2183_binary_search_optimized.java) | Java 1.8 | binary_search | O(I+n log C) | AC | 0.109 s | 1208 KB | 11328647 |

\* Accepted. Plain C++ DP and Java DP fail the known time target. Go DP has an unknown numerical rating because there are no eligible foreign submissions; its source-bound qualitative review is separate, and the existing marker is retained.
