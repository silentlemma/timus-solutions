# 1929. A Distinguished Triple with Feasible Remaining Teams

[Timus 1929](https://acm.timus.ru/problem.aspx?space=1&num=1929) · difficulty 385 · combinatorics

Original problem from Ural Regional Team Programming Contest 2012 | by Olga Soboleva (prepared by Kirill Devyatkin).

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

There are n people, of whom m are special. Every team must consist of three
people and contain at least one special person. Count the unordered teams
containing person 1 that leave all other people partitionable into valid
teams. Each selected team counts once, regardless of the number of possible
remaining partitions. Limits: 1 second, 64 MB.

## Input

The first line contains n and m: 6≤n≤999, n divisible by 3, 1≤m≤n.
The second lists the m distinct special identifiers between 1 and n.
Their order is arbitrary; person 1 may or may not be special.

## Output

One integer, the number of feasible teams containing person 1.

## Checking

Exact comparison of the single integer token.

## Examples

```
9 3
9 1 4
```

```
15
```

## Solution

Let h be 1 if person 1 is special, otherwise 0. Among possible partners,
S=m−h are special and U=n−m−(1−h) are ordinary. Enumerate r=0,1,2,
the number of special partners. This removes h+r special people.
The selected team needs h+r≥1. There are t=n/3−1 remaining teams;
they can be formed exactly when m−h−r≥t.

Necessity follows because each remaining team needs its own special person.
For sufficiency, assign one distinct special person to each of the t teams.
Exactly 2 t people remain for the 2 t vacant positions. Fill them arbitrarily,
including any additional special people. No other constraints exist.

Thus each feasible r contributes C(S,r)·C(U,2−r). Impossible choices
contribute zero; C(a,0)=1, C(a,1)=a, C(a,2)=a(a−1)/2.
The three cases are disjoint and include every unordered partner pair
exactly once. Summing them therefore gives the required count.

For canonical bounded-width input, reading takes O(m) and counting O(1).
The source-specific L-byte and B-token storage bounds are detailed below;
Python and basic Rust retain the input, unlike the streaming alternatives.

The selected team also needs a special person. Do not remove person 1 from
the wrong category or count ordered partners and role assignments.
The remaining condition is at least one special per team, not exactly one.
If m<n/3 the answer is zero. At m=n/3 every team has exactly one special;
the formula handles this without a separate branch. C(0,0) must equal 1.
Only membership of person 1 matters. If no later input is needed, parsing may stop once 1 is found. The readable C++/Go/Java versions still read the full list; Rust base buffers the whole input before its token search.

## Optimized solutions

optimized Java. Java retains the algorithm and its data structures described for the simple version. A fixed byte buffer and FastInput replace Scanner and its regular-expression and locale machinery. Integer tokens are parsed directly; strings still use UTF-8 decoding when requested, and decimal tokens retain explicit numeric conversion. Lookahead keeps a token only when needed. The output algorithm is unchanged. This removes general-purpose parsing overhead; the table describes algorithmic work, with input scanning linear in the number of bytes and a bounded input buffer.

Compared with basic Java: time 0.125 s → 0.093 s; memory 2 368 KB → 492 KB.

Go and Rust read special identifiers only until person one is found or the list ends. They keep that single membership flag and directly add the feasible counts for zero, one or two special partners. The selected triple must contain a special person and leave one for every remaining team. No identifier set or list of triples is stored. Go uses fixed byte buffers and standard handles directly, retrying interrupted calls and completing partial writes.

C++ and Python reuse their readable basic files for fast coverage, without duplicate sources. C++ passes time only; Python passes the exact-interpreter small-cohort comparison, also time only. Simple Java fails the numerical criterion and remains a teaching source; its DISTINCT optimized Java file provides fast coverage. Retained simple Java/Python rows are not optimization targets and are unmarked. Optimized Rust has an unknown numerical ranking and a separate source-bound qualitative approval.

## Language notes

The three disjoint partner classes count unordered teams, not role assignments or ways to partition the remainder. Enough remaining specials is sufficient: reserve one in each remaining team and arbitrarily distribute the other 2 t people. For n<=999 the result is at most C(998,2)=497503. A choose-two numerator is at most 998*997=995006 and a mixed product at most 249001, so all intermediate and summed counts fit 32-bit signed arithmetic. Zero ordinary/special counts produce zero combinations; C(0,0)=1 is essential.

With L input bytes, worst-case reading is O(L) and arithmetic O(1). Basic C++ streams; revised basic Go stores only one numeric token B plus fixed bufio, not all m IDs. Basic Java Scanner has a conservative O(L) input-buffer bound. Python retains all split tokens/converted values O(L+m); basic Rust retains the full input String O(L). Fast Go uses 64-byte input,8-byte output and 6-digit scratch: maximum 497503 plus newline needs 7 bytes. Fast Java uses 1024-byte input and direct nextLong/nextInt with no token allocation on the active path; generic cached/string/locale helpers remain available but unused. Fast Rust locks stdin, streams bytes, and stops parsing after 1; its numeric take_while consumes the delimiter before the next number. All fast variants use O(1) state; early stopping is safe because no later fields affect the answer. Do not confuse basic Rust's early token search with streaming its already-buffered input.

The readable Go version parses numeric strings with strconv.Atoi so that leading zeros remain decimal. Earlier integer fmt.Fscan input could instead infer octal: the own 9-person, 3-special example with IDs 9, 1, 4 and leading zeros then produced 0 instead of 15. The three-case combinatorial algorithm is preserved. Its current source-matched Accepted is listed in the table; the corrected implementation has already been resubmitted.

The [shared policy](../../../docs/RATING_CRITERIA.md) is top ten or top 15% for all families. With 1..10 EXACT-compiler rivals, selected reference plus judge tick replaces ranks. Foreign times STRICTLY below 0.015 s are EXCLUDED BEFORE cohort selection; only our own smaller time is floored to 0.015 s. Ties share rank; own memory STRICTLY below 1024 KB means time only. The 18 November discussion is historical; below are complete saved cohorts. Apply the shared [rating criteria](../../../docs/RATING_CRITERIA.md). Memory strictly below 1024 KB is exempt; otherwise both metrics apply. Exact-compiler small cohorts use their designated reference and tick-aware time limit. A qualifying basic implementation closes its language family without a duplicate.

C++ 18 current after 35 low-time exclusions: basic 1/19 passes time only 392 KB, so one file covers simple+fast. Java 24 current: basic time 15/25 and memory 17/25 fail; optimized time 2/25 passes time only 492 KB. Python 14 current(5 CPython 3.12/9 PyPy): FIVEEXACTCPython peers select THIRD at 0.093 s/408 KB; time cap 0.109 s, own 0.078 s/492 KB passes TIMEONLY. Descriptive family ranks 1/15 and 4/15 do not replace that exact reference. Go ZEROcurrent 1.14 uses explicit fallback ONEOLDGo 1.3: basic 2/2 in both metrics passes ordinary top ten; optimized 1/2 passes time only 284 KB. This is not a one-exact-compiler override. Rust ZEROcurrent and ZEROall-version foreign entries: numerical unknown, unchanged optimized Rust has separate qualitative approval. Teaching sources and paired historical measurements remain, without fabricated ranks.

The own 9/3 example IDs 9,1,4 has 15 valid teams: person 1 must take two of the six ordinary partners, leaving both other specials for two remaining teams. Independent checks enumerate actual partner pairs and, on small labeled instances, recursively partition EVERY remaining person into triples. The maximum-answer case contains every ID 1..999 exactly once and has 497503 feasible teams. New 32 checks valid decimal leading zeros with person 1 last. Token comparison is textual; whitespace is flexible, alternate integer spellings/extra tokens fail.

Accepted; there are no eligible foreign Rust submissions even across old compiler versions. The numerical target is UNKNOWN, not a known failure. A source-bound qualitative review approves the unchanged streaming Rust algorithm against the Accepted C++ reference without assigning a numerical rank.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1929_combinatorics.cpp](1929_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(L) input time, O(1) counting; O(1) space | AC | 0.015 s | 392 KB | 11291652 |
| [1929_combinatorics.go](1929_combinatorics.go) | Go 1.14 x64 | combinatorics | O(L) input time, O(1) counting; O(B) space | AC | 0.031 s | 1096 KB | 11333303 |
| [1929_combinatorics.java](1929_combinatorics.java) | Java 1.8 | combinatorics | O(L) input time, O(1) counting; O(L) space | AC | 0.125 s | 2368 KB | 11325555 |
| [1929_combinatorics.py](1929_combinatorics.py) | Python 3.12 x64 | combinatorics | O(L) input time, O(1) counting; O(L+m) space | AC | 0.078 s | 492 KB | 11291667 |
| [1929_combinatorics.rs](1929_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(L) input time, O(1) counting; O(L) space | AC | 0.046 s | 240 KB | 11291675 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1929_combinatorics_optimized.go](1929_combinatorics_optimized.go) | Go 1.14 x64 | combinatorics | O(L) input time, O(1) counting; O(1) space | AC | 0.015 s | 284 KB | 11311216 |
| [1929_combinatorics_optimized.rs](1929_combinatorics_optimized.rs) | Rust 1.75 x64 | combinatorics | O(L) input time, O(1) counting; O(1) space | AC | 0.015 s | 216 KB | 11310802 |
| [1929_combinatorics_optimized.java](1929_combinatorics_optimized.java) | Java 1.8 | combinatorics | O(L) input time, O(1) counting; O(1) space | AC | 0.093 s | 492 KB | 11324810 |
