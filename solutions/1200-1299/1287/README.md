# 1287. Canals on Mars

[Timus 1287](https://acm.timus.ru/problem.aspx?space=1&num=1287) · difficulty 383 · dp

Original problem by Alexander Mironenko (prepared by Igor Goldberg), from the Ural State University Personal Contest 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

An N × N field (1 ≤ N ≤ 1400) is sown with two kinds of grain, `s` and `S`,
one per cell. Find the longest straight run of equal cells along a row,
a column or either diagonal. Print the letter whose longest run is
longer, or `?` if both are equal, and then that length.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N, then N lines of N letters.

## Output

The winning letter or `?`, then the longest run.

## Checking

As in `tests.json`, compare whitespace-separated tokens: the case-sensitive
winner `s`, `S` or `?`, followed by the decimal maximum length. The
two displayed lines may be separated by other whitespace; wrong case,
extra tokens or a different numeral spelling do not match.

## Examples

### Example 1

Input:

```
4
sSsS
ssss
SsSs
SSss
```

Output:

```
s
4
```

### Example 2

Input:

```
4
ssSS
ssSS
SSss
SSss
```

Output:

```
?
4
```

## Solution

Go through the field row by row. For every cell keep the length of the
run that ends there in each of the four directions: from the left, from
above, from the upper left and from the upper right. Each is the
neighbour's run plus one when the neighbour has the same letter, and 1
otherwise. Only the previous row is needed, and the longest run of
each letter is kept on the way. The DP takes `O(N²)` time and `O(N)`
state; total memory depends on how the input is stored (see below).

Pitfalls:

- the diagonal from the upper right is easy to forget (test 06);
- equal longest runs print `?` (test 02);
- the field has almost two million cells, so the reading should be
  fast.

An independent oracle scans maximal geometric lines and counts equal
letters without DP or binary search. It certifies every test output.
On all 530 fields of sides 1–3 and 1200 seeded random fields of sides
up to 12, it is also checked against starting a run at every cell and
against the actual Python functions.

## Optimized solutions

The C++ revision preserves the existing eight-lane SSE2 run updates and
`O(N²)` time. A fixed 16 KB byte reader replaces `scanf` for board rows.
Its color/run arrays are sized for `W = 1400`, so actual workspace is
`O(W+B)` even for small `N`, with fixed I/O storage `B`; it does not
retain the whole board or introduce a new recurrence.

Exact-source Accepted (G++ 13.2 x64, : 0.015 s / 116 KB); teaching base basic C++: 0.093 s / 232 KB. The previous optimized measurement was 0.062 s / 124 KB. In the saved 20 November 2026 comparison, time place is 1/44, memory place 1/44; below 1 MiB the policy evaluates the time rank only.

C++ updates eight vertical/diagonal columns at a time with SSE2. Color
masks retain previous runs only for equal letters; horizontal runs are
scanned separately. Go packs the run length and letter into 16 bits,
updates three arrays in place, and saves the old upper-left value for
the next column. Its maximum packed value is `2·1400+1 = 2801`, safely
within `uint16`. Both use `O(N²)` time; Go has `O(N+B)` storage with a
4096-byte scanner buffer, while C++ uses the fixed-capacity arrays above.

The base basic Java, basic Python and
basic Rust already cover their fast positions, without
duplicating source files. Java (`0.171 s / 4624 KB`) and Python
(`0.406 s / 25392 KB`) pass ordinary ranking on both required metrics.
Rust (`0.046 s / 3160 KB`) instead passes the mandatory one-rival
exact-compiler reference comparison on both metrics, replacing ordinary
ranking. Optimized C++ (`0.015 s / 116 KB`) passes ordinary time ranking;
optimized Go (`0.031 s / 920 KB`) passes the sparse-cohort time comparison.
Below 1024 KB only time is required by the shared
[rating criteria](../../../docs/RATING_CRITERIA.md). Meaningful simple C++ and
Go remain available, and retained simple versions have no target stars.
Every current source hash still matches its own Accepted receipt.

## Language notes

Basic Java, Python and Rust already provide qualifying coverage. The Java and Rust basic implementations use directional dynamic programming. Python builds byte strings for rows, transposed columns and both diagonal directions using shifted, period-padded rows. Period separators prevent a match crossing between geometric lines. It binary-searches each letter's run length and checks the repeated-byte pattern with bytes.find, giving O(N² log(N+1)) time. Basic C++, Go and Java stream rows using O(N) live storage. Rust retains the O(N²) input String with O(N) DP state. Python uses O(N²) total storage for its input and constructed directional search text. Its table therefore uses the binary_search approach. C++ and Go retain their dynamic-programming basic versions alongside distinct optimized implementations. Apply the shared [rating criteria](../../../docs/RATING_CRITERIA.md) to the current source-matched measurements in the tables.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1287_dp.cpp](1287_dp.cpp) | G++ 13.2 x64 | dp | O(N²) | AC | 0.093 s | 232 KB | 11284526 |
| [1287_dp.go](1287_dp.go) | Go 1.14 x64 | dp | O(N²) | AC | 0.109 s | 6276 KB | 11284528 |
| [1287_dp.java](1287_dp.java) | Java 1.8 | dp | O(N²) | AC | 0.171 s | 4624 KB | 11284535 |
| [1287_binary_search.py](1287_binary_search.py) | Python 3.12 x64 | binary_search | O(N² log(N+1)) | AC | 0.406 s | 25392 KB | 11284533 |
| [1287_dp.rs](1287_dp.rs) | Rust 1.75 x64 | dp | O(N²) | AC | 0.046 s | 3160 KB | 11284536 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1287_dp_optimized.cpp](1287_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N²) | AC | 0.015 s | 116 KB | 11326650 |
| [1287_dp_optimized.go](1287_dp_optimized.go) | Go 1.14 x64 | dp | O(N²) | AC | 0.031 s | 920 KB | 11345754 |
