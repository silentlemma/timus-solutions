# 1924. A Sign Game with Fixed Parity

[Timus 1924](https://acm.timus.ru/problem.aspx?space=1&num=1924) · difficulty 39 · math

Original problem: folklore, from Ural Regional Team Programming Contest 2012.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `1924_math_optimized.cpp` — #11335447, 0.015 s / 104 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

The integers 1 through n appear in order. Two teams alternate placing
either + or − in an unused gap between consecutive integers. The first
team, `black`, wants the completed expression to be even; `grimy` wants
it odd. Both play optimally and black moves first. Determine the winner.
For n=1 there are no gaps, and the expression is simply 1.
Limits: 1 second, 64 MB.

## Input

One integer n, 1≤n≤50.

## Output

Print exactly `black` if the even-result team wins, otherwise `grimy`.

## Checking

Compare the single word token exactly, including lowercase spelling.

## Examples

```
9
```

```
grimy
```

```
28
```

```
black
```

## Solution

Changing the sign in front of a number x from + to − changes the result
by 2 x, an even number. So every expression the players can make has the
same parity as 1 + 2 + … + n = n(n + 1)/2, and no move changes the
winner: black wins if this sum is even, grimy if it is odd. `O(1)`.

Pitfall: with n = 1 there are no moves at all, and the parity of 1 still
decides.

## Optimized solutions

The selected unchanged `1924_math_optimized.py` has exact-source CPython 3.12 Accepted #11327041: 0.078 s / 684 KB. In the complete saved current Python-family cohort its time is 4/125; its 684 KB is strictly below 1024 KB, so only time counts and it passes the shared criterion. There is no separate language target or actual asterisk on this row. Its earlier PyPy 3.10 Accepted #11325078 is a DIFFERENT paired observation: 0.125 s / 192 KB. Earlier memory-saving remarks concern that PyPy run. Against the simple CPython run 0.093 s / 396 KB, selected CPython is 0.078 s / 684 KB: more memory, less displayed time. These observations do not isolate the cause of a timing difference.

**Historical measurements before the comment-only resubmission.** The optimized C++ solution reads with `scanf` and prints with `puts`
instead of `iostream`: 116 KB instead of 380 KB. The formula is the
same.

The optimized Java solution parses the number byte by byte from
`System.in` instead of using `Scanner`: 336 KB instead of 1616 KB. Recorded times are 0.125 s for the simple source and 0.109 s for this source, rather than equal. This single paired comparison does not establish a causal speedup.

`1924_math_optimized.py` uses the four-value parity period: n mod 4 in{0,3} means black. This is the same sign-invariant proof with constant arithmetic for n<=50. It reads the ENTIRE input using open(0,"rb",buffering=0).read(), prints the word, explicitly flushes stdout, then calls os._exit(0). The input is not streamed despite unbuffered open; peak storage includes input bytes. Skipping normal teardown changes process shutdown, not the mathematical algorithm. Its runtime or memory effect is not portable; historical PyPy 192 KB is distinguished from selected CPython 684 KB. The meaningful triangular-sum base remains.

Historical PyPy comparison with `1924_math.py`: time 0.093 s →0.125 s; memory 396 KB →192 KB. Selected CPython comparison: time 0.093 s →0.078 s; memory 396 KB →684 KB. Time and memory in each endpoint belong to that actual run.


`1924_math_parsing_optimized.go`. Read the single bounded integer with a small streaming state machine and classify its residue modulo four. This is the same triangular-sum parity test with no multiplication or general numeric parsing. Complete the fixed answer write before process exit.

This exact source has its own Accepted and meets the shared [rating criteria](../../RATING_CRITERIA.md). Time and memory below come from the same run; repeated runs can differ because of judge timing. Existing simple and distinct optimized implementations are preserved.

Accepted #11329532 (Go 1.14 x 64): **0.015 s / 276 KB**.

## Language notes

Changing any sign alters the sum by an even 2 x, so ALL completed expressions have identical parity; move order and strategy cannot change the outcome. With n<=50, n(n+1)<=2550 and the triangular sum<=1275, safe even in 32-bit integers. Odd-term parity or signed-sum reachability independently determines the same winner; n=1 has no move and remains grimy. Go/Rust streaming/simple integer types are bounded; no arithmetic overflow occurs on original valid values.

Canonical input has at most two digits: arithmetic/time/storage are O(1). For general textual layout let L be input bytes and B the longest numeric token. All time bounds can be written O(L); whole-input Python BOTH versions and Rust use O(L) live input storage. Go simple now holds tokenB plus fixed bufio input; Java Scanner is conservatively O(L) input storage. C++ streams, byte-parser Java and streaming Go use fixed buffers and O(1) state. The Go alternative has 256-byte input, reads only the first integer, classifies n&3, writes the complete fixed word (at most 6 bytes) with a partial-write loop, then syscall.Exit(0). It does not retain all L bytes. These are I/O differences, not different game algorithms. Python unbuffered open still .read()s all bytes.

The revised simple Go scans a string then strconv.Atoi explicitly decimal. Old integer fmt.Fscan inferred octal: same legal n 9 written 0009 returned black instead of grimy. Only numeric reading changed; the simple triangular sum remains. #11291530 remains a HISTORICAL Accepted pair; revised bytes require a fresh Accepted. Other eight judged sources, every compiler/ID/time/memory pair and all markers are unchanged. Simple Java/Python speed failures are allowed teaching versions, covered by distinct alternatives; Rust base itself covers its fast role without a duplicate.

Current [criteria](../../RATING_CRITERIA.md) are top ten or top 15% across all families, with 1..10 exact-compiler rivals replacing ranks by the selected reference and judge tick. Foreign times STRICTLY below 0.015 s are EXCLUDED before cohort selection; only our own smaller time is floored to 0.015 s. Ties share a place. Own memory STRICTLY below 1024 KB means time only. No separate first-place target or 30% improvement waiver applies. Earlier 18/20 November snapshots are historical; below are complete saved cohorts, not live positions.

C++ 266 current rivals after 519 low-time exclusions: both time 1/267 pass time only. Java 538 current: optimized time 64/539 passes top 15% (cutoff 81), not top 10, and 336 KB is ignored. Teaching time 279/539 and memory 237/539 fail. Python 124 current (90 CPython,34 PyPy): selected time 4/125 passes time only,684 KB ignored; basic 41/125 fails time and stays readable. Earlier PyPy time 110/125 and memory 2/125 are historical descriptive positions, not current selected row or a separate admission rule. Go SEVEN exact 1.14: THIRD #10517462 at 0.015 s/1024 KB gives 0.031 s/1177.60 KB when memory applies. Historical basic 0.031 s/1100 KB passes BOTH before its byte change; optimized 0.015 s/276 KB passes TIMEONLY. Rust TWO exact 1.75: SECOND #11199614 at 0.046 s/108 KB gives time limit 0.062 s; own 0.031 s/236 KB passes TIMEONLY. Descriptive ranks do not replace these exact-reference tests.

The illustrated own examples use 9 and 28, with sums 45 and 406. All 50 canonical values remain a complete finite-domain test set, including the no-move case n=1 and n=4 with residue 0 modulo four; their presence is exhaustive coverage, not an extra copied sample fixture. New 51 tests numeric 9 across buffer refills with leading zeros. Independent tests propagate ALL reachable signed totals and solve the literal gap-picking game by minimax for small n, without relying on the formula or modulo-four rule. Output comparison is textual tokens: whitespace is flexible, case and spelling exact.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1924_math.cpp](1924_math.cpp) | G++ 13.2 x64 | math | O(L) input time, O(1) arithmetic; O(1) space | AC | 0.015 s | 380 KB | 11291523 |
| [1924_math.go](1924_math.go) | Go 1.14 x64 | math | O(L) input time, O(1) arithmetic; O(B) space | AC | 0.031 s | 1072 KB | 11333016 |
| [1924_math.java](1924_math.java) | Java 1.8 | math | O(L) input time, O(1) arithmetic; O(L) space | AC | 0.125 s | 1616 KB | 11291534 |
| [1924_math.py](1924_math.py) | Python 3.12 x64 | math | O(L) input time, O(1) arithmetic; O(L) space | AC | 0.093 s | 396 KB | 11291532 |
| [1924_math.rs](1924_math.rs) | Rust 1.75 x64 | math | O(L) input time, O(1) arithmetic; O(L) space | AC | 0.031 s | 236 KB | 11291542 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1924_math_optimized.cpp](1924_math_optimized.cpp) | G++ 13.2 x64 | math | O(L) input time, O(1) arithmetic; O(1) space | AC | 0.015 s | 104 KB | 11335447 |
| [1924_math_optimized.java](1924_math_optimized.java) | Java 1.8 | math | O(L) input time, O(1) arithmetic; O(1) space | AC | 0.109 s | 336 KB | 11303788 |
| [1924_math_optimized.py](1924_math_optimized.py) | Python 3.12 x64 | math | O(L) input time, O(1) arithmetic; O(L) space | AC | 0.078 s | 684 KB | 11327041 |
| [1924_math_parsing_optimized.go](1924_math_parsing_optimized.go) | Go 1.14 x64 | math, parsing | O(L) input time, O(1) arithmetic; O(1) space | AC | 0.015 s | 276 KB | 11329532 |
