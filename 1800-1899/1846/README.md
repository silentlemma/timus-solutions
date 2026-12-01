# 1846. GCD 2010

[Timus 1846](https://acm.timus.ru/problem.aspx?space=1&num=1846) · difficulty 155 · segment_tree

Original problem by Alexey Samsonov, from the Ural SU Contest at the Petrozavodsk summer session, August 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A multiset of positive integers starts empty. Each operation adds a
number or removes one copy of a number that is there. After every
operation print the greatest common divisor of the whole multiset; the
gcd of an empty multiset is declared to be 1.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

q (1 ≤ q ≤ 10⁵), then q lines "+ x" or "- x" with 1 ≤ x ≤ 10⁹. Only
numbers present are removed.

## Output

The gcd after each operation, one per line.

## Checking

Repository tests compare whitespace-separated tokens exactly, in order: q integer answers are required. Extra, missing or different tokens fail; a decimal such as 6.0 differs from 6. Line breaks may vary locally, while the required presentation is one answer per operation per line.

## Examples

### Example 1

Input:

```
8
+ 12
+ 18
+ 12
- 12
+ 25
- 25
- 12
- 18
```

Output:

```
12
6
6
6
1
6
18
1
```

## Solution

GCD alone cannot undo a deletion. Give each addition its own segment-tree leaf indexed by its operation and keep a stack of occupied leaves for each value. An insertion writes x; a valid deletion pops one leaf for x and writes zero. Zero represents an absent element because gcd(a,0)=a; deleting an element can increase the resulting gcd and requires recomputation. Each parent is the gcd of its children, so the root represents exactly the active multiset. Positive input values imply root zero precisely when empty; output 1 in that case. If a recomputed parent is unchanged, every higher ancestor is unchanged as well, which justifies stopping early.

Let X≤10⁹ be the maximum value. A point update visits O(log(q+1)) ancestors, each GCD costing O(log(X+1)) arithmetic steps. With expected constant-time hash lookups, total expected time is O(q log(q+1) log(X+1)); pathological collisions can add O(q²) lookup work. The bound counts fixed-word integer arithmetic, not arbitrary-size integers. Early stopping improves some inputs but does not replace this worst update bound. Tree arrays, leaf stacks/maps and retained input/output use O(q) storage, plus O(I) whole-input storage in Python and Rust for I input bytes. Scanning is O(I); canonical bounded tokens give I=O(q).

In the own example, two copies of 12 coexist with 18. Removing one copy leaves gcd 6; adding 25 makes it 1, removing 25 restores 6, removing the final 12 raises it to 18, and removing 18 leaves the empty answer 1.

The original leaf-per-addition version is retained in every language. Duplicates must be removed one copy at a time; an ordinary set is insufficient. Current validation compares small operation histories with a direct multiset fold, and large files with an independent offline active-lifetime oracle rather than another online point-update implementation.

## Optimized solutions

C++, Go and Rust read signed operations ±x, sort and deduplicate their absolute values, and assign one leaf and multiplicity counter per distinct value. A leaf is x exactly while its count is positive; extra identical copies only change the count. Binary search finds the compressed index. GCD is associative and commutative, so their 2D iterative tree for D distinct values need not pad D to a power of two. Sorted lookup removes the base hash map of leaf stacks. C++ uses a refillable 4096-byte fread buffer, Go a bufio reader; operation signs and values fit signed 32 bits. Rust frees the original input String after parsing, uses i32 operations/u32 tree and counts, and BufWriter rather than collecting all output.

Java also reads all operations first, with a 65536-byte parser instead of StreamTokenizer. It keeps a leaf per addition and primitive top/below linked-stack arrays, replacing boxed HashMap/ArrayDeque entries. The sorted values copy retains duplicates; binarySearch on this unchanged array gives a consistent index for each equal value. It does not use the multiplicity-counter algorithm of the other compact ports.

Both supplied Python sources already read the complete input and use a list-backed tree. The teaching source splits into whitespace tokens, keeps one leaf per addition and stacks per value, collects every numeric answer, then writes once. The compact source splits into operation lines, assigns dictionary IDs to distinct values, keeps one active-value leaf plus a count, and writes strings in blocks of 1024 with a final partial block. Its counters and tree are lists too. There is no array("I") or streaming base in this pair; claims about an older CPython attempt do not explain these current files. Both recorded Accepted runs use PyPy 3.10.

Selected pairs are C++ 0.203 s/8612 KB→0.078 s/2104 KB, Go 0.078 s/14000 KB→0.093 s/3420 KB, Java 0.234 s/20164 KB→0.125 s/10048 KB, Python 0.250 s/37060 KB→0.265 s/22284 KB and Rust 0.046 s/12328 KB→0.078 s/3148 KB. Go, Python and Rust trade displayed time for memory. These are historical paired measurements, not a separate percentage-improvement admission rule; all simple sources remain.

## Language notes

All values and GCDs are at most 10⁹; counts are at most q≤100000, tree capacity is O(q), and signed ±x never reaches a signed minimum. Reading through a small refillable buffer does not impose a total input-size limit. Base Go's word scanner only needs short sign/decimal tokens. Java's integer-valued StreamTokenizer numbers are exact within this range. Java and base Rust collect O(q) output; compact Rust/Go/C++ stream it. Both Python versions retain O(I) split input; Rust's compact file releases its String before processing but its peak parsing storage is still O(q+I).

Compact C++/Go/Rust preprocessing costs O(q log(q+1)), followed by binary searches and tree updates, giving the stated time bound without a hash-lookup assumption. For compact Java write S(q) for the cost of Arrays.sort(int[]): total O(S(q)+q log(q+1) log(X+1)). [Java 8 documents](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-int:A-) Dual-Pivot Quicksort with O(q log q) performance on many datasets, rather than a universal worst-case guarantee. Compact Python still uses dictionary lookup, so its bound is expected. Every port has O(q) structural storage; whole-input peaks are accounted for separately.

The common [rating criteria](../../RATING_CRITERIA.md) apply. C++ has 174 current rivals: compact time/memory 6/175 and 2/175 passes. Java has 61: compact 1/62 and 4/62 passes; teaching memory 31/62 fails the fast target but its simple file stays.

Go has two exact peers; second reference 9784752 at 0.390 s/15896 KB gives time cap 0.4485 s and memory 18280.40 KB. PyPy has six exact peers; third 11145845 at 0.312 s/39356 KB gives 0.35880 s and 45259.40 KB. Rust has six exact peers; third 11163530 at 0.140 s/14764 KB gives 0.1610 s and 16978.60 KB. Both versions of each pass both metrics against their prescribed reference. All these runs exceed 1024 KB, so memory is compared. All source bytes, table measurements and Accepted IDs are preserved.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1846_segment_tree.cpp](1846_segment_tree.cpp) | G++ 13.2 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.203 s | 8612 KB | 11304079 |
| [1846_segment_tree.go](1846_segment_tree.go) | Go 1.14 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.078 s | 14000 KB | 11290662 |
| [1846_segment_tree.java](1846_segment_tree.java) | Java 1.8 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.234 s | 20164 KB | 11305869 |
| [1846_segment_tree.py](1846_segment_tree.py) | PyPy 3.10 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.250 s | 37060 KB | 11290667 |
| [1846_segment_tree.rs](1846_segment_tree.rs) | Rust 1.75 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.046 s | 12328 KB | 11290670 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1846_segment_tree_optimized.cpp](1846_segment_tree_optimized.cpp) | G++ 13.2 x64 | segment_tree | O(q log(q+1) log(X+1)); O(q) space | AC | 0.078 s | 2104 KB | 11305870 |
| [1846_segment_tree_optimized.go](1846_segment_tree_optimized.go) | Go 1.14 x64 | segment_tree | O(q log(q+1) log(X+1)); O(q) space | AC | 0.093 s | 3420 KB | 11305877 |
| [1846_segment_tree_optimized.java](1846_segment_tree_optimized.java) | Java 1.8 | segment_tree | O(S(q)+q log(q+1) log(X+1)); O(q) space | AC | 0.125 s | 10048 KB | 11307314 |
| [1846_segment_tree_optimized.py](1846_segment_tree_optimized.py) | PyPy 3.10 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.265 s | 22284 KB | 11307371 |
| [1846_segment_tree_optimized.rs](1846_segment_tree_optimized.rs) | Rust 1.75 x64 | segment_tree | O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.078 s | 3148 KB | 11305885 |
