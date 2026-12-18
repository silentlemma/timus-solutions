# 1604. Arrange repeated signs with minimum equal neighbours

[Timus 1604](https://acm.timus.ru/problem.aspx?space=1&num=1604) · difficulty 139 · greedy

Original problem by Alexander Ipatov (idea by Alexander Toropov), from the Ninth Ural State University Open Personal Contest, March 1, 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are k kinds of speed limit signs, nᵢ signs of kind i, at most
10000 signs in all. Place them all along a road so that drivers change
speed as often as possible: a change happens at the first sign and at
every sign that differs from the one before. Any best order is
accepted.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains k, the number of kinds (1 ≤ k ≤ 10000). The second line contains k positive integers n₁, …, nₖ separated by spaces. Their sum is at most 10000.

## Output

Print exactly n=Σnᵢ integer IDs in road order, each in 1..k, using ID i exactly nᵢ times. Maximize the changes, counting the first sign as a change. Any optimal order is valid; the example is only one witness.

## Checking

The local checker tokenizes whitespace and requires exactly n ASCII decimal integer tokens with an optional sign. It verifies every required multiplicity nᵢ; together with the length check this also excludes IDs outside 1..k. It counts equal adjacent pairs and requires exactly max(0,2 m−n−1), where m=max nᵢ, giving n−max(0,2 m−n−1) speed changes. It does not compare against the expected witness file: a different optimal order is accepted, with arbitrary spaces/newlines between IDs. Missing/extra tokens, wrong counts, invalid IDs and a suboptimal adjacency count are rejected.

## Examples

### Example 1

Input:

```
3
3 1 1
```

Output:

```
1 2 1 3 1
```

Here m=3,n=5 and the minimum equal-neighbor count is 0. The shown order uses the first kind three times and each other kind once. Swapping kinds 2 and 3 is another valid answer.

## Solution

Changing speed as often as possible means having as few equal
neighbours as possible. Let m be the largest count and n the total. The
other n − m signs split the m signs of the commonest kind into at most
n − m + 1 groups, so at least max(0, 2 m − n − 1) neighbours are equal.

A greedy order reaches this bound: always place the kind with the most
signs left, unless it was the previous sign, in which case place the
kind with the second most. A heap gives both in `O(log(k+1))`, so the whole
order takes `O(n log(k+1))`.

The greedy attains the lower bound. If a kind A has M copies and all other kinds have K in total with M>K+1, the heap alternates A with another kind until the others run out. A remains the most numerous kind after each such pair; its final suffix has exactly M−K−1 equal adjacencies.

Otherwise maintain this invariant with r signs left: the previous kind has at most floor(r/2) copies, and every other kind at most ceil(r/2). Choose a most numerous kind different from the previous one. Its new count is at most floor((r−1)/2). If r is odd, at most one eligible kind can have ceil(r/2) copies and it is chosen; every unchosen count then fits ceil((r−1)/2). If r is even, that bound is unchanged. The invariant therefore continues, and an eligible kind exists until the end. No equal adjacency occurs. This proves optimality in both cases.

The heap itself uses O(k) working storage. The C++, Java, Python and Rust basics also retain O(n) output; the Python and Rust basics additionally have O(I) input storage at peak, where I is the input byte length, including token containers. Basic Go streams the answer. Optimized Go and Java use O(k) live algorithm storage plus fixed buffers; optimized C++ always reserves 10000 integers for its heap, even when k is smaller. These are live-data bounds, not measurements of the whole process or JVM.

The tests use a checker that counts the equal neighbours and compares
them with the bound. The bound itself was checked against an exhaustive
search over all orders of small sets of signs.

Pitfalls:

- equal neighbours are unavoidable exactly when 2 m > n + 1, and the
  greedy puts them together at the end (test 05); at 2 m = n + 1 they
  can still be avoided (tests 02 and 04);
- taking the commonest kind every time without looking at the previous
  sign repeats it; taking kinds in turn ignores the counts and can run
  out of other kinds too early (test 07).

## Optimized solutions

Python uses a distinct linear construction rather than a heap. Choose a most numerous kind A and prefill an unsigned-16-bit answer array with it. In the balanced case reserve its even positions, then fill the remaining even slots and wrap to odd slots. Every other group has at most as many copies as A, so a group crossing the wrap cannot meet its own even segment. In the dominant case leave a prefix of 2M−n copies of A, then replace every second slot with the other kinds. The prefix contributes exactly max(0,2M−n−1) equal neighbors. Bounded 512-byte input and 128-ID output chunks avoid whole text copies; IDs and counts fit because k,n≤10000. Time and storage are O(k+n).

C++ packs count and kind into count·2¹⁴+kind; both fit below 2¹⁴. A fixed 10000-entry integer heap replaces pairs and prints as it goes. Go uses a typed heap to avoid interface boxing and parses bytes through bufio.Reader. Java uses an ordinary comparator class instead of a lambda and reuses the removed sign array after decreasing its count; buffered output avoids keeping the whole answer. All retain the proved greedy rule.

Rust keeps the readable BinaryHeap algorithm and output list, but converts decimal tokens directly rather than invoking the general string parser. It still retains the complete input text and output strings. The selected parser pair ties the readable basic in time and uses less memory; the redundant slower streaming heap is archived privately.

The tables retain each selected Accepted pair. C++ ties time with less memory; Go and Java use less time and memory. The linear Python algorithm improves both against the teaching heap. The redundant packed Python heap and slower streaming Rust heap have been preserved privately with their comments. The readable basic versions remain.

## Language notes

The shared [rating criteria](../../RATING_CRITERIA.md) apply independently to the retained candidate for every language; memory is ignored only when that candidate uses strictly less than 1024 KB. Basic versions need correctness and readability, and a basic that already qualifies covers its family without a duplicate.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1604_greedy.cpp](1604_greedy.cpp) | G++ 13.2 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 292 KB | 11288133 |
| [1604_greedy.go](1604_greedy.go) | Go 1.14 x64 | greedy | O(n log(k+1)) | AC | 0.031 s | 2184 KB | 11288136 |
| [1604_greedy.java](1604_greedy.java) | Java 1.8 | greedy | O(n log(k+1)) | AC | 0.156 s | 3456 KB | 11288142 |
| [1604_greedy.py](1604_greedy.py) | Python 3.12 x64 | greedy | O(n log(k+1)) | AC | 0.093 s | 1776 KB | 11288140 |
| [1604_greedy.rs](1604_greedy.rs) | Rust 1.75 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 1044 KB | 11288144 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1604_greedy_optimized.cpp](1604_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 148 KB | 11304457 |
| [1604_greedy_optimized.go](1604_greedy_optimized.go) | Go 1.14 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 1108 KB | 11304458 |
| [1604_greedy_optimized.java](1604_greedy_optimized.java) | Java 1.8 | greedy | O(n log(k+1)) | AC | 0.125 s | 1232 KB | 11304459 |
| [1604_constructive_optimized.py](1604_constructive_optimized.py) | Python 3.12 x64 | constructive | O(k+n) | AC | 0.078 s | 944 KB | 11341135 |
| [1604_greedy_parsing_optimized.rs](1604_greedy_parsing_optimized.rs) | Rust 1.75 x64 | greedy, parsing | O(n log(k+1)) | AC | 0.015 s | 1004 KB | 11341055 |

