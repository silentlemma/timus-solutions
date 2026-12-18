# 1590. Counting distinct substrings

[Timus 1590](https://acm.timus.ru/problem.aspx?space=1&num=1590) · difficulty 186 · strings

Original problem by Alexey Zhevak, from the ACM ICPC 2007–2008 NEERC Eastern Subregional Contest, Yekaterinburg, October 27, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given a nonempty string of `N ≤ 5000` lowercase Latin letters, count its distinct nonempty contiguous substrings. Time limit: 2 seconds. Memory limit: 64 MB.

## Input

The string.

## Output

The number of distinct substrings.

## Checking

Print one decimal integer. Exact comparison normalizes line endings and strips trailing whitespace. Leading spaces and extra tokens matter. Tests include repeated blocks, a Fibonacci word and a single letter repeated 5000 times.

## Examples

### Example 1

Input:

```
abbab
```

Output:

```
11
```

## Solution

The preferred simple algorithm sorts all suffixes lexicographically.
The suffix starting at position `i` has `N−i` nonempty prefixes. If its longest common prefix (LCP) with the preceding sorted suffix has length k,
the previously seen nonempty prefixes are exactly those of lengths 1 through k.
Indeed, suffixes sharing a prefix form a contiguous interval in sorted order. Thus the answer is `N(N+1)/2` minus the
sum of LCP lengths of adjacent sorted suffixes. The first suffix contributes
all its prefixes. This counts every distinct substring once.

The five files implement this direct algorithm. Sorting
may compare `O(N)` characters per comparison, so worst-case time is
`O(N² log N)`. C++ string views, Go slices and Rust borrowed slices require
`O(N)` auxiliary storage. Java 8 substrings and Python bytes slices are
copies, requiring `O(N²)` storage. Python finds each adjacent LCP by binary
search on prefix equality, using C-level byte comparisons; this retains
the stated time bound. All five implementations pass the judge.

## Optimized solutions

A suffix automaton groups substrings by their sets of ending positions. Each non-root state v contributes one suffix of its longest representative for each length from len(link(v))+1 through len(v). Summing those interval sizes counts every distinct substring once. Cloning a state splits its interval while copying outgoing transitions. With 26 letters this takes O(N) total time and space. At most 2N states are needed, and the answer cannot exceed 12,502,500.

## Language notes

In C++ and Go, suffix sorting meets the target. Dense automata are also shown as basic alternatives. C++ sorting saves memory at equal time. The Go automaton uses more memory despite a shorter time.

Java uses dense transitions, Python packs indices in 16 bits and Rust scans sparse lists of at most 26 edges. Compared with sorting, these automata recorded lower times. Java and Python also used less memory, while Rust used more. One timer tick alone cannot establish a stable speedup.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1590_sorting_strings.cpp](1590_sorting_strings.cpp) | G++ 13.2 x64 | sorting, strings | O(N² log N) | AC | 0.015 s | 508 KB | 11308193 |
| [1590_sorting_strings.go](1590_sorting_strings.go) | Go 1.14 x64 | sorting, strings | O(N² log N) | AC | 0.031 s | 1228 KB | 11341580 |
| [1590_sorting_strings.java](1590_sorting_strings.java) | Java 1.8 | sorting, strings | O(N² log N) | AC | 0.187 s | 28464 KB | 11308195 |
| [1590_sorting_strings.py](1590_sorting_strings.py) | Python 3.12 x64 | sorting, strings | O(N² log N) | AC | 0.109 s | 14664 KB | 11308191 |
| [1590_sorting_strings.rs](1590_sorting_strings.rs) | Rust 1.75 x64 | sorting, strings | O(N² log N) | AC | 0.031 s | 304 KB | 11341581 |
| [1590_strings.cpp](1590_strings.cpp) | G++ 13.2 x64 | strings | O(N) | AC | 0.015 s | 1428 KB | 11287986 |
| [1590_strings.go](1590_strings.go) | Go 1.14 x64 | strings | O(N) | AC | 0.015 s | 2328 KB | 11287991 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1590_strings_optimized.java](1590_strings_optimized.java) | Java 1.8 | strings | O(N) | AC | 0.093 s | 2412 KB | 11287997 |
| [1590_strings_optimized.py](1590_strings_optimized.py) | Python 3.12 x64 | strings | O(N) | AC | 0.093 s | 1120 KB | 11326686 |
| [1590_strings_optimized.rs](1590_strings_optimized.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.015 s | 504 KB | 11308189 |
