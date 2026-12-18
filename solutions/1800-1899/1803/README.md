# 1803. The Czechs' Rifles

[Timus 1803](https://acm.timus.ru/problem.aspx?space=1&num=1803) · difficulty 716 · math

Original problem by Viktor Kamashev, from the NEERC 2010 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Rifle i costs the i-th Fibonacci number of roubles (1, 1, 2, 3, …).
Notes are worth the powers of k, and every rifle is paid with the
fewest notes. Order the rifles by the number of notes paid, breaking
ties by the rifle number.

Time limit: 3.0 seconds. Memory limit: 64 MB.

## Input

k and n (2 ≤ k ≤ 10, 3 ≤ n ≤ 50000).

## Output

The rifle numbers in the required order.

## Checking

Repository tests compare whitespace-separated tokens literally. Output must be exactly the permutation of 1..n sorted by (minimum banknote count, rifle index), with no count header. Token order and spelling matter; whitespace and line wrapping do not. Equal costs must keep increasing indices.

## Examples

### Example 1

Input:

```
3 8
```

Output:

```
1 2 4 3 5 7 8 6
```

## Solution

Replacing k notes of value k^j with one of value k^(j+1) preserves the price and reduces the note count by k−1. Repeating until every multiplicity is below k yields the unique base-k representation. Therefore its digit sum is attainable and no representation uses fewer notes. Compute these sums for F1=F2=1, Fi=F(i−1)+F(i−2), then order by (sum,index).

The four compiled teaching sources keep two Fibonacci numbers in limbs of base B=k^m, the largest power not exceeding1000000, and precompute sum[v]=sum[v/k]+v%k for 0≤v<B. Add limbs with a carry and accumulate their cached digit sums; leading zero limbs do not change the result. C++ and Rust sort indices stably, Go uses SliceStable, and Java ALREADY uses stable counting sort in its teaching version. Counting sort is not an algorithm introduced only by compact Java.

Python teaching uses ordinary big-integer Fibonacci plus bit_count for k=2. Otherwise each base-k digit occupies four bits. One operand stores digit+bias, bias=16−k; overflow of a field then coincides with a base-k carry. XOR of operands and sum identifies the fields that carried; adding their bias restores the invariant. A leading biased zero prevents lost carries. The unbiased result is measured by four weighted bit-plane counts. All operations are exact integer operations, without converting large Fibonacci numbers to text.

In the own example k=3,n=8, prices1,1,2,3,5,8,13,21 have ternary sums1,1,2,1,3,4,3,3, giving indices1,2,4,3,5,7,8,6. This tests the early carry and increasing-index ties.

For complexity let L=O(n/log B) be the largest limb count, T the lookup entries actually allocated, and S the maximum note count. Compiled recurrence work is O(nL), with O(T) initialization and two O(L) limb arrays. Costs/indices require O(n) words; counting-sort frequencies need O(S), and S≤(k−1)n≤9n because Fi<2^i≤k^i. Thus Java uses O(T+nL+n+S) time/O(T+n+S) words; other comparison-sorted versions use O(T+nL+n log n)/O(T+n) words. Pinned Go1.14 stable sorting permits O(n log²n) swaps, included for the teaching Go row. Teaching Java reserves two n-entry limb arrays; compact Java reduces their capacity to ceil(n/floor(log2 B)), a safe bound from Fn<2^n.

Python does NOT perform arbitrary-width arithmetic in constant time. With machine limb width W, additions, masks and population counts on O(n)-bit integers cost O(ceil(n/W)); n recurrences give O(n²/W) limb work plus ordering. The O(n²) table bound is a coarse fixed-W bound. Only a constant number of O(n)-bit Fibonacci/mask integers are live, together with O(n) bounded cost/index objects and output strings, not n full Fibonacci values. Both Python sources and the two read_to_string Rust sources additionally retain O(I) physical input; output length D is O(n) under the five-digit index bound. The newer Rust native reader avoids full-input retention. Table space counts structural words/bits; add physical input/output storage where retained.

Independent tests compute all50000 digit sums for every radix using a separate one-base-k-digit-per-byte oracle, with no limb tables, bit planes or carry-count shortcut. Ordinary Python integers and repeated divmod cross-check small prefixes; every stored/generated full-program answer is then checked against those independent costs.

## Optimized solutions

Go compact replaces fmt input with ScanWords and buffered output. Radices2/4/8 use60-bit limbs and weighted bit-plane population counts; ordinary radices keep B≤1000000 but store cached sums in bytes. It encodes (cost,index) as cost*n+i and sorts those keys with sort.Ints, then decodes key%n+1, rather than stable-sorting a separate index array. Since cost≤9n, keys are below 9n²+n≤22500050000 and fit the specified Go x64 int; do not assume signed32. Output is streamed instead of building all decimal strings and joining them.

Java compact uses BufferedInputStream and a direct decimal parser instead of Scanner. Both teaching and compact Java use stable counting sort; compact changes limb storage to long arrays sized by ceil(n/floor(log2 B)), uses byte lookup for ordinary radices and60-bit weighted popcount for2/4/8, and still builds a StringBuilder. Ordinary cache sums are at most54 for the selected B, so even Java's signed byte remains nonnegative. A60-bit sum is below2^61 and fits signed long. The recorded compact run0.89s/3796KB is lighter but SLOWER than teaching0.562s/9876KB; it is not described as a speedup.

C++ compact specializes the radix at compile time. Ordinary B≤1000000 limbs are split into two blocks whose digit-sum table has T≤4096 bytes; block²≥B ensures both lookups are valid. For2/4/8,60-bit limbs use weighted bit planes with a CPU-checked hardware POPCNT path and software fallback. Unsigned high-bit borrow normalization is valid because B is below half the unsigned range and each intermediate sum is below2B. Sorting explicitly breaks ties by index, and an8192-byte output buffer streams identifiers.

Rust older compact uses the same60-bit power-of-two path and ordinary byte table with cap1000000; it retains an input String and sorts explicit (cost,index) keys before buffered output. Newer1803_math_implementation_optimized.rs lowers only the ordinary cap to200000, trading more limbs for a smaller table. It reads through a4096-byte native refill buffer; both bounded tokens fit the32-byte inline word, and it flushes Rust output before returning from its C entry. Costs and tie rules are unchanged. The older compact is preserved as a distinct Accepted alternative.

Python compact handles ALL radices2/4/8 with ordinary Fibonacci integers and weighted popcounts. For other radices it retains four-bit biased addition but updates the note count by s(a+b)=s(a)+s(b)−(k−1)·number_of_carries instead of recomputing four full bit planes. It sorts unique cost*n+i keys, retaining stable index order without a duplicate source. Its selected pair is 1.062 s / 29780 KB, versus teaching1.687s/26824KB; memory rises while recorded time falls.

All eleven source files, teaching versions and substantive comments are unchanged. Selected pairs remain C++#11326993,0.171s/620KB versus base#11321959,0.375s/4728KB (earlier C++#11320151,0.14s/1380KB is separate); Go#11322008,0.312s/2564KB versus#11322289,0.609s/12108KB; Java#11322348,0.89s/3796KB versus#11321967,0.562s/9876KB; Python#11320239,1.062s/29780KB versus#11322290,1.687s/26824KB; Rust older#11320179,0.187s/1420KB and newer#11328979,0.125s/732KB versus base#11321960,0.359s/6884KB. Do not combine time and memory from different runs.

## Language notes

Shared [criteria](../../RATING_CRITERIA.md) use top10 OR top15%, time alone below1024KB, and the prescribed exact-compiler sparse comparison at1–10 rivals with max(relative,one-tick) time allowance. Foreign times below0.015s are excluded. The following are cached cohorts; no improvement-only admission or fabricated empty rank is used.

C++ has44 current peers: compact time10/45 passes alone at620KB, base time17/45 and memory31/45 do not qualify. Go has TWO exact peers: second#10979556,2.859s/19848KB gives caps3.28785s/22825.20KB, admitting both base and compact in BOTH metrics. Java has SIX exact peers: third#6770360,1.528s/7544KB gives caps1.75720s/8675.60KB. Base memory9876KB fails; compact0.89s/3796KB passes both despite its slower recorded time.

Python has five current-family peers, ALL PyPy, and zero exact CPython peers. Ordinary family ranks apply instead of a sparse exact-compiler reference: teaching time3/6,memory4/6 and compact3/6,5/6 both pass top10. This is numeric family evidence, not an empty cohort. Rust has SEVEN exact peers: third#10862616,0.187s/1064KB gives caps0.21505s/1223.60KB. Teaching0.359s/6884KB fails; older compact0.187s/1420KB fails MEMORY and retains its star. Newer0.125s/732KB passes time alone below1024KB and supplies fast Rust coverage. Simple sources need correctness, and all are retained.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1803_math.cpp](1803_math.cpp) | G++ 13.2 x64 | math | O(B+n²/log B+n log n) time; O(B+n) space | AC | 0.375 s | 4728 KB | 11321959 |
| [1803_math.go](1803_math.go) | Go 1.14 x64 | math | O(B+n²/log B+n log² n) time; O(B+n) space | AC | 0.609 s | 12108 KB | 11322289 |
| [1803_math.java](1803_math.java) | Java 1.8 | math | O(B+n²/log B+n+S) time; O(B+n+S) space | AC | 0.562 s | 9876 KB | 11321967 |
| [1803_math.py](1803_math.py) | Python 3.12 x64 | math | O(n^2) | AC | 1.687 s | 26824 KB | 11322290 |
| [1803_math.rs](1803_math.rs) | Rust 1.75 x64 | math | O(B+n²/log B+n log n) time; O(B+n) space | AC | 0.359 s | 6884 KB | 11321960 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1803_math_optimized.cpp](1803_math_optimized.cpp) | G++ 13.2 x64 | math | O(T+n²/log B+n log n) time; O(T+n) space | AC | 0.171 s | 620 KB | 11326993 |
| [1803_math_optimized.rs](1803_math_optimized.rs) \* | Rust 1.75 x64 | math | O(T+n²/log B+n log n) time; O(T+n) space | AC | 0.187 s | 1420 KB | 11320179 |
| [1803_math_optimized.py](1803_math_optimized.py) | Python 3.12 x64 | math | O(n^2) | AC | 1.062 s | 29780 KB | 11320239 |
| [1803_math_optimized.go](1803_math_optimized.go) | Go 1.14 x64 | math | O(T+n²/log B+n log n) time; O(T+n) space | AC | 0.312 s | 2564 KB | 11322008 |
| [1803_math_optimized.java](1803_math_optimized.java) | Java 1.8 | math | O(T+n²/log B+n+S) time; O(T+n+S) space | AC | 0.89 s | 3796 KB | 11322348 |
| [1803_math_implementation_optimized.rs](1803_math_implementation_optimized.rs) | Rust 1.75 x64 | math, implementation | O(T+n²/log B+n log n) time; O(T+n) space | AC | 0.125 s | 732 KB | 11328979 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
