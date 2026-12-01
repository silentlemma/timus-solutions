# 2071. Order the cocktails for the fewest pourings

[Timus 2071](https://acm.timus.ru/problem.aspx?space=1&num=2071) · difficulty 641 · bitmask, dp

Original problem by Mikhail Rubinchik, prepared by Nickolai Permyakov and Alexey Danilyuk, from the Ural Regional Team Programming Contest 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

n guests each order a cocktail: a non-empty set of the juices A, B and P.
The glasses are put in a row in some order, and one pouring fills a
segment of consecutive glasses with one juice (apple first, then banana,
then pineapple, so the order of pourings is never a problem). Each glass
must get exactly the juices of its cocktail. Arrange the glasses to need
the fewest pourings. The limits are 1 second and 64 MB.

## Input

n, 1 ≤ n ≤ 10⁵, then n lines, each one of A, B, P, AB, AP, BP, ABP.

## Output

Print the minimum number of pourings on the first line. On the second line print a permutation of all n glass numbers in row order. Glasses are numbered from 1 to n in INPUT order; equal cocktail orders still have distinct glass numbers. Any optimal arrangement is accepted.

## Checking

The local checker tokenizes the complete output, requires one count and exactly n unsigned decimal indices, checks that the indices are a permutation of 1..n, and recounts the three juices' runs in that arrangement. The count and recounted cost must both equal the reference optimum; the printed permutation need not match the reference. Output whitespace is not compared exactly.

## Examples

### Example 1

Input:

```
5
BP
AB
AP
BP
AB
```

Output:

```
4
2 5 3 1 4
```

## Solution

For a fixed row, each juice needs one pouring per maximal run of glasses
that contain it, so the cost is the number of places where a juice
appears in a glass but not in the glass before it (the first glass
counts all its juices). Removing a glass cannot create a new run. Inserting it beside an
identical glass only extends runs that are already there. We can therefore
group each cocktail type together and order at most seven groups.

These are ordered by a DP over subsets: best[S][last] is the fewest
pourings for a row made of the cocktails in S that ends with last.
Appending cocktail k costs the number of juices of k missing in last,
that is popcount(k & ~last). The answer is the minimum over last for the
full set, and the stored predecessors give the order. With seven
cocktails this is 2⁷ · 7 · 7 steps, so the work is O(n) for reading and
printing.

Every simple implementation stores all n glass indices grouped by cocktail type, plus DP costs and predecessors, so auxiliary space is O(n+C*2^C) machine words, C=7 possible nonempty cocktails. Simple Python and Rust also retain the input text; simple Go, Java, Python and Rust build the full decimal output or its parts. If I and W are input/output character lengths, include O(I+W) for those retained buffers. The DP work is O(I+W+C^2*2^C). With the specified one-to-three-letter cocktails and at most six decimal digits per glass number, I,W=O(n), yielding O(n) time and O(n) space. Unused zero-mask padding in some arrays changes only constants.

In the own example, indices 2,5,3,1,4 give AB,AB,AP,BP,BP. Apple has one run, banana two and pineapple one, totaling four pourings. All three pair types are present; no order gives one run for every juice, so three pourings are impossible.

## Optimized solutions

The C++ version enumerates the orders of the at most seven cocktail types. For each type, a linked list in a single array stores the glass indices. This takes O(n) time for input and output plus O(k! · k) for k types, and O(n) memory. Submission 11317118 took 0.046 s and 560 KB, compared with 0.078 s and 420 KB for the base.

Java parses the input byte by byte, stores DP costs and predecessors in byte arrays, and links the glass indices through one integer array. Submission 11317279 took 0.125 s and used 832 KB, versus 0.14 s and 8836 KB for the base.

Go reads one token at a time and uses a single array of 32-bit links for glass indices. The subset DP stores costs and predecessors in byte arrays. Submission 11317277 took 0.031 s and used 1288 KB, versus 0.031 s and 8040 KB for the base.

Python stores costs and predecessors in byte arrays, reads orders line by line, and writes packed glass indices in batches. Submission 11317276 took 0.109 s and used 1408 KB, versus 0.171 s and 16872 KB for the base.

Rust stores each dynamic-programming cost and predecessor in a byte. Glass indices of each type are linked through a single 32-bit array. Submission 11317274 took 0.046 s and used 584 KB, versus 0.046 s and 7676 KB for the base.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11318364 · Java 1.8 №11318369 · Rust 1.75 x64 №11318371.

The buffered C++ subset DP reads and writes in blocks and links glass indices by cocktail type in one array. G++ 13.2 x64, submission 11321988. Time 0.078 → 0.015 s, memory 420 → 516 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`2071_bitmask_dp_implementation_optimized.py`. Cache all small-mask population counts and use list-backed DP costs and predecessors to reduce conversion/indexing overhead. The mask transitions and reconstructed answer are unchanged; lists trade memory for cheaper access. The standalone program flushes both output streams before os._exit(0), avoiding interpreter teardown after the complete answer has been written. This changes process shutdown, not the mathematical algorithm; the simple version remains available.

Accepted #11328669 (Python 3.12 x64): **0.093 s / 1428 KB**. Archived comparison: `2071_bitmask_dp_optimized.py` (Python 3.12 x64) — 0.109 s / 1408 KB (#11317276).

## Language notes

Simple C++ uses vectors per type; simple Go slices plus joined decimal strings; Java lists of boxed indices and a StringBuilder; Python tokenizes the whole input and builds the full arrangement; Rust retains input text and decimal strings. Buffered C++, Go, Java and Rust keep one 32-bit link per glass and stream output. Both optimized Python files instead use packed array("I") indices by type and output chunks of 512, not one link per glass. The older Python DP uses bytearrays; the implementation variant uses lists plus cached mask populations. Costs are at most 21 and predecessors at most 7, so the compact DP fields fit in a byte. The permutation-based C++ alternative has O(n+k!*k) time and O(n+k) space for k<=7 present types. All five teaching sources and distinct alternatives remain.

Current admission and markers use the shared [rating criteria](../../RATING_CRITERIA.md): top ten OR top 15% for every required metric and every family. Below 1024 KB compare time alone; otherwise compare both. With 1–10 exact-compiler rivals, ranks are replaced by reference min(3,count), allowing 15% regression and at least one displayed tick for time; take the larger time cap, not their sum. Exclude FOREIGN submissions below 0.015 s before counting/selecting compiler cohorts and comparing memory; floor only OUR time at 0.015 s. Prefer current compilers and record same-language historical fallback if there are no rivals. Separate first-place and 30%-improvement admission routes are obsolete.

Saved current coverage: C++ buffered 516 KB passes time 1/38; simple 420 KB time 35/38 and brute-force 560 KB time 27/38 miss the shared target, and only the existing brute-force row is marked. Go has ZERO current 1.14 rivals and ONE historical Go 1.3 rival: explicit same-language fallback, ordinary ranks. Base 8040 KB passes BOTH time 1/2 and memory 2/2 by top ten; optimized 1288 KB passes both 1/2. Java base 8836 KB passes BOTH time 4/15 and memory 8/15 by top ten; optimized 832 KB passes TIME ONLY 4/15. SEVEN exact CPython 3.12 rivals select THIRD #11124278 (0.093 s /17240 KB), limits 0.109 s /19826.00 KB. Base 0.171 s /16872 KB fails time; both older 0.109 s /1408 KB and newer 0.093 s /1428 KB pass BOTH metrics, since both use at least 1024 KB. ONE exact Rust 1.75 rival #11108334 (0.046 s /8388 KB) gives limits 0.062 s /9646.20 KB: base 0.046 s /7676 KB passes BOTH, optimized 0.046 s /584 KB passes TIME ONLY. An already suitable base covers its family without a duplicate. Preserve each Accepted pair; the Python one-tick difference does not isolate the benefit of lists or os._exit.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2071_bitmask_dp.cpp](2071_bitmask_dp.cpp) | G++ 13.2 x64 | bitmask, dp | O(n) time; O(n) space | AC | 0.078 s | 420 KB | 11318364 |
| [2071_bitmask_dp.go](2071_bitmask_dp.go) | Go 1.14 x64 | bitmask, dp | O(n) time; O(n) space | AC | 0.031 s | 8040 KB | 11322036 |
| [2071_bitmask_dp.java](2071_bitmask_dp.java) | Java 1.8 | bitmask, dp | O(n) time; O(n) space | AC | 0.14 s | 8836 KB | 11318369 |
| [2071_bitmask_dp.py](2071_bitmask_dp.py) | Python 3.12 x64 | bitmask, dp | O(n) time; O(n) space | AC | 0.171 s | 16872 KB | 11322037 |
| [2071_bitmask_dp.rs](2071_bitmask_dp.rs) | Rust 1.75 x64 | bitmask, dp | O(n) time; O(n) space | AC | 0.046 s | 7676 KB | 11318371 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2071_bruteforce.cpp](2071_bruteforce.cpp) \* | G++ 13.2 x64 | bruteforce | O(n) time; O(n) space | AC | 0.046 s | 560 KB | 11317118 |
| [2071_bitmask_dp_optimized.go](2071_bitmask_dp_optimized.go) | Go 1.14 x64 | bitmask, dp | O(n) time; O(n) space | AC | 0.031 s | 1288 KB | 11317277 |
| [2071_bitmask_dp_optimized.java](2071_bitmask_dp_optimized.java) | Java 1.8 | bitmask, dp | O(n) time; O(n) space | AC | 0.125 s | 832 KB | 11317279 |
| [2071_bitmask_dp_optimized.py](2071_bitmask_dp_optimized.py) | Python 3.12 x64 | bitmask, dp | O(n) time; O(n) space | AC | 0.109 s | 1408 KB | 11317276 |
| [2071_bitmask_dp_optimized.rs](2071_bitmask_dp_optimized.rs) | Rust 1.75 x64 | bitmask, dp | O(n) time; O(n) space | AC | 0.046 s | 584 KB | 11317274 |
| [2071_bitmask_dp_optimized.cpp](2071_bitmask_dp_optimized.cpp) | G++ 13.2 x64 | bitmask, dp | O(n) time; O(n) space | AC | 0.015 s | 516 KB | 11321988 |
| [2071_bitmask_dp_implementation_optimized.py](2071_bitmask_dp_implementation_optimized.py) | Python 3.12 x64 | bitmask, dp, implementation | O(n) time; O(n) space | AC | 0.093 s | 1428 KB | 11328669 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
