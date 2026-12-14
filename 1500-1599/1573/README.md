# 1573. Product of recipe choices

[Timus 1573](https://acm.timus.ru/problem.aspx?space=1&num=1573) · difficulty 108 · math

Original problem by Alexander Ipatov, from the USU Junior Contest (the Fourteenth Open Team Programming Contest for Schoolchildren of the Sverdlovsk Region), October 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Three bags contain B blue, R red and Y yellow reagents (1–100 of each color). A recipe requires one reagent from each of K distinct colors, with 1 ≤ K ≤ 3. Count the possible sets of reagents for that recipe. Individual reagents within each bag are distinct; changing any chosen reagent gives a different set.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains B, R and Y. The second contains K (1 ≤ K ≤ 3). Each of the next K lines contains a different color name: Blue, Red or Yellow.

## Output

The number of ways.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
7 4 9
3
Red
Yellow
Blue
```

Output:

```
252
```

## Solution

Each color of the recipe takes one reagent from its own bag, and the
choices are independent, so the answer is the product of the sizes of
the bags the recipe names. It is at most 100³ = 10⁶. `O(K)`.

Pitfalls:

- the input lists the bags as blue, red, yellow, while the example's
  recipe lists red first;
- only the colors in the recipe count (tests 02, 03).

## Optimized solutions

optimized Java implementation. Keep the product of independent choices from the distinct required color bags. Initials B/R/Y identify the promised Blue/Red/Yellow tokens; skip the rest without allocating recipe strings. A 1024-byte input buffer and raw numeric output reduce runtime overhead. At most three factors of at most 100 fit int; O(K) work for K recipe colors and fixed auxiliary storage. The combinatorial argument and simple source remain unchanged.

The optimized C++ solution reads with `scanf` instead of `iostream` and
picks the bag by the first letter of the color, since Blue, Red and
Yellow start with different letters, instead of looking the name up in a
`std::map` of strings. A color goes into a buffer of 7 bytes, enough for
the longest name, Yellow, and the product is kept in `int`, which holds
it since it is at most 10⁶.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Go implementation. Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a reused output buffer. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank.

The readable basic implementations already provide source-verified qualifying coverage for Python, Rust; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

The ordinary numerical routes above do not establish a rank for Rust: it has no eligible peers. Its numerical rank remains unknown; the unchanged source is covered by the existing source-bound qualitative algorithm approval.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1573_math.cpp](1573_math.cpp) | G++ 13.2 x64 | math | O(K) | AC | 0.015 s | 416 KB | 11287812 |
| [1573_math.go](1573_math.go) | Go 1.14 x64 | math | O(K) | AC | 0.015 s | 1084 KB | 11287815 |
| [1573_math.java](1573_math.java) | Java 1.8 | math | O(K) | AC | 0.125 s | 1628 KB | 11287819 |
| [1573_math.py](1573_math.py) | Python 3.12 x64 | math | O(K) | AC | 0.078 s | 452 KB | 11287817 |
| [1573_math.rs](1573_math.rs) | Rust 1.75 x64 | math | O(K) | AC | 0.015 s | 408 KB | 11287824 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1573_math_optimized.cpp](1573_math_optimized.cpp) | G++ 13.2 x64 | math | O(K) | AC | 0.015 s | 128 KB | 11304264 |
| [1573_math_optimized.java](1573_math_optimized.java) | Java 1.8 | math | O(K) time; O(1) auxiliary space | AC | 0.078 s | 364 KB | 11338272 |
| [1573_math_optimized.go](1573_math_optimized.go) | Go 1.14 x64 | math | O(K) | AC | 0.015 s | 948 KB | 11328571 |
