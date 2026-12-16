# 2144. Ordering sealed boxes into one sorted row

[Timus 2144](https://acm.timus.ru/problem.aspx?space=1&num=2144) · difficulty 221 · sorting

Original problem by Ivan Smirnov, from the Ural Team Programming Contest 2019.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are n boxes, each holding a fixed row of figure sizes that cannot
be rearranged or reversed. Decide whether the boxes can be put in some
order so that all sizes together form a non-decreasing row. The limits
are 0.5 seconds and 256 MB.

## Input

The first line gives the number of boxes n (1 ≤ n ≤ 100). Each of the next n lines gives a count kᵢ (1 ≤ kᵢ ≤ 100) followed by kᵢ integer sizes aᵢⱼ in left-to-right order (1 ≤ aᵢⱼ ≤ 10⁴ = 10000). The boxes must stay closed and face the same way, so the order inside each box is fixed.

## Output

YES or NO.

## Checking

The local checker normalizes line endings and ignores trailing whitespace. Leading spaces and extra tokens matter.

## Examples

### Example 1

Input:

```
3
2 4 5
1 2
2 5 8
```

Output:

```
YES
```

### Example 2

Input:

```
2
2 2 6
2 4 5
```

Output:

```
NO
```

## Solution

Every box must be non-decreasing internally. Only then may it be replaced by its endpoints (f,l). Adjacent boxes require l≤next f. In any valid order, first values are non-decreasing because f≤l≤next f. For equal first f, every box except possibly the last must have l=f. Sorting by BOTH (f,l) therefore puts constant boxes first and yields a valid order whenever any exists; checking neighbors is necessary and sufficient. Equality is allowed.

Own example 1 has intervals(4,5),(2,2),(5,8); order(2,2),(4,5),(5,8) fits, including equal boundary 5. Example 2 has nested(2,6),(4,5), so neither order works. One internally decreasing box makes the entire answer NO, regardless of its endpoints.

Let M=Σkᵢ,K=max kᵢ,I=input bytes,W=longest input line. Seven comparison-sort implementations take O(I+M+n*log(n+1)) complete worst-case time. Optimized Java instead calls Java 8 Arrays.sort(int[]) on packed primitive keys; its dual-pivot recursion has no heap/depth fallback in the pinned JDK. We state the CONSERVATIVE worst bound O(I+M+n²), not a claim that these n≤100 fixtures attain quadratic behavior. The basic Java long[][] uses the OBJECT/comparator sort, not the primitive-key overload. All table variables are defined here.

Native C++/Go/Java basic sources stream each box and retain only O(n) endpoints/order arrays, including sorting scratch. Simple Python retains full input tokens, one box list plus slices and n pairs:O(I+n+K) peak in the fixed-width integer domain. Basic Rust retains its full String, a temporary Vec of K sizes and n pairs/stable-sort scratch:O(I+n+K). Optimized Python retains a split CURRENT LINE and generator frame until tokens is deleted, plus n packed keys/sort scratch:O(W+n), not input-independent O(n); canonical kᵢ≤100 bounds W. Optimized Java and C-stdio Rust store O(n) keys/pairs plus bounded token/parser storage; sort stack/scratch is included.

## Optimized solutions

Java and Python encode the first and last size as (first << 14) + last. Each size is below 2¹⁴. The largest key is 163850000 and fits in a signed 32-bit integer. Sorting these keys compares first sizes and breaks ties by last size. Rust keeps pairs, reads through C stdio and sorts in place. All three check internal order while scanning.

## Language notes

Java and Python reduced time and memory. Rust reduced memory at equal time. Equal endpoints are allowed, so the final scan rejects only a strict overlap.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2144_sorting.cpp](2144_sorting.cpp) | G++ 13.2 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.015 s | 168 KB | 11309245 |
| [2144_sorting.go](2144_sorting.go) | Go 1.14 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.031 s | 1328 KB | 11294957 |
| [2144_sorting.java](2144_sorting.java) | Java 1.8 | sorting | O(I+M+n*log(n+1)) | AC | 0.187 s | 6916 KB | 11309246 |
| [2144_sorting.py](2144_sorting.py) | Python 3.12 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.093 s | 1040 KB | 11309247 |
| [2144_sorting.rs](2144_sorting.rs) | Rust 1.75 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.015 s | 320 KB | 11309248 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2144_sorting_optimized.java](2144_sorting_optimized.java) | Java 1.8 | sorting | O(I+M+n²) | AC | 0.109 s | 2064 KB | 11308445 |
| [2144_sorting_optimized.py](2144_sorting_optimized.py) | Python 3.12 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.078 s | 484 KB | 11341880 |
| [2144_sorting_optimized.rs](2144_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(I+M+n*log(n+1)) | AC | 0.015 s | 76 KB | 11325121 |
