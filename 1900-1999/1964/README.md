# 1964. Minimum intersection from size bounds

[Timus 1964](https://acm.timus.ru/problem.aspx?space=1&num=1964) · difficulty 172 · math

Original problem from Open Ural FU Personal Contest 2013 | by Alexander Ipatov.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A universe has n distinct elements. For k subsets, only lower bounds
a_i on their sizes are known: subset i must contain at least a_i
elements. Find the smallest possible number of elements belonging to
all k subsets simultaneously. The subsets may overlap arbitrarily.
Limits: 1 second, 64 MB.

## Input

n,k on the first line, with 1≤n≤10⁹ and 2≤k≤20. The second line gives
k integers a_i, each satisfying 1≤a_i≤n.

## Output

One integer: the minimum possible size of the intersection of all k sets.

## Checking

Outputs are compared token by token.

## Examples

```
12 3
10 9 11
```

```
6
```

```
9 3
7 6 5
```

```
0
```

## Solution

In the first example the three sets can omit at most 2, 3 and 1 elements. Disjoint omissions leave six common elements. In the second, the omissions of sizes 2, 3 and 4 can cover all nine.

Work with complements. Write b_i=n−a_i. At most b_i elements can be
absent from set i. An element outside the common intersection must be
absent from at least one set. The union of all complements has size
at most min(n,Σb_i), so the intersection has size at least

max(0,n−Σb_i) = max(0,Σa_i−(k−1)n).

This bound is attainable, not merely necessary. Label the elements
0,…,n−1 cyclically. Give the first complement the first b_1 consecutive
labels, the next complement the following b_2 labels, and so on, wrapping
around modulo n. Each b_i<n, so that complement has exactly b_i distinct
elements and the corresponding original set has exactly a_i elements.
These exact sizes also satisfy the required lower bounds.

If Σb_i<n, the assigned complements are disjoint and their union has
Σb_i elements. If Σb_i≥n, the consecutive walk visits all n labels, so
the union is the entire universe. In both cases its size is min(n,Σb_i),
and the common intersection reaches the lower bound.

The program only computes this number. Start with n, subtract each
n−a_i, then clamp the final result to zero. Constructing the actual
subsets is useful for the proof but unnecessary for the output.

The basic implementations take O(k) time and store k lower bounds. The accumulator takes O(1) space.

The size bounds are lower bounds, not exact observations or probabilities.
Do not assume independent membership, add pairwise intersections, or use
only the smallest set. Negative lower bounds on the intersection mean
zero. Although the final answer is at most n, intermediate sums can
approach 20·10⁹ and the subtraction can go below −2³¹. Use signed 64-bit
arithmetic. When all a_i=n, the answer is n, not zero.

## Optimized solutions

C++ uses formatted C input and subtracts each deficit immediately, so it only needs constant working space. Java switches from Scanner to buffered tokenization and retains its O(k) array. Both take O(k) time and improved both measured metrics.

## Language notes

Go and Rust use signed 64-bit arithmetic. Python uses arbitrary-precision integers. Python and Rust also hold the full input. These three basics already meet the targets.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1964_math.cpp](1964_math.cpp) | G++ 13.2 x64 | math | O(k) | AC | 0.031 s | 408 KB | 11292204 |
| [1964_math.go](1964_math.go) | Go 1.14 x64 | math | O(k) | AC | 0.031 s | 1120 KB | 11292206 |
| [1964_math.java](1964_math.java) | Java 1.8 | math | O(k) | AC | 0.125 s | 1648 KB | 11304242 |
| [1964_math.py](1964_math.py) | Python 3.12 x64 | math | O(k) | AC | 0.078 s | 476 KB | 11304244 |
| [1964_math.rs](1964_math.rs) | Rust 1.75 x64 | math | O(k) | AC | 0.031 s | 236 KB | 11292211 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1964_math_optimized.cpp](1964_math_optimized.cpp) | G++ 13.2 x64 | math | O(k) | AC | 0.015 s | 108 KB | 11307259 |
| [1964_math_optimized.java](1964_math_optimized.java) | Java 1.8 | math | O(k) | AC | 0.093 s | 524 KB | 11307263 |
