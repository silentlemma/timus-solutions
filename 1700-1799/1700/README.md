# 1700. Awakening

[Timus 1700](https://acm.timus.ru/problem.aspx?space=1&num=1700) · difficulty 482 · implementation

Original problem by Pavel Atnashev, from the Thirteenth Ural Championship in Sports Programming, April 4, 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Every object has a set of associations. For each of several groups of
objects, print the associations common to all of them in alphabetical
order, or "No solution." when there are none.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

The first line contains n (2≤n≤1000), followed by n definition lines `name: association association …`. The next separate line contains m (1≤m≤1000), followed by m group lines, each with at least two existing object names. Names/associations are lowercase Latin words; every line has at most 250 characters. Empty association lists, repeated associations and repeated members of a group are allowed and have set semantics.

## Output

One line per group.

## Checking

The manifest uses `judging: exact`: it compares complete output after rstrip(), ignoring final whitespace only. Internal spaces/newlines, alphabetical order, case and the punctuation in No solution. remain significant. It is neither token-set comparison nor acceptance of arbitrary order. Separate local tests additionally compare every output byte, including the final newline. The displayed example is our own; the former one remains test 13.

## Examples

### Example 1

Input:

```
3
lamp: warm light light
sun: bright warm light
ice: cold
3
lamp sun
lamp sun ice
lamp lamp
```

Output:

```
light warm
No solution.
light warm
```

## Solution

Store each object's associations as a set, keyed by its name. For a
group, intersect the sets of its members and print the result sorted,
or "No solution." if it is empty. Every line is short; a group uses
`O(L²)` set lookups. `O((n + m · L) · L log(n + L))` for lines of
length L.

Auxiliary space: let S be stored definition/name characters, E stored association memberships, J maximum group size, C maximum one-answer length and B total answer characters. Simple C++/Java retain dictionaries/sets plus a copied intersection and accumulate all answers: O(S+E+n+J+C+B). Simple Go retains dictionary sets and one group/result plus fixed I/O buffers, O(S+E+n+J+C), without all B. Simple Python additionally keeps the full split input of I characters and all answer strings, O(I+S+E+n+B). Simple Rust keeps the full input String; object names and BTreeSet words borrow it, with O(n+E) tree/map entries, query references, one intersection/join and accumulated B: O(I+n+E+J+C+B). Strings are variable-length; these bounds count their contents as well as container entries.

Fast C++/Go retain integer membership lists and a shared vocabulary plus one query/intersection/result. C++ owns vocabulary spellings; Go substring map keys may keep their complete definition-line backing strings alive, so physical character storage can remain O(I_def), not only distinct vocabulary bytes. Streamed interned Python retains frozenset memberships and shared strings plus one query/intersection and one output line. Java sorting retains per-object sorted string arrays and a cloned current list, while BufferedWriter streams answers. These alternatives avoid storing all B; their dictionaries still contain the definitions. Interning changes constants and duplication, not an unconditional O(1) memory bound.

Pitfalls:

- an association may be listed twice for one object, but must be
  printed once (test 02);
- a group may name the same object twice (test 03);
- an object may have no associations at all, so its line ends right
  after the colon.

Independent local checks represent association membership as integer bit masks and validate sorted answers, duplicates and unchanged definitions across successive queries.

## Language notes

Current coverage follows the common [rating criteria](../../RATING_CRITERIA.md); every displayed run uses at least 1024 KB and compares both metrics. C++ uses its integer-list alternative (time 2/29,memory 7/29); teaching 15/29,19/29 misses. Java uses sorted arrays (1/25 in both); teaching 3/25,13/25 misses memory. Their earlier base-admission sentences below describe old snapshots, not current coverage.

CPython has two exact-version rivals: second #10584929 (0.500 s /12884 KB), limits 0.575 s /14816.60 KB. Both teaching 0.359 s /13596 KB and streamed 0.343 s /8920 KB pass both; ordinary family ranks do not replace this sparse test. Go has no current-version rival, but two older Go 1.3 rivals after same-language fallback: both base and ID-list alternatives pass ordinary time 1/3/memory 3/3. Rust has one exact-version rival #11287438 (0.218 s /5544 KB), limits 0.25070 s /6375.60 KB: optimized 0.046 s /5216 KB passes both, teaching 0.546 s /3604 KB misses time. No manual exceptions are needed here. Preserve simple versions; Go/Python bases can cover without identical optimized copies, while distinct alternatives remain. All Accepted measurement pairs below are unchanged.

## Optimized solutions

C++/Go intern association spellings into shared integer IDs and keep each object’s IDs sorted and deduplicated. Start a query with a copy of its shortest list, intersect subsequent lists by two advancing indices, and sort surviving spellings only for output. No stored object list is modified by queries; repeated members and duplicate associations do not change an intersection. Python instead streams definitions into frozensets of interned strings and intersects a copy of the smallest set. All three stream answers. Let T be input characters, A the maximum association count, K group size and W word length; integer-list intersections cost O(KA), final spelling sorting O(A log A·W). Hash operations have their usual expected bounds. Storage shares distinct spellings instead of repeating them per object and retains neither all input nor all output. Ordinary set implementations remain; current Java and Rust coverage uses their distinct sorted-array/integer-ID alternatives.

The accepted Go 1.14 x64 run takes 0.062 s versus 0.765 s for the base and uses 10 348 KB versus 8908 KB.

In the earlier comparison snapshot, the base implementations [1700_implementation.java](1700_implementation.java), [1700_implementation.rs](1700_implementation.rs) met the top-15% or top-ten admission rule on both metrics. Their measured results are kept in the Simple table.

Store each association set in a sorted array and intersect the arrays with two pointers. Stream the query answers. Accepted submission 11324225 took 0.250 s and used 8 536 KB. The simple version took 0.437 s and used 12376 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1700_hashing_sorting_optimized.rs`. Intern association words, order their identifiers lexicographically and intersect sorted integer sets, starting with the smallest. Resolve each queried object once. A is the number of association entries, Q the total queried object names, W the summed lengths of participating sets, and I/O the input/output sizes. The C entry calls the solver directly and flushes Rust output before returning; the archived ordinary-entry implementation remains available.

For the generalized Rust bound, use A for all association occurrences, Q for all queried names, W for the sum of participating integer-list lengths, I/O for total character input/output, and H≥1 for maximum vocabulary-word length. Sorting lexicographic vocabulary IDs compares strings: O(A log(A+1)·H), including a conservative allowance for sorting every object’s integer IDs. Sorting the query’s set references by length contributes O(Q log(Q+1)); the intersections contribute O(W). Expected total time is O(A H log(A+1)+Q log(Q+1)+W+I+O), with O(A+I+O) auxiliary storage. In the stated task H≤250, but it cannot disappear from a generalized formula. Names/vocabulary borrow the retained input; rank/order/vocabulary arrays and per-object integer lists take O(A), and the solver accumulates the full output.

Accepted #11329024 (Rust 1.75 x64): **0.046 s / 5216 KB**. Archived comparison: `1700_implementation.rs` (Rust 1.75 x64) — 0.593 s / 3584 KB (#11289079).

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1700_implementation.cpp](1700_implementation.cpp) | G++ 13.2 x64 | implementation | O((n + m · L) · L log(n + L)) | AC | 0.343 s | 7776 KB | 11329300 |
| [1700_implementation.go](1700_implementation.go) | Go 1.14 x64 | implementation | O((n + m · L) · L log(n + L)) | AC | 0.765 s | 8908 KB | 11289071 |
| [1700_implementation.java](1700_implementation.java) | Java 1.8 | implementation | O((n + m · L) · L log(n + L)) | AC | 0.421 s | 12352 KB | 11329305 |
| [1700_implementation.py](1700_implementation.py) | Python 3.12 x64 | implementation | O((n + m · L) · L log(n + L)) | AC | 0.359 s | 13596 KB | 11329306 |
| [1700_implementation.rs](1700_implementation.rs) | Rust 1.75 x64 | implementation | O((n + m · L) · L log(n + L)) | AC | 0.546 s | 3604 KB | 11329307 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1700_hashing_sorting.cpp](1700_hashing_sorting.cpp) | G++ 13.2 x64 | hashing, sorting | O(T + nA log A + m(KA + A log A·W)) expected | AC | 0.046 s | 6148 KB | 11315323 |
| [1700_hashing_sorting.go](1700_hashing_sorting.go) | Go 1.14 x64 | hashing, sorting | O(T + nA log A + m(KA + A log A·W)) expected | AC | 0.062 s | 10348 KB | 11315329 |
| [1700_implementation_optimized.py](1700_implementation_optimized.py) | Python 3.12 x64 | implementation | O(T + m(KA + A log A·W)) expected | AC | 0.343 s | 8920 KB | 11315330 |
| [1700_sorting.java](1700_sorting.java) | Java 1.8 | sorting | O((n + m · L) · L log(n + L)) | AC | 0.250 s | 8 536 KB | 11324225 |
| [1700_hashing_sorting_optimized.rs](1700_hashing_sorting_optimized.rs) | Rust 1.75 x64 | hashing, sorting | O(A H log(A+1) + Q log(Q+1) + W + I + O) expected time; O(A+I+O) space | AC | 0.046 s | 5216 KB | 11329024 |

**Current measurements.** The solution tables record the exact preserved sources and their latest Accepted runs. Earlier performance comparisons describe historical runs; current admission follows the shared [rating criteria](../../RATING_CRITERIA.md).
