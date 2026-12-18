# 1641. Duties

[Timus 1641](https://acm.timus.ru/problem.aspx?space=1&num=1641) · difficulty 511 · constructive

Original problem by Pavel Atnashev, from the USU Junior Contest, October 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Each of n students is put in charge of one of k rooms, and every room
needs someone. On each of m days two students in charge of different
rooms are on duty. No pair may be on duty twice, and every student must
be on duty at least once. Output such a plan; one is known to exist.

Time limit: 1 second. Memory limit: 64 MB.

## Input

n, k and m (2 ≤ k ≤ n ≤ 100).

## Output

Number students 1..n and rooms 1..k. Print n lines: line i contains the room assigned to student i. The next m lines contain two student numbers for the corresponding day. Any valid plan is accepted; reversing a pair or using a different assignment/order is allowed when all constraints hold.

## Checking

The repository uses `judging: checker`. It reads n+2m unsigned decimal tokens, checks n room numbers in 1..k with every room represented, then m pairs of distinct student numbers in 1..n. Every pair must join different rooms, no unordered pair may repeat, and all students must occur. It accepts any valid plan, not an exact copy of the example. Whitespace layout is ignored, so the checker does not enforce the n+m lines requested above; extra/missing tokens and invalid ranges or plans fail.

## Examples

### Example 1

Input:

```
6 3 4
```

Output:

```
1
2
3
1
2
3
1 2
3 4
5 6
1 3
```

### Example 2

Input:

```
7 2 4
```

Output:

```
1
2
1
2
1
2
1
1 2
3 4
5 6
7 2
```

## Solution

In graph terms: split the students into k non-empty groups and pick m
distinct edges between different groups that cover every student. At
least ⌈n/2⌉ edges are needed to cover n students, and at most as many
edges as the complete k-partite graph has. That count is largest when
the groups are as even as possible, so giving rooms in turn,
student i to room i mod k, is never worse than any other split; since a
plan exists, m fits.

With rooms in turn, students i and i + 1 always have different rooms,
so the pairs (0, 1), (2, 3), … cover everyone in ⌈n/2⌉ days; an odd
last student joins student 0, or student 1 if 0 shares its room. The
remaining days take any unused pairs from different rooms in order.
C++ takes O(n² log n) worst-case time and Java O(n²); Go/Python/Rust take expected O(n²) under the usual hash-table model.

Pitfalls:

- covering everyone first matters: filling the days in plain order
  could spend them all on the first students (test 07);
- with k = n every room has one student and every pair is allowed
  (test 06).

A checker accepts any valid plan; the program's plans pass it for all
1866 feasible inputs with n ≤ 12.

## Optimized solutions

C++ and Java keep the same balanced room assignment i mod k. With room sizes sᵢ, the number of cross-room pairs is (n²−Σsᵢ²)/2. When two rooms differ by at least two pupils, moving one from the larger room to the smaller reduces Σsᵢ². The balanced assignment therefore allows every feasible m. Emit disjoint neighbouring pupil pairs first. For odd n, pair the last pupil with pupil zero or one in a different room. These ceil(n/2) seeds cover everyone, and any feasible plan needs at least that many days. Then scan unordered cross-room pairs, skipping seeds by their index predicates, until m days are emitted. No used set/matrix, room array or complete day list is needed. Fixed 8192-byte output replaces the growing Java builder; Java also avoids Scanner. Worst time O(n²), extra storage O(1). All simple sources remain; Go, Python and Rust reuse admitted bases.

## Language notes

The stated bounds include pair enumeration and retained plans. Simple C++ has O(n² log n) worst-case numerical work: its ordered set holds only the O(n) covering seeds, and the room vector plus m-day vector use O(n+m) space. Simple Go and Python also retain only the seed map/set, giving expected O(n²) numerical time and O(n+m) storage; their hash lookups are not an unconditional worst-case constant-time guarantee. Java uses a full boolean[n][n] matrix, m retained pairs and output builder, O(n²+n+m) space and O(n²) worst-case time. Rust inserts every selected pair into HashSet, so its set grows to O(m), alongside rooms, days and output, O(n+m) storage and expected O(n²) time. Collision-degraded conservative time bounds are O(n³) for the seed-only Go/Python sets and O(n²(n+m)) for Rust. Python/Rust whole-input parsing adds O(I) storage for I raw input bytes; all versions parse that text in O(I). The final output has O(n+m) characters because IDs have at most three digits. Optimized C++/Java retain fixed output arrays, not the full plan, so their auxiliary storage is bounded independently of n,m; their worst-case enumeration remains O(n²).

The existing Go, Python and Rust files also serve as their fast versions without identical copies. The current cached audit confirms all three meet the shared policy, so their old stars are removed. Java’s teaching and optimized versions qualify; C++ uses its optimized file for performance coverage while retaining its clear teaching version. Apply the shared [rating criteria](../../RATING_CRITERIA.md), including time only strictly below 1024 KB and the documented small-cohort/tick override. There is no separate language-specific first-place target. All seven exact-source Accepted/compiler/time/memory pairs and substantive comments remain unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1641_constructive.cpp](1641_constructive.cpp) | G++ 13.2 x64 | constructive | O(n² log n) | AC | 0.031 s | 300 KB | 11288471 |
| [1641_constructive.go](1641_constructive.go) | Go 1.14 x64 | constructive | Expected O(n²) | AC | 0.031 s | 1576 KB | 11288472 |
| [1641_constructive.java](1641_constructive.java) | Java 1.8 | constructive | O(n²) | AC | 0.125 s | 2048 KB | 11288474 |
| [1641_constructive.py](1641_constructive.py) | Python 3.12 x64 | constructive | Expected O(n²) | AC | 0.078 s | 1312 KB | 11288473 |
| [1641_constructive.rs](1641_constructive.rs) | Rust 1.75 x64 | constructive | Expected O(n²) | AC | 0.031 s | 660 KB | 11328280 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1641_constructive_optimized.cpp](1641_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(n²) | AC | 0.015 s | 104 KB | 11315496 |
| [1641_constructive_optimized.java](1641_constructive_optimized.java) | Java 1.8 | constructive | O(n²) | AC | 0.109 s | 388 KB | 11315497 |
