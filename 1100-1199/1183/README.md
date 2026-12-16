# 1183. Completing a Bracket Sequence with Minimal Insertions

[Timus 1183](https://acm.timus.ru/problem.aspx?space=1&num=1183) · difficulty 197 · dp

Original problem by Andrew Stankevich, from the ACM ICPC Northeastern European Regional Contest 2001–2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given up to 100 characters from `(`, `)`, `[`, `]`, print a shortest
regular bracket sequence that contains them as a subsequence.

A regular sequence is empty, a concatenation of regular sequences,
or a regular sequence surrounded by matching () or []. Every
opening bracket must be closed by its own type, with proper nesting.
Subsequence means deleting zero or more characters without changing
the order of those retained; only insertions are allowed here.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The brackets on one line, possibly empty.

## Output

Print one line with any shortest valid completion. An empty input line requires an empty output line.

## Checking

After trimming surrounding whitespace the checker verifies the alphabet, proper nesting by type, and the original subsequence in order. Only the length must match the reference.

## Examples

### Example 1

Input:

```
][(][
```

Output:

```
[][()][]
```

## Solution

Let `d[i][j]` be the fewest insertions making `s[i..j)` regular.
The empty interval costs zero; a singleton costs one. For a longer interval,
try wrapping `d[i+1][j−1]` when the endpoints are a matching opening/closing
pair, and every split `d[i][k]+d[k][j]`, `i<k<j`.

Why is this complete? A balanced completion pairs brackets without crossing.
An optimal completion needs no pair consisting of two inserted brackets:
deleting such a matched pair preserves balance and the input subsequence.
If the first original bracket is unmatched to another original bracket,
complete it as a singleton and split. Otherwise its partner is either the
last original bracket (wrap) or an earlier one (split after that partner).
Noncrossing pairs keep both subproblems independent. Induction on interval
length proves the recurrence. Remembering a winning transition reconstructs
an optimal balanced supersequence, preserving every original character.
Time `O(n³)`, storage `O(n²)` for `n≤100`.

Read one whole line, including an empty line; output then is empty too.
Any minimum-length balanced answer containing the input as a subsequence
is allowed. The original five Accepted sources retain their explicit
decision tables. Python reconstructs with an explicit stack; the others
use recursion of depth at most `n`.

## Optimized solutions

C++ stores costs in bytes because completing brackets separately uses at most 100 insertions. It stops searching splits when the cost equals the interval length modulo two, since every completed length is even. Reconstruction finds optimal transitions from costs alone. Go keeps both tables and writes a byte buffer directly instead of using formatted output. Both versions recorded lower memory at equal time.

## Language notes

All versions use O(n³) time and O(n²) space. Reconstruction produces at most 2n characters. The basic Java, Python and Rust programs already meet the target.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1183_dp.cpp](1183_dp.cpp) | G++ 13.2 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.015 s | 460 KB | 11283343 |
| [1183_dp.go](1183_dp.go) | Go 1.14 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.031 s | 1232 KB | 11283344 |
| [1183_dp.java](1183_dp.java) | Java 1.8 | dp | O(N^3) time; O(N^2) space | AC | 0.078 s | 616 KB | 11283347 |
| [1183_dp.py](1183_dp.py) | Python 3.12 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.078 s | 876 KB | 11283345 |
| [1183_dp.rs](1183_dp.rs) | Rust 1.75 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.001 s | 308 KB | 11283349 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1183_dp_optimized.cpp](1183_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.015 s | 80 KB | 11308418 |
| [1183_dp_optimized.go](1183_dp_optimized.go) | Go 1.14 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.031 s | 1116 KB | 11331012 |
