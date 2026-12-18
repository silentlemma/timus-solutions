# 1901. Space Elevators

[Timus 1901](https://acm.timus.ru/problem.aspx?space=1&num=1901) · difficulty 524 · greedy

Original problem by Alex Samsonov, from Ural Championship 2012.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Choose an order for n positive weights. A two-seat elevator processes
the queue as follows. If its first two waiting values sum to at most
s, they share a trip. Otherwise the first goes alone and the second
remains at the front. A final value goes alone.

Maximize the number of trips and print a queue attaining it. Each
weight individually fits. The limits are 1 second and 64 MB.

## Input

The first line contains n and s, with 1 ≤ n ≤ 100 000 and
1 ≤ s ≤ 10⁹. The next line contains n weights vᵢ, with 1 ≤ vᵢ ≤ s.

## Output

Print the maximum trip count on the first line and all n weights in a queue producing that count on the second. Preserve the input multiset, including repeated weights. Any optimal queue is accepted.

## Checking

The repository checker converts output tokens to integers, requires exactly n+1 of them, checks multiset equality including duplicates, and simulates the given boarding rules. The claimed count must equal that simulation and the FIRST token of the supplied reference answer. The checker does not itself optimize: the reference objective needs independent validation. Different optimal queues, whitespace layouts and numeric spellings such as leading zeros are accepted. Requested presentation remains count on the first line and the queue on the second.

## Examples

### Example 1

Input:

```
9 10
1 1 2 2 3 4 7 8 9
```

Output:

```
7
1 1 2 2 3 9 4 8 7
```

## Solution

Sort the weights and keep two ends. If minimum + maximum > s, append
minimum, maximum and remove both, adding two trips. The maximum is
also incompatible with the next remaining minimum, so both really
depart alone. Otherwise append the two smallest values as one trip.
An odd final value contributes one trip.

Here is an exchange proof for the second choice and the optimal bound
for the first. Call a sum greater than s incompatible. A queue with
q shared trips has n − q trips.

An optimal queue can be put in canonical form: its 2q smallest values
are paired at the beginning, and its remaining values follow a path
of incompatible neighbors. Moreover, all those 2q small values are
mutually compatible. To prove this, mark the second member of every
shared trip. Adjacent unmarked positions are incompatible. Move the
q smallest weights into the marked positions; unmarked weights only
increase, preserving their incompatible runs. Thus the largest n − q
weights have a cover of at most q + 1 incompatible paths.

A neighbor of the minimum in this graph is incompatible with every
other vertex. Deleting the minimum reduces a cover of several paths
by one: its universal neighbor joins another path, or its two universal
neighbors splice another path in its place. With one path, simply
bypass the minimum. Delete the q smallest unmarked values this way;
the largest n − 2q form one path, possibly empty.

Any 2r smallest values, r ≤ q, admit r compatible pairs: take r
original pairs and replace their sorted participants by the globally
smaller values. If the largest two among the first 2q were incompatible,
prefix them to the tail path and pair the first 2q − 2. This would use
only q − 1 shared trips, a contradiction. Hence the small prefix is
mutually compatible, proving the canonical form.

When minimum + maximum ≤ s, the minimum is compatible with everyone.
For at least two values, an all-singleton queue is therefore impossible,
so q ≥ 1. The canonical optimum starts with the two smallest paired.
Removing this complete trip leaves an optimal subproblem.

When minimum + maximum > s, prefixing them gives two single trips.
For the matching upper bound, consider a canonical optimum. If q > 0,
remove the minimum from its paired prefix and the maximum from its tail.
Keep q − 1 small pairs. Place the freed small value between the at-most-
two remaining tail paths. At most one new pair forms at these boundaries:
once that value pairs on one side it cannot pair again. The remainder
uses at most q pairs, losing at most two trips.

If q = 0, deleting the extremes from its incompatible path leaves at
most three pieces. The minimum's surviving neighbors are universal
endpoints: use them to join these pieces into one path. If the extremes
were adjacent, one universal endpoint suffices. Endpoint and empty
cases are immediate. The remainder still uses only single trips.
Thus both greedy choices preserve an optimum.

With an O(n log n) comparison sort, the algorithm takes O(n log n) time and an O(n) scan; the values and constructed queue occupy O(n). The Java 8 library-sort qualification and complete-input storage are described in the language notes.

The own example uses [1,1], [2,2], [3], [9], [4], [8], [7]: seven trips. The independent lower-bound criterion below rules out at most one shared trip: for q=1 and i=2, x[4]+x[8]=2+8=10 is not incompatible. The displayed queue uses two shared trips and attains 9−2=7.

Pitfalls:

- equality with s means a shared trip;
- after emitting two incompatible extremes, both must depart alone;
- the objective is the maximum, not the usual minimum number of trips;
- duplicate weights must appear with their original multiplicities.

Independent verification uses a subset/pending-passenger DP that chooses every possible next person on small inputs, and a separate threshold-graph path certificate for large inputs. For sorted values x, the tail after removing 2q smallest has an incompatible Hamiltonian path exactly when x[2q+i]+x[n−i+1]>s for all i up to half the tail (indices here are one-based). The least feasible q gives n−q trips; a failed inequality for q−1 supplies a lower-bound obstruction. This validates the count without repeating the source greedy choices. The reconstructed queue is separately checked by direct boarding simulation and multiset equality.

## Optimized solutions

Rust retains the sorted two-pointer greedy and its original exchange argument. If the smallest and largest remaining values cannot share the lift, emit them and count two trips; otherwise emit the two smallest and count one. A final employee takes one trip. First run the choices without emitting to obtain the trip count, then repeat the O(n) scan while streaming the queue. This adds one linear scan and removes the separate n-element recovered queue. Fixed input and output buffers use 4096 and 8192 bytes. Values are parsed and formatted as decimal digits. Values and capacity≤10⁹ make a pair sum≤2·10⁹ safe in u32. The only large array is the sorted values; total time O(n log n), storage O(n). All simple programs remain; the other four families reuse admitted bases.

The existing C++, Go, Java and Python bases already provide qualifying implementations and are reused without identical copies. C++/Java pass ordinary rank, Python passes an explicitly different-interpreter family comparison, and Go passes the mandatory one-rival exact-compiler reference comparison below. They do not all use ordinary top-ten/top-15% admission. The Java/Python stars are removed because both have verified passing assessments; simple-source status alone is not the reason.

## Language notes

The five base sources sort once and store a separate recovered queue. Go/Python/Rust also retain whole input bytes/tokens/String: with L input bytes their conservative total space is O(L+n), not merely the queue's O(n). C++/Java stream input and use O(n) working/output storage; Java buffers input in 65536 bytes and builds output text. Compact Rust reads 4096-byte blocks, drops the input wrapper, sorts one Vec<u32>, counts with a no-output scan, then repeats the scan while writing through 8192 bytes. It has no n-element recovered queue and uses O(n) space. Both Rust Accepted times are 0.031 s; memory 2108→588 KB is the observed tradeoff, not a claim of measured time gain.

All weights/capacity ≤10⁹, pair sums ≤2·10⁹ and trips≤100000 fit the source signed-32/u32 types. Compact output reserves 12 bytes before a number: at most one separator, ten digits and a later newline fit. Mid-line flush preserves the next separator; newline resets the first-token state. Final output is explicitly flushed. The input accumulator survives a 4096-byte split and EOF, including decimal leading zeros. All large queue/output fixtures cross buffer boundaries.

The Java row uses [Java 8 Arrays.sort(int[])](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-int:A-), whose implementation note describes dual-pivot quicksort and performance on many datasets, not an unconditional O(n log n) worst-case promise. Its table therefore labels that time typical and gives a conservative O(n²) upper bound. This qualifies the library dependency; the greedy after sorting remains linear. Other comparison-sort ports keep the stated O(n log n) bound. Including scanning adds O(L).

Under the [shared policy](../../RATING_CRITERIA.md), all families use top ten or top 15%, except 1–10 exact-compiler rivals replace ranks with a selected-reference test. Exclude foreign sub-0.015 s results first. Own memory strictly below 1024 KB excludes memory; otherwise compare both metrics. There is no separate first-place language target or 30% improvement waiver.

The complete saved C++ cohort has 26 current rivals: time 1/27, memory 3/27 passes. Java has 21: 1/22 and 3/22 passes. Python has no exact CPython 3.12 rival but five current PyPy 3.10 entries: ordinary family ranks 6/6 time and 1/6 memory pass top ten; this is an explicit different-interpreter comparison, not an exact-compiler sparse override. Their memory values exceed 1024 KB, so both metrics matter. Go has ONE exact rival #10802823 at 0.093 s / 11260 KB. The time allowance is 0.109 s (larger than 15%), memory limit 12949 KB; our 0.046 s / 5640 KB passes both. Descriptive ranks 1/2 do not replace that override. Rust has no current rival and explicitly falls back to one Rust 1.58 entry. Both times rank 1/2 and pass ordinary top ten; the 2108 KB base compares both metrics, while compact 588 KB compares only time. No qualitative exception is used. These are saved positions; every Accepted compiler/ID/time/memory pair and all six source bytes remain unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1901_greedy.cpp](1901_greedy.cpp) | G++ 13.2 x64 | greedy | O(L + n log n) time; O(n) space | AC | 0.031 s | 1200 KB | 11328318 |
| [1901_greedy.go](1901_greedy.go) | Go 1.14 x64 | greedy | O(L + n log n) time; O(L + n) total space | AC | 0.046 s | 5640 KB | 11291215 |
| [1901_greedy.java](1901_greedy.java) | Java 1.8 | greedy | O(L + n log n) typical; O(L + n^2) conservative upper; O(n) space | AC | 0.125 s | 6444 KB | 11291218 |
| [1901_greedy.py](1901_greedy.py) | Python 3.12 x64 | greedy | O(L + n log n) time; O(L + n) total space | AC | 0.281 s | 11644 KB | 11291216 |
| [1901_greedy.rs](1901_greedy.rs) | Rust 1.75 x64 | greedy | O(L + n log n) time; O(L + n) total space | AC | 0.031 s | 2108 KB | 11291219 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1901_greedy_optimized.rs](1901_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(L + n log n) time; O(n) space | AC | 0.031 s | 588 KB | 11315515 |
