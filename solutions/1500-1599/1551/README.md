# 1551. Rounds without a same-prefecture match

[Timus 1551](https://acm.timus.ru/problem.aspx?space=1&num=1551) · difficulty 257 · math, sorting

Original problem by Sergey Pupyrev, from the Eleventh Ural Collegiate Team Programming Championship, Ekaterinburg, April 21, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A knockout tournament has 2ᴺ wrestlers (1 ≤ N ≤ 10) and N rounds; each
wrestler represents a prefecture. The organisers choose the starting
bracket. Find the largest K such that some bracket guarantees, whatever
the bouts' results, at least K rounds in which no two wrestlers of one
prefecture meet.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N, then 2ᴺ lines with a wrestler's name and prefecture.
Both fields contain 1–30 Latin letters.

## Output

K.

## Checking

The local checker normalizes line endings and ignores trailing whitespace. Leading spaces and extra tokens matter.

## Examples

### Example 1

Input:

```
3
Ada Cedar
Bert Maple
Cora Oak
Dane Pine
Ella Cedar
Finn Maple
Gina Oak
Hale Pine
```

Output:

```
2
```

## Solution

In round r the bracket pairs up blocks of 2^(r−1) wrestlers, and since
any wrestler of a block may come out of it, round r is safe exactly when
the two halves of every block of 2^r share no prefecture.

Take the largest prefecture, with c wrestlers, and let its wrestlers win
every bout against other prefectures. Only bouts within this prefecture
eliminate its wrestlers, and each unsafe round can reduce their number
by at most half. Reducing c to one therefore needs at least ⌈log₂ c⌉
unsafe rounds, so K ≤ N − ⌈log₂ c⌉.

That bound is reached: with k = ⌈log₂ c⌉ for the largest c, sort the
wrestlers by prefecture and deal them round-robin into the 2ᵏ blocks of
the top k levels. A prefecture has at most 2ᵏ wrestlers, so they land in
different blocks; inside a block everyone is from a different
prefecture, so the first N − k rounds are safe. The answer is therefore
N − ⌈log₂ c⌉. Count prefectures, find the largest count, and increment k
from zero until 2ᵏ ≥ c; output N − k.

For an independent check with N ≤ 3, enumerate the starting brackets up to renaming prefectures. For each bracket, try every choice of winners in every round and take the minimum number of safe rounds. For each multiset of prefecture counts, maximize that minimum over its brackets. There are 2, 5 and 22 such multisets for 2, 4 and 8 wrestlers respectively.

Pitfalls:

- a single prefecture leaves no safe round (tests 02, 04);
- c = 4 needs only two unsafe rounds, c = 5 three (tests 06, 07);
- prefectures are compared as written, so Tokyo and tokyo differ
  (test 08).
- wrestler names do not affect the counts; both fields must still use
  1–30 Latin letters, without numeric suffixes (tests 04–07).

Let M = 2^N, U the distinct prefectures and L ≤ 30 the maximum field length. C++ ordered-map counting takes O(ML log(U+1)) time; hash counting in Go, Java, Python and Rust is expected O(ML), plus O(I) to read I input bytes. Frequency storage is O(UL). Python and simple Rust also retain the complete input and token references: O(I+M) extra storage. Python sorting stores O(ML) key data and O(M) string references. Each comparison inspects at most L characters. Rust stores M inline keys padded to W = 30 bytes. A comparison can inspect all W bytes even when L is smaller. Each sort makes O(M log M) comparisons. The scalar ceiling-log computation uses O(1) state. The construction in the proof uses 2^k blocks of size 2^(N-k), not k blocks.

## Optimized solutions

The answer still depends only on the largest prefecture frequency c: `N−ceil(log2 c)`. The compact C++/Java variants discard wrestler names while reading and update the maximum frequency immediately. C++ retains its ordered map; Java uses a hash map with bounded byte input. Python instead keeps only prefecture strings, sorts them and takes the longest equal run. Equal prefecture names form exactly one contiguous block, so its length is the same frequency. This removes the Counter import, retained wrestler tokens and a separate hash-table entry per prefecture. Python trades expected-linear hashing for `O(M log M)` sorting, `M=2^N`. Case-sensitive full strings are compared, with no collision-prone fingerprints. `bit_length(c−1)` computes the exact ceiling. All simple versions remain, including the direct Counter version.

## Language notes

Rust sorts the fixed-width prefecture keys in place. Zero padding keeps different lengths distinct even for names with a common prefix, since the input uses Latin letters. The longest run fits in u16 because M ≤ 1024. Sorting takes O(M log M·W) time and the vector takes O(MW) space.

C++ used less memory at equal recorded time. Java, Python and Rust improved both measurements. In Python the measured advantage of sorting over hashing depends on the input and implementation.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1551_math.cpp](1551_math.cpp) | G++ 13.2 x64 | math | O(M log M) | AC | 0.015 s | 528 KB | 11333877 |
| [1551_math.go](1551_math.go) | Go 1.14 x64 | math | O(M) expected frequency work, M=2^N | AC | 0.031 s | 1268 KB | 11333215 |
| [1551_math.java](1551_math.java) | Java 1.8 | math | O(M) expected frequency work, M=2^N | AC | 0.14 s | 3284 KB | 11333878 |
| [1551_math.py](1551_math.py) | Python 3.12 x64 | math | O(M) expected frequency work, M=2^N | AC | 0.093 s | 808 KB | 11333492 |
| [1551_math.rs](1551_math.rs) | Rust 1.75 x64 | math | O(M) expected frequency work, M=2^N | AC | 0.031 s | 564 KB | 11333953 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1551_math_optimized.cpp](1551_math_optimized.cpp) | G++ 13.2 x64 | math | O(M log M) | AC | 0.015 s | 308 KB | 11309254 |
| [1551_math_optimized.java](1551_math_optimized.java) | Java 1.8 | math | O(M) expected frequency work, M=2^N | AC | 0.093 s | 548 KB | 11342373 |
| [1551_math_sorting_optimized.py](1551_math_sorting_optimized.py) | Python 3.12 x64 | math, sorting | O(M log M) time; O(M) strings | AC | 0.062 s | 532 KB | 11342382 |
| [1551_math_sorting_optimized.rs](1551_math_sorting_optimized.rs) | Rust 1.75 x64 | math, sorting | O(M log M·W) time; O(MW) space | AC | 0.015 s | 100 KB | 11342378 |
