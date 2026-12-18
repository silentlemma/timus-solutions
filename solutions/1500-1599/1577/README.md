# 1577. E-mail

[Timus 1577](https://acm.timus.ru/problem.aspx?space=1&num=1577) · difficulty 469 · dp

Original problem by Igor Chevdar, from the USU Junior Contest (the Fourteenth Open Team Programming Contest for Schoolchildren of the Sverdlovsk Region), October 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

Given two nonempty strings a and b of lowercase Latin letters, each of length 1…2000, count the distinct shortest strings that contain both as subsequences. A subsequence preserves order but may skip characters. Count strings, regardless of how many embeddings they admit, modulo 10⁹+7.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Two nonempty lowercase Latin passwords, one per line, with 1 ≤ |a|,|b| ≤ 2000.

## Output

The number of shortest common strings modulo 10⁹ + 7.

## Checking

Repository tests compare the complete output after stripping trailing whitespace only. Print one decimal integer residue. Leading whitespace, changed internal text and extra tokens remain significant.

## Examples

### Example 1

Input:

```
a
aa
```

Output:

```
1
```

### Example 2

Input:

```
ab
ba
```

Output:

```
2
```

## Solution

These are the shortest common supersequences of the two passwords a
and b. For the suffixes a[i:] and b[j:] keep their least length L(i, j)
and the number C(i, j) of different strings of that length. If a[i] =
b[j], every such string begins with that letter, and the rest is a
shortest one for a[i+1:] and b[j+1:]. Otherwise it begins with a[i] or
with b[j], and the rest is a shortest one for a[i+1:], b[j:] or for
a[i:], b[j+1:]. Strings with different first letters are different, so
the counts of the branches that reach the least length simply add up;
nothing is counted twice.

When one suffix is empty, the other one itself is the only answer. The
rows are filled from the ends of the passwords back, and row i needs
only row i + 1, so two rows suffice. `O(|a|·|b|)`, 4·10⁶ steps. The
results were checked against listing all strings of the least length on
250 random pairs of short passwords.

Pitfalls:

- different embeddings may describe one shortest string: passwords `a` and `aa` have the unique shortest answer `aa`, with two placements of the shorter `a` (example 1); counts are over strings, not alignments;
- passwords without a common letter give every interleaving,
  C(|a| + |b|, |a|), which needs the modulus (test gen 4);
- the retained Python row records its own PyPy 3.10 Accepted #11287869 at 0.218 s / 8184 KB; keep the interpreter attached to that measurement pair.

Write n=|a| and m=|b|. The teaching implementations keep two length/count rows, four arrays in total, so DP storage is O(m) rather than O(nm). Stored passwords add O(n+m), and whole-input readers retain O(I) input bytes. The code uses the second password as row width without automatically selecting the shorter one. The Go in-place variant keeps one uint16 length row and one uint32 count row with a saved diagonal; its fixed arrays reserve 2001 cells each and password buffers 2000 bytes each. Maximum length 4000 fits uint16; adding two reduced counts gives at most 2·(MOD−1)<2³². Both variants retain O(nm) work. Fixed maximum-capacity allocation is described separately from the conceptual row-width bound.

## Optimized solutions

The Go version overwrites one DP row instead of retaining four arrays for the two length/count rows. Before overwriting a cell, save its old length and count in two scalars: they become the lower-right diagonal for the next column. The unchanged recurrence then uses that diagonal, the old current cell below, and the already updated right cell. Lengths are at most 4000 and fit uint16. Reduced counts fit uint32; adding two gives less than twice the modulus, so one conditional subtraction suffices without overflow. The two fixed arrays reserve 2001 entries each. Time remains O(|a|·|b|). Standard-handle I/O avoids the fmt/os startup cost. All ordinary base implementations, including the accepted PyPy version, are preserved.

The unchanged simple C++, Java, PyPy and Rust sources meet the shared criteria. C++/Java/Rust use less than 1024 KB and are assessed by time alone; the PyPy pair is evaluated by both time and memory. Their existing files provide coverage without identical optimized copies. Simple Go has exact Accepted #11287865 and the same rolling recurrence/storage order as the exact C++ reference; its source-bound qualitative approval is individually checked because no eligible Go rival exists. The distinct Go comment revision remains pending its own Accepted.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

All six implementations count distinct shortest supersequence strings with the same suffix recurrence. The simple Go file’s exact Accepted source is used for current qualitative coverage against unchanged C++ #11287861; the previous approval of the earlier optimized bytes is preserved as review provenance. No numerical rank is inferred. The optimized Go comment now sits immediately before capturing the old length/count cell, where its explanation applies; executable statements are unchanged. Its 0.031 s / 352 KB #11314862 table pair still belongs to the preceding Accepted bytes, and this exact comment revision requires a fresh receipt. The existing unresolved numerical marker is retained. The simple PyPy star is removed because its current source already meets the shared target.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1577_dp.cpp](1577_dp.cpp) | G++ 13.2 x64 | dp | O(len(a) · len(b)) | AC | 0.031 s | 424 KB | 11287861 |
| [1577_dp.go](1577_dp.go) | Go 1.14 x64 | dp | O(len(a) · len(b)) | AC | 0.046 s | 1180 KB | 11287865 |
| [1577_dp.java](1577_dp.java) | Java 1.8 | dp | O(len(a) · len(b)) | AC | 0.187 s | 632 KB | 11287873 |
| [1577_dp.py](1577_dp.py) | PyPy 3.10 x64 | dp | O(len(a) · len(b)) | AC | 0.218 s | 8184 KB | 11287869 |
| [1577_dp.rs](1577_dp.rs) | Rust 1.75 x64 | dp | O(len(a) · len(b)) | AC | 0.031 s | 280 KB | 11287874 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1577_dp_optimized.go](1577_dp_optimized.go) \* | Go 1.14 x64 | dp | O(len(a) · len(b)) | AC | 0.031 s | 348 KB | 11333366 |

\* Accepted; optimized Go has no eligible numerical comparison. Current qualitative coverage uses the unchanged simple Go Accepted source. The optimized comment revision awaits a fresh Accepted; its existing unresolved numerical marker is retained.
