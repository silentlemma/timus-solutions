# 1789. Searching for the Dodecahedron

[Timus 1789](https://acm.timus.ru/problem.aspx?space=1&num=1789) · difficulty 220 · constructive

Original problem by Mikhail Rubinchik, from the Ural Regional Team Programming Contest 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

An artifact stands on one of n pedestals in a row, and copies stand on
the others. Each turn one pedestal is touched. If the artifact is there,
it is found; if not, the artifact moves to a neighbouring pedestal, left
or right, as it likes. Print a sequence of at most 1000 touches that
finds the artifact wherever it starts and however it moves.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

n (2 ≤ n ≤ 100).

## Output

First print a nonnegative integer m≤1000, then exactly m pedestal labels in 1..n, in touch order on the second line. The sequence must guarantee discovery for every initial position and every legal move after each miss. Any such sequence is allowed; minimum length is not required.

## Checking

The real constructive checker reads digit-only nonnegative tokens, requires one count and exactly m labels, checks m≤1000 and every label in 1..n. It starts with all positions possible; each touch removes that position, then every survivor moves one edge left or right within the row. The final set must be empty. Whitespace and leading zeroes are allowed; explicit signs, fractions, wrong counts and out-of-range labels fail. The expected output file is ignored, so a valid alternative or redundant touches may pass without matching its token sequence.

## Examples

### Example 1

Input:

```
5
```

Output:

```
7
1 4 3 2 2 3 4
```

## Solution

Every missed touch forces one edge of movement, so position parity flips. For n>2 touch 2, 3, …, n−1. A target initially on an even pedestal has the same parity as each touched pedestal and begins at or to its right. After a miss its distance on that side is at least two; moving one edge cannot put it left of the next touch. At the final pedestal n−1, equal parity and the row boundary leave no uncaught position on that side.

An initially odd target that survives the first n−2 misses now has the parity of n−1. Touch n−1, n−2, …, 2 from the right. It begins at or to the left, and the symmetric invariant catches it by 2. Repeating the turnaround pedestal changes the relation between target and sweep parity; a second same-direction pass is not a general substitute. For n=2 use 1, 1. This gives m=2(n−2)≤196 for n>2 and m=2 otherwise, below 1000. Construction time is O(n).

All five bases retain O(n) positions or decimal strings, with Java also keeping the full output builder and Rust formatted strings/join. Python and Rust read whole physical input, adding O(I); input n itself is at most three digits. Compact native variants stream with fixed storage. Compact Python also streams output but still reads the whole physical input, so O(1) construction state does not imply constant space in arbitrary input padding. With labels≤99, count≤196, output is at most 593 bytes including an optional trailing space; fixed buffers can flush and need not hold it all.

Our n=5 example first touches endpoint 1, then the mirrored sweep 4, 3, 2, 2, 3, 4. Seven touches are valid although the stored programs produce six; any survivors after the first touch are still caught by the full sweep. Independent reachability checks cover all 99 legal n, and breadth-first search over possible-position masks checks minimum lengths only for n=2..12. That finite optimality observation is not a required checker condition or a proof of optimality for every larger n.

## Optimized solutions

All five teaching files and substantive comments remain. C++ streams with scanf/printf instead of storing a vector: #11308552 is 0.015 s /108 KB versus base #11308929 at 0.031 s /380 KB (displayed changes −51.6% time, −71.6% memory). Rust uses C getchar/putchar, fixed 20-byte decimal scratch and streamed sweeps: #11325112 is 0.046 s /52 KB versus base #11289836 at 0.046 s /204 KB. Equal displayed time is not proof of a runtime speedup.

Java consumes its only numeric input before emitting anything, then safely reuses one 256-byte array for output. No unread numeric field remains to overwrite. Before each int, reserve 12 bytes, emit magnitude via a long, and reverse only the newly written digits. Byte writes flush at capacity and finish flushes the remainder. Current exact #11327766 is 0.078 s /368 KB versus teaching #11308930 at 0.125 s /1604 KB; old distinct #11324970 was 0.109 s /504 KB. The latter historical pair must not be attributed to the current bytes.

Go reads n through a 256-byte refill parser and generates both sweeps into a fixed-capacity 4096-byte slice, flushing before it can grow. Legal output is smaller than 593 bytes, so this capacity is sufficient without retaining position/string lists. It writes the count separately with 24-byte numeric storage and handles complete writes. Exact #11329343 is 0.015 s /812 KB versus base #11289832 at 0.031 s /1108 KB.

The separate Python source writes one number at a time, keeping no touch list, but retains whole input as noted above. Its PyPy #11309701 is 0.156 s /240 KB versus teaching CPython #11289833 at 0.062 s /396 KB: displayed changes +151.6% time, −39.4% memory. This slower alternative retains its rating star. The simple CPython already meets fast coverage; lower memory alone is not a current admission rule.

## Language notes

The shared [criteria](../../RATING_CRITERIA.md) use top 10 OR top 15% for all families, time alone below 1024 KB, prescribed sparse reference for 1–10 exact-compiler peers, and the larger relative/one-tick time allowance. Foreign times below 0.015 s are excluded. There is no separate first-place or 30% improvement admission.

Cached C++ has 51 peers: optimized time 1/52 passes, teaching base 50/52 does not. Java has 34 peers: current #11327766 has time 1/35 and memory 1/35, with only time needed at 368 KB. The older unlabelled Chinese 14/35 and 5/35 claims are obsolete and do not describe this selected Accepted. Java base fails time 24/35 and memory 29/35 but stays readable.

Python has 15 current-family peers, but sparse references are EXACT: 8 CPython peers, third #11196304 at 0.062 s /692 KB, give a 0.078 s time cap and admit the 0.062 s base.7 PyPy peers, third #10682697 at 0.109 s /308 KB, give max(relative 0.12535, tick 0.125)=0.12535 s, so the 0.156 s alternative fails and keeps its star. Both memories are ignored below 1024 KB; family ranks 1/16 and 16/16 are not the admission formula.

Go has one exact peer #10220551 at 0.015 s /1060 KB: caps 0.031 s /1219 KB admit the 0.031 s /1108 KB base in BOTH metrics, and 0.015 s /812 KB compact by time alone. Rust has no current peer, but fallback contains one Rust 1.58 entry: both sources time 2/2 pass rank with memory ignored. This older-compiler fallback does not use the sparse exact-compiler relative rule. Rust admission is numeric, not unknown or based on memory reduction. Ranks are cached observations; all actual Accepted pairs remain their own.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1789_constructive.cpp](1789_constructive.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.031 s | 380 KB | 11308929 |
| [1789_constructive.go](1789_constructive.go) | Go 1.14 x64 | constructive | O(n) | AC | 0.031 s | 1108 KB | 11289832 |
| [1789_constructive.java](1789_constructive.java) | Java 1.8 | constructive | O(n) | AC | 0.125 s | 1604 KB | 11308930 |
| [1789_constructive.py](1789_constructive.py) | Python 3.12 x64 | constructive | O(n) | AC | 0.062 s | 396 KB | 11289833 |
| [1789_constructive.rs](1789_constructive.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.046 s | 204 KB | 11289836 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1789_constructive_optimized.cpp](1789_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(N) | AC | 0.015 s | 108 KB | 11308552 |
| [1789_constructive_optimized.py](1789_constructive_optimized.py) \* | PyPy 3.10 x64 | constructive | O(N) | AC | 0.156 s | 240 KB | 11309701 |
| [1789_constructive_optimized.java](1789_constructive_optimized.java) | Java 1.8 | constructive | O(N) time; O(1) auxiliary storage | AC | 0.078 s | 368 KB | 11327766 |
| [1789_constructive_optimized.rs](1789_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.046 s | 52 KB | 11325112 |
| [1789_parsing_optimized.go](1789_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(1) state + bounded I/O buffers | AC | 0.015 s | 812 KB | 11329343 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
