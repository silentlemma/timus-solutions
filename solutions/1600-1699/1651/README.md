# 1651. A shortest walk preserving edge order

[Timus 1651](https://acm.timus.ru/problem.aspx?space=1&num=1651) · difficulty 346 · dp

Original problem by Vladimir Yakovlev (idea by Magaz Asanov), from the NEERC 2008 Eastern Subregional Quarterfinal.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A walk p in a directed graph is given by its list of n vertices. Find a
walk q from the same first vertex to the same last vertex whose edges
are edges of p taken in the same order, with as few edges as possible.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The directed graph has no loops or parallel edges. The first line contains n (2 ≤ n ≤ 100000). The following lines contain n vertex numbers from 1 to 10000, separated by spaces or line breaks. Consecutive numbers are distinct.

## Output

The vertices of q separated by spaces; q may be a single vertex.

## Checking

The repository uses `judging: checker`, not exact output matching. Any shortest valid vertex list is accepted. The checker parses integer tokens, checks nonempty output and the two endpoints, computes the optimum by scanning input edges left to right, then greedily matches each proposed edge to the earliest unused matching input edge. This enforces strictly increasing edge-occurrence positions and is sufficient because the earliest match leaves the largest remaining suffix. It ignores the reference-output argument; alternative optimal lists need not match the fixture. Whitespace, leading zeros and an explicit plus sign are accepted by integer parsing; nonintegers, wrong endpoints, missing/out-of-order edges and nonminimum length fail. Test 08 has two optimal answers, `1 2 4` and `1 3 4`. An independent small-input oracle enumerates edge-occurrence subsets rather than either DP recurrence.

## Examples

### Example 1

Input:

```
5
4 6 8 4 8
```

Output:

```
4 8
```

## Solution

Position i of the list stands for "at vertex pᵢ, free to use edges of p
from the i-th on". From there q may take any later edge that starts at
pᵢ, that is an edge (pⱼ, pⱼ₊₁) with j ≥ i and pⱼ = pᵢ, and continue
from position j + 1. Arriving at the last vertex anywhere ends q, since
going on can only add edges.

So dp[i] = 0 when pᵢ is the last vertex, and otherwise
dp[i] = 1 + min dp[j + 1] over j ≥ i with pⱼ = pᵢ. Going from right to
left, a table indexed by vertex keeps that minimum for the suffix, so
each position costs O(1); remembering the chosen j rebuilds q from
position 0. When the first and last vertices coincide, q is that single
vertex. `O(n)`.

Among equally short walks the program keeps the latest jump for a
vertex. This makes all seven solutions deterministic; any optimal walk
is valid. The checker verifies the endpoints, the edge order, and the
minimum length, computed independently by scanning edges left to right.

Pitfalls:

- a closed walk shrinks to its single vertex (test 03);
- different optimal vertex lists must all be accepted (test gen3);
- a valid q may revisit the destination; a shortest q cannot, since
  truncating at its first arrival removes edges. This does not mean
  stopping the scan of p at its first destination occurrence: later
  edges can yield a shorter q, as in the displayed example;
- the jump target is the position after the chosen edge, j + 1, not j.

The suffix implementation and the actual checker are independently checked against exhaustive edge-occurrence subset enumeration on small walks; maximum cases separately exercise the 9999-edge bound and jump indices above 65535. These are local correctness checks, not new judge timings.

Let U=10000 be the label universe and V≤U the number of distinct input vertices. The array-based teaching versions initialize two U+1 tables and store chain, dp and reconstruction arrays of length n: O(n+U) time and O(n+U) auxiliary records, including reconstruction storage. Python instead uses a dictionary with at most V entries plus O(n) lists and retains split raw input of I bytes; expected time O(n+V+I), space O(n+V) records plus input/output bytes. Rust retains raw input String and a parsed vector. Parsing adds O(I) work in every language. Output has at most V vertices: deleting a repeated-vertex loop preserves the order of all remaining input edge occurrences, so a minimum walk is simple. Fixed U makes the usual shorthand O(n) valid, but it hides the lookup-table initialization and storage.

## Optimized solutions

Both compact versions retain the same suffix recurrence, replacing the full dp array with one suffix-distance scalar. Vertex labels and best distances use uint16; a simple optimum has at most V−1≤9999 edges, below sentinel 10000. Jump positions may reach n−1=99999 and therefore need 32 bits, not 16. C++ uses static chain[100000], jump[100000], best[10001], next_at[10001] and a 4096-byte input buffer. These arrays reserve 664102 bytes of element payload in total, before scalar/alignment/stdio storage, even for a small input or equal endpoints. The equal-endpoint branch skips filling jump/best, not their static reservation. Its time is O(n+U+I), explicit reserved storage O(MAX_LENGTH+U).

Go allocates a uint16 chain of actual length n and a uint32 jump slice only when the endpoints differ. Its per-label best/nextAt arrays have 10001 elements (uint16/uint32), with Scanner input and an eight-byte digit buffer plus buffered output. A closed walk therefore avoids constructing the dynamic jump slice, unlike the C++ static reservation. Its storage is O(n+U) records and time O(n+U+I). Both keep the latest jump on equal distance, but the checker accepts any optimum. All simple versions remain available.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Go** — less time, less memory.

## Language notes

Teaching C++/Java store 32-bit integer arrays; Go/Rust teaching position/distance arrays use platform-sized int/usize, and Rust additionally retains parsed input and builds output strings. Python keeps boxed integers, split byte tokens, dp/step lists, a vertex-to-pair dictionary and the output list. These costs explain why equal recurrence does not imply equal retained storage. Compact C++ and Go use distinct fixed/dynamic allocation as described above.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1651_dp.cpp](1651_dp.cpp) | G++ 13.2 x64 | dp | O(I+n+U) time; O(n+U) records plus retained input/output | AC | 0.062 s | 1424 KB | 11328287 |
| [1651_dp.go](1651_dp.go) | Go 1.14 x64 | dp | O(I+n+U) time; O(n+U) records plus retained input/output | AC | 0.078 s | 4176 KB | 11288522 |
| [1651_dp.java](1651_dp.java) | Java 1.8 | dp | O(I+n+U) time; O(n+U) records plus retained input/output | AC | 0.125 s | 2188 KB | 11288524 |
| [1651_dp.py](1651_dp.py) | Python 3.12 x64 | dp | Expected O(I+n+V) time; O(n+V) records plus input/output bytes | AC | 0.156 s | 16708 KB | 11288523 |
| [1651_dp.rs](1651_dp.rs) | Rust 1.75 x64 | dp | O(I+n+U) time; O(n+U) records plus retained input/output | AC | 0.046 s | 3836 KB | 11328288 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1651_dp_optimized.cpp](1651_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(I+n+U) time; O(MAX_LENGTH+U) reserved storage | AC | 0.015 s | 732 KB | 11310342 |
| [1651_dp_optimized.go](1651_dp_optimized.go) | Go 1.14 x64 | dp | O(I+n+U) time; O(n+U) records plus retained input/output | AC | 0.046 s | 2080 KB | 11344171 |
