# 1579. Coat Transportation

[Timus 1579](https://acm.timus.ru/problem.aspx?space=1&num=1579) · difficulty 499 · greedy

Original problem by Alexander Kokovin, from the USU Junior Contest (the Fourteenth Open Team Programming Contest for Schoolchildren of the Sverdlovsk Region), October 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

N ≤ 10⁵ coats with sizes given in non-decreasing order are carried out
of a shop by wearing them one over another. A coat fits over another
only if its size is larger by more than R. Split the coats into the
fewest trips and print each trip as its number of coats and their
numbers in increasing order.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains integers N and R, with 1 ≤ N ≤ 10⁵ and 0 ≤ R ≤ 10⁹. The next line contains N nonnegative integer sizes, each at most 10⁹, in nondecreasing order. Coats are numbered 1…N in this input order.

## Output

The number K of trips, then K lines with the coats of each trip. Any
best answer is accepted.

## Checking

Print K, then K trip lines: each starts with its positive coat count, followed by that many increasing 1-based indices, separated by single spaces. Any optimal partition is allowed. The repository semantic checker tokenizes whitespace and compares K with the fixture/reference optimum, then checks every index is in 1…N and appears exactly once, each declared count matches, indices in a trip increase, and consecutive sizes differ by strictly more than R. It rejects missing/extra tokens and invalid integers; it does not enforce line breaks or single-space layout, so emit the required layout explicitly.

## Examples

### Example 1

Input:

```
7 2
0 1 2 3 4 7 10
```

Output:

```
3
3 1 4 7
2 2 5
2 3 6
```

## Solution

Coats whose sizes all lie within R of each other can never share a
trip, so the largest number of sizes in a window [x, x + R] is a lower
bound K; two pointers over the sorted sizes find it in one pass.

K trips are also enough: deal the coats round, coat i to trip
i mod K. In a trip, the coat after coat i is coat i + K, and the K + 1
coats from i to i + K do not fit into one window, so the size of coat
i + K is more than R above the size of coat i. `O(N)`. Independent exact-cover search over valid trip subsets matched the actual simple Python implementation on 3955 small cases; the unchanged optimized Go and C++ sources also passed 68 independent inputs each, including maximum-size cases.

Pitfalls:

- the size must grow by more than R, so sizes exactly R apart cannot
  share a trip (test 04);
- with R = 0, equal sizes need separate trips (tests 03, gen 2);
- several answers are valid, so a checker tests the trips.

## Optimized solutions

The C++, Go and Rust versions keep the two-pointer window and cyclic assignment. Sizes and their nonnegative differences are at most 10⁹, so the size array takes 4 N bytes. For trip t numbered from zero, the coat numbers start at t+1 and grow by K while they are at most N. The trip contains ⌊(N−1−t)/K⌋+1 coats, so its length can be printed before enumerating the numbers. Input uses 4096-byte blocks and output uses an 8192-byte buffer. The scan and enumeration take O(N) time and the size array takes O(N) space. Java and Python use their admitted base versions.

Java and Python reuse their unchanged simple Accepted sources. Java satisfies the shared ranking target on both metrics; Python uses the sparse-cohort comparison against the eligible same-compiler rival, not an unsupported rank claim. The unchanged optimized C++ and Rust cover their families. Go has no eligible numerical rival after language fallback: its exact optimized Accepted has an individually revalidated qualitative approval against C++, while its existing numerical-unknown marker is retained.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

All implementations use the same maximum-window lower bound and cyclic assignment. Optimized C++/Go/Rust store 32-bit sizes (4 N bytes) with fixed I/O buffers; sorted nonnegative sizes make subtraction safe up to 10⁹. Output emits N indices and K≤N counts without storing all trips. Teaching versions remain available. A missing Go comparison is unknown, not a measured rating failure; qualitative approval does not create a numerical place.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1579_greedy.cpp](1579_greedy.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.109 s | 984 KB | 11287884 |
| [1579_greedy.go](1579_greedy.go) | Go 1.14 x64 | greedy | O(N) | AC | 0.093 s | 4040 KB | 11287886 |
| [1579_greedy.java](1579_greedy.java) | Java 1.8 | greedy | O(N) | AC | 0.140 s | 9960 KB | 11287889 |
| [1579_greedy.py](1579_greedy.py) | Python 3.12 x64 | greedy | O(N) | AC | 0.203 s | 19332 KB | 11287887 |
| [1579_greedy.rs](1579_greedy.rs) | Rust 1.75 x64 | greedy | O(N) | AC | 0.046 s | 7672 KB | 11287890 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1579_greedy_optimized.cpp](1579_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.015 s | 512 KB | 11315408 |
| [1579_greedy_optimized.go](1579_greedy_optimized.go) \* | Go 1.14 x64 | greedy | O(N) | AC | 0.015 s | 1232 KB | 11315410 |
| [1579_greedy_optimized.rs](1579_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(N) | AC | 0.015 s | 600 KB | 11315417 |

\* Accepted; no eligible numerical Go comparison exists. The unchanged exact source has qualitative approval against C++; its unresolved numerical marker is retained.
