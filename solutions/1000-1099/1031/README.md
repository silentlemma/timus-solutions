# 1031. The cheapest set of railway tickets with three fare bands

[Timus 1031](https://acm.timus.ru/problem.aspx?space=1&num=1031) · difficulty 392 · dp, two_pointers

Original problem by Pavel Zaletsky, from the Third Ural Collegiate Team Programming Championship, 1999.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`N` stations (`2 ≤ N ≤ 10 000`) lie on a line; station 1 is at distance 0
and the others at given increasing distances (at most `10^9`, neighbouring
stations at most `L3` apart). A ticket covers one ride between two stations
at distance `X`: it costs `C1` if `X ≤ L1`, `C2` if `L1 < X ≤ L2`, `C3` if
`L2 < X ≤ L3`, and longer rides need several tickets, changing at stations
(`1 ≤ L1 < L2 < L3 ≤ 10^9`, `1 ≤ C1 < C2 < C3 ≤ 10^9`). Find the cheapest
way between two given stations; the answer does not exceed `10^9`.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains six integers: `L1 L2 L3 C1 C2 C3`. Next come the integer `N` and two distinct integer station numbers in
`1..N` (in either order). The next `N - 1` lines contain distinct positive
integer distances from station 1 to stations 2..`N`, in increasing order.

## Output

The smallest total price.

## Checking

The output is compared token by token; extra whitespace does not matter.


The independent helper `tests/check_fixture_06.py` constructs the complete undirected legal-ticket graph for stored test 06 and runs heap Dijkstra. It checks every edge inequality of the distance-label lower bound and an equal-cost concrete route, confirming the expected cost 1430 without either station-DP recurrence. Run it with `python tests/check_fixture_06.py`; its JSON includes the fixture hashes and certificate. The stored `tests/06.certificate.json` is checked for exact reproducibility; regenerate it after a deliberate fixture change with `python tests/check_fixture_06.py --write`.

## Examples

### Example 1

Input:

```
3 6 8 20 30 40
7
2 6
3
5
9
12
17
19
```

Output:

```
70
```

### Example 2

Input:

```
1 2 3 1 2 3
2
2 1
1
```

Output:

```
1
```

## Solution

Swap the stations so that `a < b`; going backwards never helps. Let
`cost[i]` be the cheapest way from `a` to station `i`, with `cost[a] = 0`;
the last ticket goes from some station `j` to `i` and costs the price of the
band of `x[i] - x[j]`.

**Quadratic DP.** Try every `j` with `x[i] - x[j] ≤ L3`. That is up to
`N^2 / 2 = 5·10^7` steps when one ticket reaches far — enough in C++, not in
Python.

**Three pointers.** `cost` never decreases along the line: a way to station
`i + 1` ends with a ticket from some `j`, and the ticket from `j` to `i` is
not longer, so not more expensive. Therefore, for a ticket of band `k`, the
best start is the **farthest** station `j` with `x[i] - x[j] ≤ Lk` — it has
the smallest `cost` among all starts that band reaches. As `i` grows, these
farthest starts only move forward, so keep one pointer per band and advance
it while the distance exceeds `Lk`. Each step tries three candidates:
`O(N)` in total.

Although the tariff bands are disjoint, the recurrence may try fare `Ck` for every distance at most `Lk`. Every legal transition is included with its true fare; the extra transitions only overcharge. If an extra candidate uses a fare above its actual band, that cheaper band also contains its start. The earliest predecessor in the cheaper window has no greater prefix cost, by monotonicity of `cost`, so its cheaper-fare candidate dominates the overcharged one. Taking the minimum therefore gives exactly the original disjoint-band recurrence.

Both DP approaches store `O(N)` positions and costs; the three pointers
add only constant state. Whole-input Python and Rust bases also retain
`O(I)` input storage, where `I` is the input length. Optimized Python uses
`O(N)` packed arrays and bounded input blocks. Optimized Rust stores only
`K = b - a + 1` positions/costs, using `O(K)` space; optimized Go reserves
fixed arrays for the limit of 10000 stations. These are linear capacities
in the station limit, not constant space independent of that limit.

Pitfalls:

- the stations may be given in decreasing order;
- a ticket of a cheaper band is used for any shorter ride, so a ride of
  length `X ≤ L1` costs `C1`, not `C3`;
- the answer fits in 32 bits, but use 64-bit integers for sums anyway.

## Optimized solutions

Go and Rust keep one pointer per fare at the earliest station still within range. Since minimum cost is nondecreasing along the line, this predecessor is cheapest for that fare. They retain only the query interval. Rust allocates O(K) positions and costs for K = b - a + 1; Go reserves fixed arrays for at most 10000 stations. Their input and output buffers are bounded.

Optimized Python keeps all N positions and costs through station b in unsigned 32-bit arrays. Coordinates are at most 10^9, and every stored prefix cost is at most the final answer, also at most 10^9. Candidate sums are ordinary Python integers, so testing an expensive transition cannot overflow the packed arrays. The exactly three fare transitions are unrolled; every adjacent gap fits the longest fare, ensuring a predecessor for that transition. The token reader uses 4096-byte blocks with an unfinished token carried between blocks. Time is O(N + I) and algorithmic storage is O(N), plus the input block and token workspace, where I is input size. Both output streams are flushed before the standalone process exits.

Readable three-pointer C++ and Java already cover their families without duplicate fast files. Basic Python remains useful for teaching but exceeds its applicable memory threshold; the separate optimized source supplies qualifying Python coverage. The tables are the sole current source of receipt IDs and paired measurements. Apply the shared [rating criteria](../../../docs/RATING_CRITERIA.md) to each exact source and compiler.

## Language notes

These notes describe the simple implementations.

- **C++**, **Go**, **Python**, **Java**, **Rust**: three pointers.
- **C++** also has the quadratic DP.

The source revisions discussed above have now received their own Accepted results. The solution tables list the final source-matched submission IDs and paired time/memory measurements; earlier observations describe previous revisions. All meaningful simple implementations remain available.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1031_dp.cpp](1031_dp.cpp) | G++ 13.2 x64 | dp | O(N^2) | AC | 0.078 s | 284 KB | 11278426 |
| [1031_dp_two_pointers.cpp](1031_dp_two_pointers.cpp) | G++ 13.2 x64 | dp, two_pointers | O(N) | AC | 0.015 s | 280 KB | 11278425 |
| [1031_dp_two_pointers.go](1031_dp_two_pointers.go) | Go 1.14 x64 | dp, two_pointers | O(N) | AC | 0.031 s | 1440 KB | 11278427 |
| [1031_dp_two_pointers.java](1031_dp_two_pointers.java) | Java 1.8 | dp, two_pointers | O(N) | AC | 0.093 s | 668 KB | 11278429 |
| [1031_dp_two_pointers.py](1031_dp_two_pointers.py) | Python 3.12 x64 | dp, two_pointers | O(N) | AC | 0.078 s | 1684 KB | 11278428 |
| [1031_dp_two_pointers.rs](1031_dp_two_pointers.rs) | Rust 1.75 x64 | dp, two_pointers | O(N) | AC | 0.031 s | 516 KB | 11278430 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1031_dp_two_pointers_optimized.go](1031_dp_two_pointers_optimized.go) | Go 1.14 x64 | dp, two_pointers | O(N) | AC | 0.031 s | 884 KB | 11311110 |
| [1031_dp_two_pointers_optimized.rs](1031_dp_two_pointers_optimized.rs) | Rust 1.75 x64 | dp, two_pointers | O(N) | AC | 0.031 s | 276 KB | 11310607 |
| [1031_dp_two_pointers_optimized.py](1031_dp_two_pointers_optimized.py) | Python 3.12 x64 | dp, two_pointers | O(N) | AC | 0.078 s | 1048 KB | 11345894 |
