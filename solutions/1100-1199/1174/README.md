# 1174. The position of a permutation in the adjacent-swap order

[Timus 1174](https://acm.timus.ru/problem.aspx?space=1&num=1174) · difficulty 716 · math

Original problem by Mugurel Ionut Andreica, from the Romanian Open Contest, December 2001; the generating program in the statement is based on programs by Frank Ruskey.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A given program lists all `N!` permutations of `1..N` (`1 ≤ N ≤ 100`),
starting with `1 2 … N` and each time swapping two neighbours. It does
this recursively: element `k` sweeps step by step across the arrangement
of the smaller elements, alternating its direction, and between its steps
the larger elements go through all their moves. Given a permutation, find
its line number in that list.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

First line: integer N, 1<=N<=100. Second line: N integers forming
a permutation of 1..N, each label occurring once.

## Output

The position, counted from 1; it can have over 150 digits.

## Checking

Compare the unique integer rank by whitespace-separated tokens
as in tests.json; reference: 1174_math.cpp. The repository example
is our own permutation of five labels. Its index was found by
directly executing the recursive adjacent-swap listing procedure,
independently of the rank recurrence.

## Examples

### Example 1

Input:

```
5
3 1 5 2 4
```

Output:

```
43
```

## Solution

Look only at the elements `1..k` and ignore the larger ones. Their
relative order changes only when element `k` or a smaller one moves, so
the list of these orders is the same list for `k` elements. In it,
element `k` makes one sweep of `k` positions for each order of `1..k−1`,
and the sweeps alternate: the first one goes from the right end to the
left, the next from the left to the right, and so on.

So if `rank(k−1)` is the 0-based position of the order of `1..k−1`, the
order of `1..k` sits in sweep number `rank(k−1)`, at offset `s` within it,
where `s` is the number of smaller elements to the left of `k` when the
sweep goes rightwards (odd sweeps), and `k − 1` minus that when it goes
leftwards (even sweeps). Then `rank(k) = rank(k−1)·k + s`, and the answer
is `rank(N) + 1`. `O(N²)` for the counts plus big-number steps.

Let D>=1 be the maximum rank length in fixed-base digits/limbs
and I input bytes. Smaller-left counting in the bases takes O(N²);
N multiply-add updates cost O(ND), not O(N) for growing ranks.
C++/Rust decimal-limb output costs O(D); for library big integers
we include a conservative O(D²) decimal-conversion allowance.
Hence base bounds are O(I+N²+ND), adding D² for Go/Java/Python.
Position/permutation arrays and rank need O(N+D) live storage,
plus retained input where used, bounded by O(N+D+I). D grows as
O(log(N!))=O(N log N), not a constant for unbounded N. At N<=100
the answer has at most 158 decimal digits and fits 18 base-10^9
limbs. Fixed-capacity optimized Go/Rust arrays reserve space for
100 positions and 18 limbs even on smaller inputs.

Pitfalls:

- the direction depends on the parity of `rank(k−1)`, a big number, but
  only its last digit is needed;
- the program starts with element `k` at the right end moving left,
  which makes the even sweeps the leftward ones;
- `100!` has 158 digits, so 64 bits are far from enough.

The answers were checked against a direct run of the listing program for
every permutation with `N ≤ 6`, and compared with a separately written
solution on random permutations of up to 100 elements.

## Language notes

The big-integer language note applies to the bases: Python uses
int, Go math/big.Int and Java BigInteger; C++/Rust use dynamic
base-10^9 limbs. Optimized Fenwick Go/Java instead use their own
18-limb decimal arrays with explicit carries and buffered token
readers; optimized Python keeps int. Fenwick counting costs
O(N log N), plus O(ND) rank updates and the stated output cost.
Optimized Rust uses one u128 occupancy mask (N<=100), popcount
for smaller-left counts and guarded mixed-radix batches with its
own 18-limb rank. Counting is O(N) machine operations at these
bounds; batching reduces full-rank passes but retains an O(ND)
worst-case bound. No rank table is precomputed.

## Optimized solutions

A Fenwick tree counts previously inserted positions to the left in O(log N) per element. The rank update multiplies an integer of up to O(N log N) digits by a small number and adds the offset. The table includes this arithmetic.

**Timus submissions for the optimized versions**

`1174_fenwick_math.java` (Java 1.8) №11318411 · `1174_fenwick_math.py` (Python 3.12 x64) №11318414.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321892 · Go 1.14 x64 №11322234 · Java 1.8 №11322236 · Python 3.12 x64 №11322237 · Rust 1.75 x64 №11322238.

Go 1.14 x64, submission 11321990. Time 0.015 → 0.031 s, memory 1204 → 840 KB.

Rust uses bit masks to count smaller values and updates the rank in batches of mixed-radix digits. Rust 1.75 x64, submission 11323143. Time 0.031 → 0.046 s, memory 232 → 60 KB.

## Solutions

The earlier qualitative approval of `1174_math.go` has been individually revalidated against `1174_math.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1174_math.cpp](1174_math.cpp) | G++ 13.2 x64 | math | O(I+N²+ND) | AC | 0.001 s | 180 KB | 11321892 |
| [1174_math.go](1174_math.go) | Go 1.14 x64 | math | O(I+N²+ND+D²) | AC | 0.015 s | 1204 KB | 11322234 |
| [1174_math.java](1174_math.java) | Java 1.8 | math | O(I+N²+ND+D²) | AC | 0.125 s | 1748 KB | 11322236 |
| [1174_math.py](1174_math.py) | Python 3.12 x64 | math | O(I+N²+ND+D²) | AC | 0.078 s | 380 KB | 11322237 |
| [1174_math.rs](1174_math.rs) | Rust 1.75 x64 | math | O(I+N²+ND) | AC | 0.031 s | 232 KB | 11322238 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1174_fenwick_math.java](1174_fenwick_math.java) | Java 1.8 | fenwick, math | O(I+N log N+ND) | AC | 0.125 s | 404 KB | 11318411 |
| [1174_fenwick_math.py](1174_fenwick_math.py) | Python 3.12 x64 | fenwick, math | O(I+N log N+ND+D²) | AC | 0.093 s | 508 KB | 11318414 |
| [1174_fenwick_math.go](1174_fenwick_math.go) \* | Go 1.14 x64 | fenwick, math | O(I+N log N+ND) | AC | 0.031 s | 840 KB | 11321990 |
| [1174_bitmask_math.rs](1174_bitmask_math.rs) | Rust 1.75 x64 | bitmask, math | O(I+ND) with N<=100 | AC | 0.046 s | 60 KB | 11323143 |

\* Optimized Go has no eligible rivals even after compiler fallback:
its numerical target is unknown, not a measured failure. At 840 KB
only time would be compared if rivals became available. A saved
model-assisted review with manual adjudication applies separately
to the simple Go source; it is not a numerical rank or independent
proof of every source. The new English statement/checking hashes
need rebinding in the final audit. Shared
[rating criteria](../../RATING_CRITERIA.md) retain the existing
marker for an unknown result; other families have cached numerical
passes and all simple sources remain preserved.
