# 2141. Maximum alternating sum of a segment

[Timus 2141](https://acm.timus.ru/problem.aspx?space=1&num=2141) · difficulty 251 · dp

Original problem by Alexander Lozhkin, from the Ural Team Programming Contest 2019.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Choose a contiguous segment of a sequence, possibly empty, and sum it
with alternating signs: the first chosen element with a plus, the second
with a minus and so on. Find the largest possible value. The limits are
1 second and 256 MB.

## Input

The first line contains n, 1 ≤ n ≤ 10⁵. The second contains exactly n integers a₁ … aₙ, −10⁵ ≤ aᵢ ≤ 10⁵. A segment always starts with a plus sign, regardless of its original index.

## Output

The largest alternating sum (0 for the empty segment).

## Checking

Local exact judging compares the COMPLETE actual and expected strings after rstrip(). Only trailing whitespace at the end of the whole output is ignored. Leading/internal whitespace, an extra number, a plus sign, leading decimal zeroes or fractional notation remain significant. Print one integer in 0..10¹⁰; no floating tolerance.

## Examples

### Example 1

Input:

```
3
1 3 5
```

Output:

```
5
```

### Example 2

Input:

```
3
4 -5 6
```

Output:

```
15
```

### Example 3

Input:

```
2
-3 -5
```

Output:

```
2
```

## Solution

Scan the sequence keeping two values for segments that end at the
current element: P, the best sum when this element has a plus, and M,
the best sum when it has a minus. An element with a plus either starts a
new segment or follows an element with a minus, and an element with a
minus always follows one with a plus:

- P = a + max(0, previous M),
- M = previous P − a.

The first element can only have a plus, so it starts with P = a₁, and M
is set to 0, which in the next step only means "start anew". The answer
is the largest P or M seen, or 0. Sums reach 10¹⁰, so they need 64-bit
integers. The scan takes O(n).

For own example 2, taking all three values gives 4 − (−5) + 6 = 15. In example 3, taking both negative values gives −3 − (−5) = 2; in example 1 the singleton 5 is best.

The two transitions enumerate every possible last sign: a plus either starts a singleton or extends a minus segment, while a minus extends the PREVIOUS plus segment. Capture the old plus before assigning the new states. Initial M=0 is a restart sentinel, not a nonempty segment ending with minus. Max with 0 permits the empty answer. Absolute sums are bounded by n·10⁵ ≤ 10¹⁰, so native accumulators use 64-bit integers; Python integers are exact. Java StreamTokenizer converts individual tokens of magnitude at most 10⁵ exactly before long arithmetic.

Let I be the input byte count. All eight programs take O(I+n) complete time, reducing to O(n) for the stated bounded-width tokens; tables use the same n throughout. The DP itself uses O(1) words. C++/Go basic and optimized readers and Java stream with bounded buffers (optimized C++/Go:4096 bytes), so auxiliary space is O(1) under the legal token bound. Simple Python retains the token list and integer values plus list slices:O(I+n) peak bytes/words under this fixed-width domain, rather than a constant-space whole program. Rust retains its complete input String:O(I) bytes, but its iterator does not collect an array.

Optimized Python reads blocks of B=65536 bytes and keeps a pending fragment; each valid signed value has W≤7 characters. Its block, concatenation, split tokens and live iterator occupy O(B+W), not O(n), with O(1) DP words. A token, even its minus sign, may cross the block boundary. Read/parse memory includes temporary allocations; all source comments and five simple implementations are preserved.

## Optimized solutions

Each version keeps the same two states and uses the old positive state when computing the new negative one. C++ retains std::max and replaces scanf with buffered fread. Go replaces fmt.Fscan with a byte reader and uses direct comparisons. Python also compares directly, reading blocks and carrying unfinished tokens across boundaries instead of storing a list of all values.

## Language notes

In the recorded runs the optimized versions compared with their basic counterparts as follows.

- C++, Go — lower time and memory.
- Python — lower memory at the same time.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2141_dp.cpp](2141_dp.cpp) | G++ 13.2 x64 | dp | O(I+n) | AC | 0.078 s | 140 KB | 11294922 |
| [2141_dp.go](2141_dp.go) | Go 1.14 x64 | dp | O(I+n) | AC | 0.078 s | 1916 KB | 11294923 |
| [2141_dp.java](2141_dp.java) | Java 1.8 | dp | O(I+n) | AC | 0.109 s | 488 KB | 11309242 |
| [2141_dp.py](2141_dp.py) | Python 3.12 x64 | dp | O(I+n) | AC | 0.156 s | 12300 KB | 11309243 |
| [2141_dp.rs](2141_dp.rs) | Rust 1.75 x64 | dp | O(I+n) | AC | 0.031 s | 2136 KB | 11309244 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2141_dp_optimized.cpp](2141_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(I+n) | AC | 0.031 s | 84 KB | 11308803 |
| [2141_dp_optimized.go](2141_dp_optimized.go) | Go 1.14 x64 | dp | O(I+n) | AC | 0.031 s | 924 KB | 11308805 |
| [2141_dp_optimized.py](2141_dp_optimized.py) | Python 3.12 x64 | dp | O(I+n) | AC | 0.156 s | 1392 KB | 11308802 |
