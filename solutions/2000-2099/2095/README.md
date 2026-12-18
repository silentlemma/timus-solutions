# 2095. Count the days a repeated removal sieve keeps

[Timus 2095](https://acm.timus.ru/problem.aspx?space=1&num=2095) · difficulty 277 · math

Original problem by Dmitry Ivankov, from the Open Ural FU Personal Contest 2014.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

Days are numbered 1, 2, 3, … Every second day is a report; of the days
left, every third is a report; of those left, every fourth, and so on
forever. The days that are never removed are quiet. Count the quiet
days in [l; r]. The limits are 1 second and 64 MB.

## Input

l and r, 1 ≤ l ≤ r ≤ 10⁹.

## Output

The number of quiet days from l to r.

## Checking

The local manifest selects exact: run_tests.same applies rstrip() to the COMPLETE actual and expected output strings, then compares them exactly. It does not parse integer tokens. Trailing whitespace is ignored, but leading whitespace, a sign, extra leading zeros, internal whitespace or extra text are significant. Print the decimal count. Current Java comment-only bytes need a fresh exact-source Accepted; prior source-bound measurements remain historical evidence, not a new receipt.

## Examples

### Example 1

Input:

```
20 80
```

Output:

```
5
```

## Solution

Let f(n) be the number of quiet days among the first n. The removals
always take positions in the list of remaining days, so among the first
c remaining days step k removes exactly ⌊c / k⌋ of them, and the
remaining days among the first n stay a prefix of the list. Hence
f(n) is found by c ← c − ⌊c / k⌋ for k = 2, 3, … while c ≥ k; once c < k
no further step touches the prefix. The count c shrinks roughly like
n / k, so the loop stops after about 2√(n/π) steps, some 3.6·10⁴ for 10⁹. The
answer is f(r) − f(l − 1).

In the own example, the quiet days in 20..80 are 27,39,49,63,79, so the answer is 5. These are surviving ORIGINAL day numbers: each removal uses positions in the remaining list, not divisibility of the original day number.

Let I be input-text bytes and T the input line size. All implementations use O(1) numeric state. The simple single-step loop takes O(sqrt R) arithmetic work; quotient-block Go/Java/Python take O(R^(1/3)), while optimized Rust deliberately keeps the single-step loop. Actual reading adds O(I). C++/Go and optimized Java/Rust use bounded I/O storage; both Python files read/split an input line, O(T) peak storage; simple Rust retains all O(I) input. Simple Java Scanner has an O(I) conservative input-buffer bound (constant on ordinary short input). Thus constant numeric state is not a blanket constant total-space claim.

## Optimized solutions

The current `2095_math_optimized.java` revision only adds comments explaining the quotient-block boundary, synchronized shorter jump, input-buffer reuse and flush-before-halt. Executable code is unchanged, but source bytes changed and need a NEW exact-source Accepted. Table receipt#11327888 with 0.093 s/464 KB and the older#11309305 pair 0.125 s/320 KB remain historical evidence for their own bytes; neither is claimed for this revision.

HISTORICAL implementation and check report for the PRE-COMMENT Java revision follows. Its 45150 small intervals,2000 large comparisons and 1000 actual-main probes are preserved as previous reports, not newly executed evidence for current bytes:

`2095_math_optimized.java`. Keep exact quotient-block elimination, advancing the upper and lower surviving prefixes together. Stop immediately when they coincide. If L=1, quiet(0)=0, so only the upper prefix needs evaluation. Replace Math.min with an integer comparison when choosing the safe shared jump. Every step still deletes floor(c/k); grouping uses j=floor((c−qk)/(2q))+1 while quotient q stays unchanged. O(R^(1/3)) time and O(1) numeric state. Consume both bounds before reusing the 64-byte input buffer for the decimal answer, flush it, then call Runtime.getRuntime().halt(0). All 45150 intervals with 1≤L≤R≤300 match an independent single-step oracle; 2000 large intervals match the accepted parent, with 1000 actual-main I/O probes. Current 0.093 s/464 KB and historical 0.125 s/320 KB are separate pairs: faster here costs more memory. The readable single-step sieve and all other language implementations remain.

Historical Accepted for the PRE-COMMENT bytes. Exact-source Java 1.8 Accepted #11327888: 0.093 s / 464 KB. Saved 2026-11-20 compiler-cohort comparison: time 5/44, memory 1/44. Below 1024 KB strict admission uses time only: top ten or top 15%, with ties sharing a rank and percentile cutoff rounded up. The numerical time target is met under the shared policy; there is no separate first-place requirement and no asterisk. The previously documented optimized run #11309305 was 0.125 s / 320 KB; that is a separate historical pair, not this source's current measurement. Teaching sources remain unchanged.

- `2095_math_optimized.java`: 0.093 s / 464 KB; retained teaching base `2095_math.java`: 0.125 s / 1556 KB.

Keep the single-step sieve as the teaching base. Before step k let c=qk+r be the surviving prefix size. After j deletions of q, the quotient stays q exactly while 2 qj<=r; its upper inequality only loosens. Apply r//(2 q)+1 steps together: c-=q*j,k+=j. The next positive quotient is strictly smaller. Before k, (k-1)c<=N+(k-2)(k-1)/2 by induction from c<-c-floor(c/k). For K=ceil(N^(1/3))+1, fewer than K early steps occur, and thereafter q<=K, so at most K further quotient blocks remain: O(N^(1/3))time/O(1)state. Evaluate quiet(R)-quiet(L-1). Go uses bounded portable native I/O. Java uses the same exact blocks. Python computes each prefix separately and uses divmod to obtain the quotient and remainder together. All calculations use exact integers.

- `2095_math_optimized.go`: 0.015 s / 280 KB; base `2095_math.go`: 0.031 s / 1076 KB; relative change: time -51.6%, memory -74.0%.

- `2095_math_optimized.py`: 0.062 s / 368 KB; base `2095_math.py`: 0.078 s / 368 KB; relative change: time -20.5%, memory -0.0%.

`2095_math_optimized.rs`. Keep the exact single-step removal sieve for each prefix: c becomes c-floor(c/k), increasing k from two until c<k. Evaluate quiet(R)-quiet(L-1), including quiet(0)=0. Only two loop variables are needed per prefix, for O(√R) time and O(1) auxiliary state. Rust uses the C runtime for input/output, avoiding full decoded input/output String values and Rust formatting. The simple accepted source remains unchanged.

Compared with `2095_math.rs`: time 0.015 s → 0.031 s; memory 204 KB → 52 KB.

## Language notes

Current shared [rating criteria](../../RATING_CRITERIA.md): top 10 or top 15% for ordinary cohorts; 1–10 EXACT-version foreign submissions use the designated first/second/third reference,15% allowance and one-tick minimum time tolerance instead. Exclude our author and foreign times below 0.015 s BEFORE cohort selection; floor only our own smaller times. With OUR memory<1024 KB compare time only; otherwise both metrics. No separate first-place or 30% improvement rule. Missing exact-version rivals use the documented same-language compiler fallback; no rivals even then means unknown, requiring a separately bound explicit algorithm review. C++ time 1/39 passes. Go has 1 EXACT rival#10847522 at 0.015 s/980 KB: limits 0.031 s/1127.00 KB; base 0.031 s/1076 KB passes BOTH, optimized 0.015 s/280 KB time only. Java previous-byte receipt#11327888 at 0.093 s/464 KB has time 5/44 and passes time only, with NO star; new comments still require new Accepted. Python has 55 exactCPython rivals, so ordinary current-family cohort applies: optimized 0.062 s/368 KB time 1/67 passes, separate base 0.078 s/368 KB time 14/67 misses and is retained for teaching correctness. Rust has ZERO current 1.75 rivals, but 3 historical Rust 1.45/1.58/1.9 rivals give an ordinary same-language fallback: base time 1/4, optimized time 3/4, both pass time only. This is a NUMERICAL pass, not peerless improvement admission. Individual time/memory pairs are not mixed; one tick or less memory does not prove repeatable speedup.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2095_math.cpp](2095_math.cpp) | G++ 13.2 x64 | math | O(I+sqrt R) time; O(1) space | AC | 0.015 s | 108 KB | 11309238 |
| [2095_math.go](2095_math.go) | Go 1.14 x64 | math | O(I+sqrt R) time; O(1) space | AC | 0.031 s | 1076 KB | 11294664 |
| [2095_math.java](2095_math.java) | Java 1.8 | math | O(I+sqrt R) time; O(I) space | AC | 0.125 s | 1556 KB | 11309239 |
| [2095_math.py](2095_math.py) | Python 3.12 x64 | math | O(I+sqrt R) time; O(T) space | AC | 0.078 s | 368 KB | 11294665 |
| [2095_math.rs](2095_math.rs) | Rust 1.75 x64 | math | O(I+sqrt R) time; O(I) space | AC | 0.015 s | 204 KB | 11309240 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2095_math_optimized.go](2095_math_optimized.go) | Go 1.14 x64 | math | O(I+R^(1/3)) time; O(1) space | AC | 0.015 s | 280 KB | 11309760 |
| [2095_math_optimized.java](2095_math_optimized.java) | Java 1.8 | math | O(I+R^(1/3)) time; O(1) space | AC | 0.093 s | 468 KB | 11334002 |
| [2095_math_optimized.py](2095_math_optimized.py) | Python 3.12 x64 | math | O(I+R^(1/3)) time; O(T) space | AC | 0.062 s | 368 KB | 11309302 |
| [2095_math_optimized.rs](2095_math_optimized.rs) | Rust 1.75 x64 | math | O(I+sqrt R) time; O(1) space | AC | 0.031 s | 52 KB | 11325120 |
