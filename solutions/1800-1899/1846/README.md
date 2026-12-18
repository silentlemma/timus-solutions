# 1846. Maintaining the gcd of a changing multiset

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

The original leaf-per-addition version is retained in every language. Duplicates must be removed one copy at a time; an ordinary set is insufficient. Independent `tests/test_oracle.py` checks stored outputs and seeded small histories against direct multiset folding and an offline active-lifetime oracle. It also compares every generated case with the readable Python program using that offline oracle; this is a functional cross-check, while separate full suites verify the table-selected runtimes.

A second basic algorithm uses one leaf per distinct value and a multiplicity counter. Its leaf is x while the count is positive and zero otherwise. Duplicate copies do not change a gcd, so only transitions between zero and positive multiplicity need a tree update. This representation preserves the same root invariant while removing stacks of insertion leaves. It is a useful different multiset representation, not a claim that every port runs faster.

Go and Rust read all signed operations, sort/deduplicate their absolute values and binary-search compressed IDs. With D distinct values their iterative tree has 2D entries; associativity and commutativity of gcd make power-of-two padding unnecessary. Their sorted lookups avoid a hash assumption. Rust drops its original input String after parsing and uses i32 operations and u32 counts/tree cells. Python assigns first-seen IDs through a dictionary, reserves q counts and 2q tree entries, and writes blocks of 1024 answers. Its input is split into lines. All three are retained as useful basic alternatives. The sorted Go receipt ties the displayed time of the insertion-leaf Go basic while using less memory. Python and Rust trade higher displayed time for lower memory. These paired measurements describe individual runs, not guaranteed speedups.

## Optimized solutions

The C++ optimized program uses the distinct-value/multiplicity algorithm above, sorted compression and a refillable 4096-byte fread buffer. It improves both recorded time and memory over its readable insertion-leaf version.

Java keeps the insertion-leaf algorithm but replaces boxed HashMap/ArrayDeque entries with primitive top/below linked-stack arrays. It reads all operations through a 65536-byte parser, sorts a copy of the values and uses binarySearch on that unchanged array. Equal values always produce a consistent array index; duplicate values need not be deduplicated. It retains a StringBuilder for all answers. Its paired Accepted time and memory are both lower than the readable Java version. Only these C++ and Java rows are labelled optimized.

## Language notes

All values and gcds are positive and at most 10⁹ except the internal empty identity zero. Multiplicities are at most q≤100000; signed operation values ±x fit 32 bits and never reach a signed minimum. Refillable readers do not impose a total input bound. Both Python programs run under the PyPy interpreter listed in their tables; both retain O(I) input, not a streaming-input base. Rust's compressed version releases its input after parsing, but its peak still includes O(I). Every retained program uses O(q) structural storage; output accumulation and input backing storage are included where present.

Sorted compression in C++/Go/Rust costs O(q log(q+1)); binary searches and tree updates give O(q log(q+1) log(X+1)) total word-arithmetic time without hash lookup. In compact Java let S(q) be the actual Arrays.sort(int[]) cost: O(S(q)+q log(q+1) log(X+1)); Java 8's dual-pivot quicksort has typical O(q log q) performance and a conservative O(q²) worst-case upper bound. Both Python variants still use dictionary lookup and therefore retain the expected-time qualification.

Current exact-source audit evidence satisfies the shared [rating criteria](../../RATING_CRITERIA.md) in all five families. Readable Go/Python/Rust already cover their families; their additional basic representations document the memory/time tradeoff. C++ and Java have qualifying optimized implementations while their readable bases remain. All compared memories exceed 1024 KB, so both time and memory are checked. Exact source filenames, compilers and paired Accepted measurements appear only in the tables.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1846_segment_tree.cpp](1846_segment_tree.cpp) | G++ 13.2 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.203 s | 8612 KB | 11304079 |
| [1846_segment_tree.go](1846_segment_tree.go) | Go 1.14 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.078 s | 14000 KB | 11290662 |
| [1846_sorting_segment_tree.go](1846_sorting_segment_tree.go) | Go 1.14 x64 | sorting, segment_tree | O(q log(q+1) log(X+1)); O(q) space | AC | 0.078 s | 3400 KB | 11341183 |
| [1846_segment_tree.java](1846_segment_tree.java) | Java 1.8 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.234 s | 20164 KB | 11305869 |
| [1846_segment_tree.py](1846_segment_tree.py) | PyPy 3.10 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.250 s | 37060 KB | 11290667 |
| [1846_hashing_segment_tree.py](1846_hashing_segment_tree.py) | PyPy 3.10 x64 | hashing, segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.265 s | 22284 KB | 11307371 |
| [1846_segment_tree.rs](1846_segment_tree.rs) | Rust 1.75 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.046 s | 12328 KB | 11290670 |
| [1846_sorting_segment_tree.rs](1846_sorting_segment_tree.rs) | Rust 1.75 x64 | sorting, segment_tree | O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.078 s | 3148 KB | 11305885 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1846_segment_tree_optimized.cpp](1846_segment_tree_optimized.cpp) | G++ 13.2 x64 | segment_tree | O(q log(q+1) log(X+1)); O(q) space | AC | 0.078 s | 2104 KB | 11305870 |
| [1846_segment_tree_optimized.java](1846_segment_tree_optimized.java) | Java 1.8 | segment_tree | O(S(q)+q log(q+1) log(X+1)); O(q) space | AC | 0.171 s | 10052 KB | 11341214 |
