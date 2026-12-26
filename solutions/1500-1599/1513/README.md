# 1513. Lemon Tale

[Timus 1513](https://acm.timus.ru/problem.aspx?space=1&num=1513) · difficulty 381 · dp

Original problem by Nikita Rybak, Ilya Grebnov and Dmitry Kovalioff, from Timus Top Coders: Third Challenge.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A text uses the word "lemon" N times (1 ≤ N ≤ 10000). Some of them may be
replaced by "banana", so that no more than K lemons (0 ≤ K ≤ N) stand in
a row. Count the ways to do it, exactly.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The single line contains integers N and K.

## Output

The number of ways.

## Checking

Repository tests compare the complete text, ignoring trailing whitespace only. Print one exact nonnegative decimal integer, without a modulus, leading spaces or additional tokens.

## Examples

### Example 1

Input:

```
6 2
```

Output:

```
44
```

## Solution

Let a[i] count the lines of i words with no run of more than K lemons.
A valid line of i words is a valid line of i − 1 words with one more
word, lemon or banana, which gives 2·a[i − 1], except for the lines
whose new lemon makes a run of exactly K + 1: those are a valid line of
i − K − 2 words, a banana and K + 1 lemons, so
a[i] = 2·a[i − 1] − a[i − K − 2] for i > K, with a[−1] = 1 for the line
made of lemons only, and a[i] = 2^i for i ≤ K. There is no modulus, so
the numbers are big integers; Python, Go and Java have them, and C++
and Rust keep base-10⁹ limbs. `O(N²)` digit operations at worst.

Pitfalls:

- the answer is exact and reaches 2^10000, about 3000 digits (tests 04,
  07);
- K = 0 leaves a single line of bananas (test 05);
- K = 1 gives Fibonacci numbers (test 06);
- the subtraction needs the line of i − K − 2 words even when that is
  −1 words, the case of K + 1 lemons in a row (test 01, gen3).

Let D be the maximum stored count length in fixed-size limbs (D = O(N), since every count is at most 2^N). The teaching versions keep N+2 counts, so worst-case auxiliary storage is O(N·D) limbs, not O(N) bytes; the recurrence costs O(N·D) limb work. The Go/Java/Rust circular versions retain R = min(K+2, N−K) old counts plus current/temporary values, using O((R+1)·D) limbs and O(R) container headers. Output conversion needs O(D) stored digits/characters; retained input bytes are additional space. At N=10000, D is at most 335 base-10^9 limbs and R at most 5001. When K=N, Rust has zero history slots but never indexes them: the subtraction and save branches are both inactive. Go and Java directly handle K=0 and K=N; Rust uses the same valid recurrence at those boundaries. These are worst-case bounds; K=0 keeps every count equal to one.

## Optimized solutions

The Go and Rust versions use the same recurrence with a circular history. Once a count has been subtracted, its slot can be reused. Only counts that will be needed at or before position N enter the history, so it has at most min(K + 2, N − K) slots. Go updates a big integer in place. Rust stores each limb in 32 bits and reuses two buffers for consecutive counts. The circular histories reduce retained big-integer storage. The current Go receipts tie on displayed time with lower memory; the Rust receipt also has a lower displayed time.

In the earlier comparison snapshot, the base implementations basic C++, basic Java, basic Python met the top-15% or top-ten admission rule on both metrics. Their measured results are kept in the Simple table.

Keep the BigInteger counts still needed by the recurrence in a circular buffer. The current Java receipts show lower time and memory for the circular buffer; the tables contain the paired measurements.

## Language notes

Basic C++ and Python also supply their qualifying implementations. Separate basic Java remains available for clarity, while its optimized source supplies qualifying coverage. Rust has no eligible rivals even after the compiler fallback; its optimized source is covered by an explicit source-bound algorithm review against the Accepted C++ reference. Its numerical rank remains unknown and is not invented. All measurements remain paired with their exact Accepted source. The shared [rating criteria](../../../docs/RATING_CRITERIA.md) apply to the retained fast coverage.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1513_dp.cpp](1513_dp.cpp) | G++ 13.2 x64 | dp | O(N^2) | AC | 0.031 s | 14820 KB | 11345744 |
| [1513_dp.go](1513_dp.go) | Go 1.14 x64 | dp | O(N^2) | AC | 0.031 s | 9976 KB | 11345745 |
| [1513_dp.java](1513_dp.java) | Java 1.8 | dp | O(N^2) | AC | 0.156 s | 12780 KB | 11345747 |
| [1513_dp.py](1513_dp.py) | Python 3.12 x64 | dp | O(N^2) | AC | 0.093 s | 8128 KB | 11345749 |
| [1513_dp.rs](1513_dp.rs) | Rust 1.75 x64 | dp | O(N^2) | AC | 0.046 s | 15176 KB | 11345752 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1513_dp_optimized.go](1513_dp_optimized.go) | Go 1.14 x64 | dp | O(N^2) | AC | 0.031 s | 5652 KB | 11310357 |
| [1513_dp_optimized.rs](1513_dp_optimized.rs) | Rust 1.75 x64 | dp | O(N^2) | AC | 0.031 s | 2564 KB | 11310364 |
| [1513_dp_optimized.java](1513_dp_optimized.java) | Java 1.8 | dp | O(N^2) | AC | 0.109 s | 7080 KB | 11324211 |
