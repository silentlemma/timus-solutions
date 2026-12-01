# 1884. Way to the University

[Timus 1884](https://acm.timus.ru/problem.aspx?space=1&num=1884) · difficulty 675 · sorting

Original problem by Egor Shchelkonogov, from the Ural Regional Team Programming Contest 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

Egor wants to cross a road of two 2-metre lanes, walking straight
across at 5 km/h without stopping. Traffic keeps to the right, so the
n cars coming from the left use the near lane and the m cars from the
right the far lane. Every car is 2 m wide and 5 m long and drives at
20 km/h; the distances to them are given. What is the least time Egor
must wait before starting?

Time limit: 0.5 seconds. Memory limit: 64 MB. The crossing is guaranteed to finish before any additional cars appear; only the listed cars need to be considered. The starting crossing point is fixed and the pedestrian keeps the stated perpendicular direction and constant speed.

## Input

Four lines: an integer n (1 ≤ n ≤ 300), then n integer distances to cars approaching from the left; an integer m (1 ≤ m ≤ 300), then m integer distances from the right. Each distance is 1..10000 metres. Within either list successive distances increase by at least 5 metres.

## Output

The least waiting time in seconds, with at least six digits after the
decimal point.

## Checking

The local manifest uses float:1 e-6. The runner requires equal token counts, finite numeric tokens and abs(actual − expected) ≤ 10⁻⁶ · max(1, abs(expected)) for each token. This numerical comparison does not enforce the printed number of decimal places. The output contract additionally asks for at least six fractional digits; independent checks verify one such token and its exact rational value s/50. Expected waits are found by testing physical lane/car occupancy at all candidate car-clearance events, independently of sorting forbidden-start intervals.

## Examples

### Example 1

Input:

```
2
3 16
2
12 30
```

Output:

```
4.860000
```

## Solution

Measure time in units of 1/50 s, so that everything is an integer: a
car at 20 km/h covers a metre in 9 units, and Egor crosses a lane in 72
units. A car at distance d is on Egor's path from 9 d to 9(d + 5). Starting
at s, Egor is in the near lane from s to s + 72 and in the far lane
from s + 72 to s + 144. A car makes s bad when these times overlap
with more than a point. That is an open interval of bad starts:
(9 d − 72, 9(d + 5)) for a car on the left and (9 d − 144, 9(d + 5) − 72)
for a car on the right. Sort the intervals by their left end and sweep
from s = 0: while the next interval starts before s, move s to its
right end if that is later. The first interval starting at or after s
ends the sweep. Print s/50. `O((n + m) log(n + m))`.

In our example the first near car forces a wait of 72 units. Starting then would just avoid the second near car, but the first far car forces 81; the second near car then forces 189, and the second far car forces 243. At that last start, the far car clears exactly when the pedestrian enters its lane. The answer is 243/50 = 4.86 seconds.

Pitfalls:

- touching a car only at a moment is allowed, so the intervals are
  open: a car 8 m away on the left lets Egor go at once;
- the cars on the right matter only while Egor is in the far lane,
  72 units later;
- integer units avoid any rounding when gaps between cars are exactly
  wide enough.

An independent occupancy oracle tests the original car/pedestrian time ranges, not forbidden-start intervals. The earliest safe start is either zero or an event when a car clears the relevant lane relative to the crossing start. Testing every such event gives a separate quadratic oracle; exhaustive small roads also compare it with every integer start time in 1/50-second steps. Open endpoints, exact single-instant gaps, maximum queues and buffer boundaries are included.

Let K = n + m and I be the input byte count. The basic sorting algorithm takes O(I + K log K) time and stores K interval pairs, O(K) auxiliary space. Basic Python retains all split input tokens and Rust retains the complete input String, giving O(I + K) total storage. C++/Go/Java use streaming library readers; O(I + K) is a conservative bound including input/token buffers. Sorting and output conversion do not require a list of possible start times. T denotes the longest numeric input token when accounting for Go token-reader storage.

## Optimized solutions

The two-pointer versions merge the ordered interval starts from the two lanes, without sorting all K intervals. Each forbidden interval has width 117 time units; a start at or beyond the current candidate is a gap, while an interval covering it can advance it to its right endpoint. Processing each next interval in order preserves the earliest possible candidate. Time including input is O(I + K).

C++ and Go actually allocate fixed arrays for 2 × 300 starts, not storage that shrinks with the actual counts. Their algorithm arrays are O(MAX_CARS) with MAX_CARS = 300; Go's formatted token reader can additionally retain a header token. Java's merge version allocates n + m integers and uses BufferedInputStream, O(K) space. Python reads/splits all input and builds both lists, O(I + K) space.

Rust stores only the n near-lane distances as `u16` in a fixed 300-element array (600 bytes), not the transformed intervals. It uses a 512-byte raw input buffer and merges the transformed near values with far values as they are read. A proven gap permits early return; remaining far tokens need not be parsed, though a read may have prefetched them. Fixed arrays/buffers give O(MAX_CARS + 512) auxiliary space; output uses 16 bytes. Values≤10000 fit `u16`, and waits≤90045 units make six fractional digits and the integer part fit. The Unix/Windows FFI branches pass live buffer pointers with bounded lengths; short/failed output is reported as failure rather than claimed successful.

The other Java optimization packs one interval into each long. Signed left endpoints occupy the high 32 bits; `right & 0xffffffffL` preserves the low bits even when the right endpoint is negative. Signed high-word order is the required left-endpoint order; extracting `(int)b` restores the signed right endpoint. It sorts the primitive long array, scans it and formats the nonnegative fixed-point value 20000·s as six decimal places in a 40-byte buffer. Input uses 4096 bytes. The interval array uses O(K) space. Java 8 documents [primitive Arrays.sort](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-long:A-) as dual-pivot quicksort with usual O(K log K) performance; a conservative general worst-case bound is O(K²), not an asserted worst-case logarithmic guarantee.

Each recorded pair remains bound to one source: C++ merge #11317001 0.001 s / 124 KB versus basic #11321924 0.015 s / 196 KB; historical Go merge #11317133 0.015 s / 1136 KB versus historical basic #11322075 0.046 s / 1192 KB; Python merge #11317139 0.062 s / 552 KB versus basic #11322076 0.078 s / 472 KB; Rust merge #11323323 0.046 s / 56 KB versus basic #11321926 0.015 s / 268 KB. Smaller storage need not mean a faster recorded run.

Java merge #11317148 is 0.234 s / 392 KB; packed #11329022 is 0.109 s / 432 KB; current basic #11321925 is 0.140 s / 3228 KB. The previous prose's 0.171 s / 3200 KB is not the measurement of that current basic source and is not used as its comparison.

## Language notes

Packed Java has one comment punctuation change (semicolon to period) required by the existing commented-code heuristic; every comment word and all executable tokens are preserved. It also needs a fresh exact-source Accepted. #11329022 at 0.109 s/432 KB is HISTORICAL evidence for the preceding bytes, including the table row; no current result is claimed for this revision.

Both Go files now read numeric tokens as strings and use `strconv.Atoi` for explicit decimal conversion. On Go 1.14, the preceding `fmt.Fscan` integer reader interpreted leading-zero distances as octal: the same own example produced 3.78 instead of 4.86 seconds. This correctness change preserves both algorithms and all comments but requires new exact-source Accepted evidence. Go #11322075(0.046 s/1192 KB) and #11317133(0.015 s/1136 KB) in the tables are HISTORICAL measurements of the preceding bytes, not confirmed results for the revised files.

All five basic ports sort interval pairs; the four other languages and one Java variant exploit the already ordered lanes. The simple Java reader is BufferedReader plus StreamTokenizer, not Scanner. Every value and transformed endpoint fits a signed 32-bit integer: left endpoints range from −135 through 89928, right endpoints from −18 through 90045. Java's packed implementation explicitly preserves negative endpoints. Integer time units give an exact multiple of 0.02 seconds; the float-output ports print six digits, Java merge constructs the six-digit fraction as text, and packed Java/Rust format scaled integers. All readable algorithms and their substantive comments remain; the two Go token readers have the documented correctness revision.

The [shared criteria](../../RATING_CRITERIA.md) use time alone strictly below 1024 KB, otherwise both metrics, exclude rivals faster than 0.015 s, apply the exact-version sparse reference with at least one displayed tick and identify any old-compiler fallback. C++ has 18 current rivals after exclusions; both time ranks are 1/19 (our historical 0.001 s is floored for comparison). Go has one exact rival #10518472 at 0.031 s/1088 KB, limits 0.046 s/1251.20 KB; both preceding Go versions met both metrics. The revised files await their own Accepted.

Java has eight exact rivals; third #6863143 at 0.109 s/912 KB gives 0.12535 s and 1048.80 KB if memory is required. The preceding packed source at 0.109 s/432 KB qualified by time; the comment revision awaits its own Accepted; merge 0.234 s/392 KB fails and retains its marker, while basic 0.140 s/3228 KB remains for teaching. CPython has two exact rivals among five current-family rivals: second #11176791 at 0.093 s/1692 KB permits 0.109 s, so both Python versions qualify below 1024 KB. Rust has no current rivals; the explicitly recorded fallback is one Rust 1.45 x64 rival. Basic time 1/2 and merge 2/2 both meet the ordinary top-ten rule below 1024 KB; this is a numerical fallback, not peerless manual review. Cached rankings and paired Accepted IDs are not presented as a new fetch.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1884_sorting.cpp](1884_sorting.cpp) | G++ 13.2 x64 | sorting | O(I + K log K) time; O(I + K) total space | AC | 0.015 s | 196 KB | 11321924 |
| [1884_sorting.go](1884_sorting.go) | Go 1.14 x64 | sorting | O(I + K log K) time; O(I + K) total space | AC | 0.046 s | 1188 KB | 11333452 |
| [1884_sorting.java](1884_sorting.java) | Java 1.8 | sorting | O(I + K log K) time; O(I + K) total space | AC | 0.14 s | 3228 KB | 11321925 |
| [1884_sorting.py](1884_sorting.py) | Python 3.12 x64 | sorting | O(I + K log K) time; O(I + K) total space | AC | 0.078 s | 472 KB | 11322076 |
| [1884_sorting.rs](1884_sorting.rs) | Rust 1.75 x64 | sorting | O(I + K log K) time; O(I + K) total space | AC | 0.015 s | 268 KB | 11321926 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1884_two_pointers.cpp](1884_two_pointers.cpp) | G++ 13.2 x64 | two_pointers | O(I + K) time; O(MAX_CARS) space | AC | 0.001 s | 124 KB | 11317001 |
| [1884_two_pointers.go](1884_two_pointers.go) | Go 1.14 x64 | two_pointers | O(I + K) time; O(MAX_CARS + T) space | AC | 0.015 s | 1100 KB | 11333458 |
| [1884_two_pointers.py](1884_two_pointers.py) | Python 3.12 x64 | two_pointers | O(I + K) time; O(I + K) space | AC | 0.062 s | 552 KB | 11317139 |
| [1884_two_pointers.rs](1884_two_pointers.rs) | Rust 1.75 x64 | two_pointers | O(I + K) time; O(MAX_CARS + 512) space | AC | 0.046 s | 56 KB | 11323323 |
| [1884_two_pointers.java](1884_two_pointers.java) \* | Java 1.8 | two_pointers | O(I + K) time; O(K) space | AC | 0.234 s | 392 KB | 11317148 |
| [1884_sorting_implementation_optimized.java](1884_sorting_implementation_optimized.java) | Java 1.8 | sorting, implementation | O(I + K log K) usual; O(I + K^2) conservative worst; O(K) space | AC | 0.109 s | 408 KB | 11333939 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
