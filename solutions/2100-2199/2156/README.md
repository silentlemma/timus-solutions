# 2156. Splitting the differences around a circle into equal halves

[Timus 2156](https://acm.timus.ru/problem.aspx?space=1&num=2156) · difficulty 656 · math, constructive

Original problem by Semyon Trifochkin, from the Ural Team Programming Contest 2020.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

n friends with interest values a₁ … aₙ sit around a table, and the
conversation between neighbours i and i + 1 (n and 1 for the last one)
has interest |aᵢ − aᵢ₊₁|. Split the n conversations into two non-empty
sets with equal total interest, or print NO. Any valid split is
accepted. The limits are 1 second and 256 MB.

## Input

Two lines: integer n, 3≤n≤100000, then n integers a₁…aₙ, 1≤aᵢ≤10⁹, in circular order. Edge i joins i and i+1, with edge n closing to 1.

## Output

Print YES on line 1; the first set size on line 2 and its one-based edge numbers on line 3, then the second size on line 4 and its numbers on line 5. Each edge must occur exactly once, and both sets must be non-empty. Order within each set is unrestricted, and the sets need not be contiguous arcs. The statement permits NO alone if impossible; the proof below shows that no legal input needs it.

## Checking

The local checker tokenizes whitespace, requires a case-sensitive YES, parses two positive sizes with complete integer lists, rejects extra output, and verifies that the combined indices are exactly 1…n with no duplicate or missing edge. It computes the actual absolute circular differences and compares the two integer sums exactly. It also requires the stored/reference first token to be YES, but does not compare the constructed partitions; references therefore need independent validation. A different valid order, grouping or group swap is accepted. Token parsing is more permissive than the original five-line layout.

## Examples

### Example 1

Input:

```
3
4 8 15
```

Output:

```
YES
2
1 2
1
3
```

## Solution

The answer is always YES. Going once around the table, the signed
differences aᵢ − aᵢ₊₁ add up to 0. So the conversations where the value
falls (aᵢ > aᵢ₊₁) have the same total interest as those where it rises,
and conversations between equal neighbours have interest 0 and can join
either side.

If the values are not all equal, there is at least one fall and one
rise, so both sets are non-empty. If they are all equal, every
conversation has interest 0, and one conversation against the other
n − 1 works. The work is O(n).

Let I be input bytes and J output bytes. Complete time O(I+J+n); with the task bounds, each index has at most six decimal digits, so canonical input/output make this the usual O(n) scan. The simple algorithms store the n values and index groups: O(n) words. C++ and Java also accumulate the complete output, O(n+J) peak storage; Python and Rust retain complete input plus output temporaries, O(I+n+J). Go streams the output, so O(n) storage plus bounded buffers and temporary numeric digits. Output strings are not free or constant-space.

The own example uses values 4,8,15. Edges 1 and 2 have weights 4 and 7; edge 3 has weight 11, so the retained sample split is valid. The programs may put these groups in the opposite order. A nonconstant circle must have both a strict rise and fall; if there were no fall, all cyclic inequalities would force equality. Therefore the special no-fall case means all values equal, and a single edge against n−1 is legal. No subset-sum search is needed. Each weight≤999999999 and total≤99999999900000; a checker summing weights needs 64-bit arithmetic, while streaming programs only compare bounded input values.

## Optimized solutions

All optimized programs keep the first and previous value and record strict falling edges. A closing comparison uses the first value; ties belong to the other group, except that all-equal input selects edge 1 for the first group. This can differ from the basic all-equal choice of the last edge and is still valid. They scan the flags twice to emit the partition without storing input values or full index lists.

C++ actually allocates bitset<100000>, independent of the current n, plus two 4096-byte fread/fwrite buffers and 16 scratch digits: O(MAX_FRIENDS) bits plus fixed buffers, with MAX_FRIENDS=100000, not dynamically n bits. Go uses []bool of length n and 32768-byte input/output buffers; Java uses boolean[n] and two 32768-byte streams, plus ten scratch digits. Rust uses Vec<bool> elements as ordinary Boolean bytes, not a packed bitset, and buffered locked streams. Python uses bytearray(n), reads 16384-byte blocks while carrying an unfinished numeric token, and batches 1024 index strings for output; its split-token lists and output batches also count in peak storage. Under bounded input numbers, the carry and batches are bounded. Thus these four variants use O(n) bytes plus fixed buffers; output time still includes J.

The CURRENT Java pair is basic#11321928 at 0.171 s/8996 KB and optimized#11317394 at 0.156 s/656 KB. The previous unlabelled 0.140 s/9008 KB comparison is removed because it did not describe the current basic source. Every table ID/time/memory pair is unchanged, including C++ optimized#11326979 at 0.015 s/136 KB. Observed timing differences are not portable performance guarantees. All five simple versions remain.

## Language notes

All five families use the shared [rating criteria](../../RATING_CRITERIA.md): ordinary top 10 OR top 15%, ties shared and percentage cutoffs rounded up. Exact-compiler cohorts of 1–10 eligible foreign submissions replace ranks with reference first/second/third, 15% slack and at least one displayed time tick. Our memory below 1024 KB is waived; otherwise BOTH metrics apply. Exclude our author and foreign times below 0.015 s before cohort selection, floor only our faster times. No 30%-gain or missing-rival shortcut.

Current C++ optimized136 KB passes time1/33; basic2652 KB fails time23/33 and memory27/33. Go has ONE exact1.14 rival#10539151,0.078 s/8608 KB: limits0.093 s/9899.20 KB, optimized0.031 s/1068 KB passes BOTH while basic0.109 s/8676 KB fails time. Java has FIVE exact1.8 rivals: third#10538536,0.187 s/6040 KB, limits0.21505 s/6946.00 KB. Basic0.171 s/8996 KB fails memory; optimized656 KB passes time only. Python has FIVE exactCPython3.12 rivals (the current family also has six PyPy submissions): third#11140422,0.187 s/22260 KB gives0.21505 s/25599.00 KB. Both basic0.156 s/21304 KB and optimized0.125 s/1164 KB pass BOTH, so the basic already covers the family. Rust has no current1.75 foreign submission; two older1.45 submissions provide the explicit ordinary-ranking fallback. Basic time/memory3/3 and optimized1/3 pass top10, with optimized304 KB memory waived. This is a nonempty same-family fallback, not a peerless approval. No markers or qualitative ledger entries change.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2156_math_constructive.cpp](2156_math_constructive.cpp) | G++ 13.2 x64 | math, constructive | O(I+J+n) | AC | 0.093 s | 2652 KB | 11321927 |
| [2156_math_constructive.go](2156_math_constructive.go) | Go 1.14 x64 | math, constructive | O(I+J+n) | AC | 0.109 s | 8676 KB | 11322054 |
| [2156_math_constructive.java](2156_math_constructive.java) | Java 1.8 | math, constructive | O(I+J+n) | AC | 0.171 s | 8996 KB | 11321928 |
| [2156_math_constructive.py](2156_math_constructive.py) | Python 3.12 x64 | math, constructive | O(I+J+n) | AC | 0.156 s | 21304 KB | 11321930 |
| [2156_math_constructive.rs](2156_math_constructive.rs) | Rust 1.75 x64 | math, constructive | O(I+J+n) | AC | 0.078 s | 8860 KB | 11321931 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2156_math_constructive_optimized.cpp](2156_math_constructive_optimized.cpp) | G++ 13.2 x64 | math, constructive | O(I+J+n) | AC | 0.015 s | 136 KB | 11326979 |
| [2156_math_constructive_optimized.go](2156_math_constructive_optimized.go) | Go 1.14 x64 | math, constructive | O(I+J+n) | AC | 0.031 s | 1068 KB | 11317380 |
| [2156_math_constructive_optimized.py](2156_math_constructive_optimized.py) | Python 3.12 x64 | math, constructive | O(I+J+n) | AC | 0.125 s | 1164 KB | 11317384 |
| [2156_math_constructive_optimized.rs](2156_math_constructive_optimized.rs) | Rust 1.75 x64 | math, constructive | O(I+J+n) | AC | 0.046 s | 304 KB | 11317388 |
| [2156_math_constructive_optimized.java](2156_math_constructive_optimized.java) | Java 1.8 | math, constructive | O(I+J+n) | AC | 0.156 s | 656 KB | 11317394 |
