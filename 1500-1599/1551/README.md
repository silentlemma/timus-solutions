# 1551. Sumo Tournament

[Timus 1551](https://acm.timus.ru/problem.aspx?space=1&num=1551) · difficulty 257 · math, sorting

Original problem by Sergey Pupyrev, from the Eleventh Ural Collegiate Team Programming Championship, Ekaterinburg, April 21, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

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

Repository tests compare the complete output after stripping trailing whitespace only. Print the required integer answer(s) in order, each on its own line. Leading whitespace, internal spacing changes and extra tokens remain significant.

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
from zero until 2ᵏ ≥ c; output N − k. An exhaustive bracket-and-outcome
oracle agreed on all 29 multiplicity patterns for N ≤ 3 and 1,200 random
inputs. `O(2ᴺ log 2ᴺ)` for counting.

Pitfalls:

- a single prefecture leaves no safe round (tests 02, 04);
- c = 4 needs only two unsafe rounds, c = 5 three (tests 06, 07);
- prefectures are compared as written, so Tokyo and tokyo differ
  (test 08).
- wrestler names do not affect the counts; both fields must still use
  1–30 Latin letters, without numeric suffixes (tests 04–07).

Let M = 2^N, U the distinct prefectures and L ≤ 30 the maximum field length. C++ ordered-map counting takes O(ML log(U+1)) time; hash counting in Go, Java, Python and Rust is expected O(ML), plus O(I) to read I input bytes. Frequency storage is O(UL). Python and simple Rust also retain the complete input and token references: O(I+M) extra storage. The separate sorting implementations retain O(ML) key data and O(M) references; their O(M log M) comparisons inspect at most L characters. The scalar ceiling-log computation uses O(1) state. The construction in the proof uses 2^k blocks of size 2^(N-k), not k blocks.

## Optimized solutions

`1551_math_sorting.rs`. Keep the maximum-prefecture-frequency bound and the same ceil-log₂ round formula. Instead of allocating a HashMap key per prefecture, sort fixed zero-padded 30-byte keys and scan equal runs; ignore wrestler names while reading. Latin names of length 1…30 make zero padding unambiguous, including prefix names; P≤1024 permits u16 counts. O(P log P·L) time and O(PL) space, L=30. This sorting algorithm has a separate filename; preserve the clear hash-counting source.

Compared with `1551_math.rs`: time 0.046 s → 0.031 s; memory 576 KB → 104 KB.

The answer still depends only on the largest prefecture frequency c: `N−ceil(log2 c)`. The compact C++/Java variants discard wrestler names while reading and update the maximum frequency immediately. C++ retains its ordered map; Java uses a hash map with bounded byte input. Python instead keeps only prefecture strings, sorts them and takes the longest equal run. Equal prefecture names form exactly one contiguous block, so its length is the same frequency. This removes the Counter import, retained wrestler tokens and a separate hash-table entry per prefecture. Python trades expected-linear hashing for `O(M log M)` sorting, `M=2^N`, while reducing actual memory; it does not claim faster time. Case-sensitive full strings are compared, with no collision-prone fingerprints. `bit_length(c−1)` computes the exact ceiling. All simple versions remain, including the direct Counter version.

- `1551_math_optimized.cpp`: 0.015 s / 308 KB; base `1551_math.cpp`: 0.015 s / 544 KB; relative change: time -0.0%, memory -43.4%.
- `1551_math_optimized.java`: 0.093 s / 568 KB; base `1551_math.java`: 0.156 s / 3280 KB; relative change: time -40.4%, memory -82.7%.
- `1551_math_sorting.py`: 0.093 s / 464 KB; base `1551_math.py`: 0.062 s / 696 KB; relative change: time +50.0%, memory -33.3%.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

The five simple 1551_math sources have corrected construction comments: k = ceil(log2 c) unsafe rounds correspond to 2^k top-level blocks. Executable statements are unchanged. Their table measurements and submission IDs still belong to the preceding Accepted snapshots; these five exact comment revisions need new Accepted receipts. Distinct C++/Java/Rust files remain unchanged; Go and the qualifying simple Python await revalidation of these bytes. The distinct Python sorting file retains its missed-time marker, and its metrics are not transferred from the base. Current Go and Rust comparisons have eligible numerical evidence, including the explicit same-family compiler fallback for Rust; no peerless rank is invented.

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
| [1551_math_optimized.java](1551_math_optimized.java) | Java 1.8 | math | O(M) expected frequency work, M=2^N | AC | 0.093 s | 568 KB | 11309256 |
| [1551_math_sorting.py](1551_math_sorting.py) \* | Python 3.12 x64 | math, sorting | O(M log M) time; O(M) strings | AC | 0.093 s | 464 KB | 11309558 |
| [1551_math_sorting.rs](1551_math_sorting.rs) | Rust 1.75 x64 | math, sorting | O(P log P·L) time; O(PL) space | AC | 0.031 s | 104 KB | 11325708 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
