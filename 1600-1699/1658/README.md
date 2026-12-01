# 1658. Sum of Digits

[Timus 1658](https://acm.timus.ru/problem.aspx?space=1&num=1658) · difficulty 203 · dp

Original problem by Vladimir Yakovlev (idea by Stanislav Vasilyev), from the NEERC 2008 Eastern Subregional Quarterfinal.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

For each of t queries, given the sum s₁ of the digits of a positive
integer and the sum s₂ of their squares, print the smallest such integer,
or `No solution` if there is none with at most 100 digits.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

The first line is the query count t, at most 10000. Each of the next t lines gives two integers s₁ and s₂, 1≤s₁,s₂≤10000. Each output query asks for a positive integer with at most K=100 decimal digits.

## Output

The smallest number for each query, or `No solution`.

## Checking

The repository uses `judging: tokens`: the exact smallest decimal number, or the two case-sensitive tokens `No solution`, for every query in order. Whitespace and line layout are ignored; leading zeros, a different valid number, wrong case, extra or missing tokens fail. The required minimum first minimizes digit count and then lexicographic order. Test 09 retains the published sample; the displayed example also distinguishes 144 from the same-length alternative 225. An independent small-sum oracle enumerates nonzero digit multiplicities and directly minimizes (length,sorted string), not either DP recurrence. gen 4 really uses mode 2; direct reproduction found both single-digit sums and long-number origins, so its original concrete distribution note is supported, without a specially forced mixture.

## Examples

### Example 1

Input:

```
5
9 33
4 8
2 3
3 5
8 16
```

Output:

```
144
22
No solution
12
2222
```

## Solution

The smallest number has the fewest digits, and among those it is the
smallest string. It never contains a zero: a zero adds a digit without
changing either sum, so it would not be shortest. With at most 100
digits the sums stay within 900 and 8100, so larger queries have no
answer.

Except in Python, a table of the fewest nonzero digits for every pair (s₁, s₂) up to
900 × 8100 comes from one pass over the table: each cell is one more
than the best cell reached by taking away a digit d and d². The answer
is then built greedily: the first digit is the smallest d after which
the rest still needs exactly one digit fewer, and so on. The digits come
out sorted, so each search can start from the previous digit.
`O(S₁ · S₂ · 9)` for the table, `O(100)` per query.

Pitfalls:

- the table has 7.3 million cells, so it is kept in bytes;
- a sum of squares below the sum of digits, or above nine times it, is
  impossible; the table handles that with no special case;
- s₁ = 900 with s₂ = 8100 is a hundred nines, one digit more is already
  too long (test 02).

Local verification uses direct digit-multiplicity enumeration for small sums and independently proved equal-digit/length boundaries; complete programs are compared with those exact minima. This is correctness evidence, not new judge performance.

Teaching Python `1658_dp.py` uses exact-length reachability bitsets, not the byte-valued minimum-count rectangle. reach[k][s₁] has bit s₂ set exactly when k digits from 1..9 realize both sums; initialize reach[0][0]=1. For each possible last digit d, shift reach[k−1][s₁−d] by d² and OR it into the destination. The previous length layer is already complete, proving the invariant. For a query, scan k=1..K for the first reachable length, then choose the smallest digit whose residual state is reachable with one fewer digit. Reordering does not alter either sum, so the minimum string is nondecreasing and the digit search need never move backwards.

Define D=9, S₁=9 K, S₂=81 K, T queries, I input bytes and B output bytes. Let R₀=Σ(k=0..K)(9 k+1) be the number of allocated teaching bitsets, and W₀ their maximum length in fixed-size internal integer limbs. A Python shift/OR or shift-based membership test is not constant-time: worst-case O(W₀). Thus teaching preprocessing is O(DR₀W₀), query work O(T(K+D)W₀), plus O(I+B). It retains O(R₀W₀) limb storage plus input/query/output records and strings. Here R₀=45551 and bit length≤8101; this is different from an explicit K·S₁·S₂ byte-cell table. The compiled teaching versions keep their rectangular byte table, O(D·S₁·S₂+TK) time and O(S₁·S₂) table bytes plus I/O storage.

## Optimized solutions

C++/Go/Java/Rust byte alternatives compress each digit-sum row using b=(s₂−s₁)/2. Parity is necessary because d²≡d mod 2. For sum s₁, balancing K slots (zero padding allowed for bounds) gives the smallest possible square sum; packing nines and one remainder gives the largest. Keep the whole interval between these bounds, including unreachable interior holes, which retain sentinel K+1=101. This is a bounding strip, not a list of only reachable states. Predecessor rows have smaller s₁, and intersecting the translated intervals preserves every valid digit transition. Removing padding zeros gives the same nonzero-digit problem. With C stored byte cells, construction takes O(DC), reconstruction O(TK); arrays of row bounds/offsets and I/O/output add storage beyond O(C).

`1658_bitmask_dp.py` instead indexes exact length k and extra=s₁−k, using b and a normalized bitset. The minimum b for that row is attained by balanced digit increments; lower[k][extra] stores it. Subtract this minimum from all bit positions, so transition shifts are previous_lower+d(d−1)/2−current_lower and are nonnegative: the current balanced minimum cannot exceed any valid predecessor plus appended digit. No feasible bit is discarded. Scan lengths starting at the exact integer bounds ceil(s₁/9) and ceil(s₁²/s₂), then greedily reconstruct with the same shifted-bit test. Duplicate queries reuse a cache.

Let R=Σ(k=0..K)(8 k+1)=40501 normalized bitsets, and W be the maximum limb length involved in their shifts/OR/membership operations. Worst-case preprocessing is O(DRW), query work O(T(K+D)W), plus O(I+B). Space is O(RW+R+TK+I+B), including lower bounds, cache/answer strings and retained input/output. The O(9 C+TK) byte-cell bound does not describe this Python program. Integer arithmetic is exact, but wide shifts are still proportional to integer length. No precomputed answer table is introduced. With D=9, the normalized bit length is at most 8K+1=801: for fixed increments x∈[0,8] of mean μ, the difference between maximum and minimum Σx² is at most k·μ·(8−μ)≤16k, and b=(Σx²+extra)/2. At k=100 and extra=400 this bound is attained. For internal limb width w bits, W≤ceil(801/w), versus W₀≤ceil(8101/w) for teaching bitsets.

- `1658_dp_optimized.cpp`: 0.046 s / 3292 KB; base `1658_dp.cpp`: 0.125 s / 9572 KB; relative change: time -63.2%, memory -65.6%.
- `1658_dp_optimized.go`: 0.062 s / 4488 KB; base `1658_dp.go`: 0.203 s / 12960 KB; relative change: time -69.5%, memory -65.4%.
- `1658_dp_optimized.java`: 0.156 s / 9148 KB; base `1658_dp.java`: 0.265 s / 14280 KB; relative change: time -41.1%, memory -35.9%.
- `1658_bitmask_dp.py`: 1.031 s / 12680 KB; base `1658_dp.py`: 1.578 s / 23432 KB; relative change: time -34.7%, memory -45.9%.
- `1658_dp_optimized.rs`: 0.031 s / 2800 KB; base `1658_dp.rs`: 0.156 s / 9532 KB; relative change: time -80.1%, memory -70.6%.

## Language notes

All families now use the common [rating criteria](../../RATING_CRITERIA.md), not separate first-place or 30% improvement rules. Every listed run is at least 1024 KB, so both time and memory matter here. Current coverage is supplied by the C++ compressed alternative; the other families have qualifying teaching sources and qualifying alternatives. Teaching C++ is retained for clarity/correctness despite its numerical miss. Go has one exact-version reference #10214999 at 0.281 s / 23468 KB (limits 0.32315 s / 26988.20 KB); both Go pairs pass. Rust has two exact-version rivals and selects the second #10810491 at 0.218 s / 14912 KB (limits 0.25070 s / 17148.80 KB); both Rust pairs pass. There are no empty-sample admissions. The old report below preserves historical measurements and then-recorded mappings, not current policy.

C++/Go/Java/Rust teaching tables use one byte per cell; Java interprets its 255 sentinel unsigned before adding, while compressed Java uses positive sentinel 101. Teaching Python stores exact-length raw bitsets; normalized Python additionally stores lower-bound arrays and a duplicate-query cache. Python/Rust keep raw input or parsed tokens, and several versions accumulate the complete output. These costs are in addition to DP cells/limbs. Meaningful simple versions, all ten sources, comments and paired Accepted/compiler/time/memory values remain unchanged.

### Historical snapshot: 1–2 November 2026

The old report used top-ten/top-15%-both-metrics for C++ and first place for the other families, with empty samples called formal coverage. Those rules are obsolete. Its measurements and then-recorded covering sources are preserved below solely as history.

- C++: preferred teaching base `1658_dp.cpp`; covering source `1658_dp_optimized.cpp`; time/memory places 5/3, other-author entries 87/87.

- Go: preferred teaching base `1658_dp.go`; covering source `1658_dp.go`; time/memory places 1/1, other-author entries 0/0.

- Java: preferred teaching base `1658_dp.java`; covering source `1658_dp.java`; time/memory places 1/1, other-author entries 2/2.

- Python/PyPy: preferred teaching base `1658_dp.py`; covering source `1658_bitmask_dp.py`; time/memory places 2/1, other-author entries 2/2.

- Rust: preferred teaching base `1658_dp.rs`; covering source `1658_dp_optimized.rs`; time/memory places 1/1, other-author entries 2/2.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1658_dp.cpp](1658_dp.cpp) | G++ 13.2 x64 | dp | O(S₁ · S₂ · 9) | AC | 0.125 s | 9572 KB | 11308834 |
| [1658_dp.go](1658_dp.go) | Go 1.14 x64 | dp | O(S₁ · S₂ · 9) | AC | 0.203 s | 12960 KB | 11288594 |
| [1658_dp.java](1658_dp.java) | Java 1.8 | dp | O(S₁ · S₂ · 9) | AC | 0.265 s | 14280 KB | 11308836 |
| [1658_dp.py](1658_dp.py) | Python 3.12 x64 | dp | O(9 R0 W0 + T(K+9)W0 + I+B) limb ops; O(R0 W0+TK+I+B) space | AC | 1.578 s | 23432 KB | 11288595 |
| [1658_dp.rs](1658_dp.rs) | Rust 1.75 x64 | dp | O(S₁ · S₂ · 9) | AC | 0.156 s | 9532 KB | 11308837 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1658_dp_optimized.cpp](1658_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(9C+TK) | AC | 0.046 s | 3292 KB | 11308098 |
| [1658_dp_optimized.go](1658_dp_optimized.go) | Go 1.14 x64 | dp | O(9C+TK) | AC | 0.062 s | 4488 KB | 11308100 |
| [1658_dp_optimized.java](1658_dp_optimized.java) | Java 1.8 | dp | O(9C+TK) | AC | 0.156 s | 9148 KB | 11308105 |
| [1658_bitmask_dp.py](1658_bitmask_dp.py) | Python 3.12 x64 | bitmask, dp | O(9 R W + T(K+9)W + I+B) limb ops; O(RW+R+TK+I+B) space | AC | 1.031 s | 12680 KB | 11308153 |
| [1658_dp_optimized.rs](1658_dp_optimized.rs) | Rust 1.75 x64 | dp | O(9C+TK) | AC | 0.031 s | 2800 KB | 11308108 |
