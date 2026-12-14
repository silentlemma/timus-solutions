# 1837. Distances Through Shared Teams

[Timus 1837](https://acm.timus.ru/problem.aspx?space=1&num=1837) · difficulty 60 · bfs

Original problem: folklore, from the Fifteenth Ural Championship in Sports Programming, April 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Isenbaev's number is 0 for the contestant named `Isenbaev`, 1 for Isenbaev's
teammates, 2 for their teammates who never played with Isenbaev, and so
on. Given the teams, print the number of every contestant, or
"undefined" if there is no chain of teams to Isenbaev.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The first line contains n alone (1 ≤ n ≤ 100). Each of the next n lines contains one team of three nonempty surnames made of English letters (an uppercase letter
followed by lowercase ones, at most 20 letters). Isenbaev's surname is
"Isenbaev".

## Output

Every contestant with the number, sorted by surname.

## Checking

Repository tests compare whitespace-separated tokens exactly, in order. Surnames, numeric distances and lowercase undefined must match; extra, missing or reordered tokens fail. Line breaks may vary locally. The required output format is one surname and its result per line, sorted lexicographically.

## Examples

### Example 1

Input:

```
4
Isenbaev Alder Birch
Birch Cedar Dogwood
Cedar Elm Fir
Maple Oak Pine
```

Output:

```
Alder 1
Birch 1
Cedar 2
Dogwood 2
Elm 3
Fir 3
Isenbaev 0
Maple undefined
Oak undefined
Pine undefined
```

## Solution

Connect contestants who share a team. Every edge is one teammate step, so BFS from Isenbaev assigns shortest distances. A vertex receives its distance before it enters the FIFO queue; induction over queue layers proves that its first discovery is shortest. Unreachable contestants are undefined. If Isenbaev never occurs, do not insert an extra output contestant: all input names remain undefined. Ordered maps or a final sort produce lexicographic surname order.

Let V≤3n and M be stored adjacency entries, including duplicates and self entries where present. Each team contributes at most nine entries in the simple list versions and six nonself entries in compact numbered lists, so M=O(n) even for repeated teams. Set versions deduplicate entries. Array-indexed BFS itself costs O(V+M); marking on enqueue prevents repeated queue insertions, not scans of duplicate adjacency entries. In test 11, 100 copies of one team still enqueue only three vertices but compact lists scan 600 entries, versus six for a single team.

With surname length at most 20, ordered-map versions cost O(n log(n+1)); versions using hash maps/sets have expected O(n log(n+1)) including final sorting or ordered graph lookups, with a conservative collision worst case O(n²). This qualification applies to simple Go/Java/Python/Rust and compact Go/Python. C++ and compact Java/Rust use ordered containers. Graphs, maps, distance arrays, queues and collected output require O(V+M)=O(n) auxiliary space. Simple Python and both Rust programs also retain whole input, O(I) bytes. Compact Python streams lines; its current-line buffer adds O(B) for the largest line, bounded by the ordinary three-name line format. Reading costs O(I); canonical bounded tokens give I=O(n).

In the own example Birch has distance 1, Cedar 2 and Elm 3. Maple, Oak and Pine belong to a disconnected team. Duplicate teams or harmless self entries cannot shorten a correct distance. ASCII uppercase-first surnames have the same ordering as their byte forms.

## Optimized solutions

C++, Java and Rust replace names in adjacency lists and the queue with integer IDs. Ordered name-to-ID maps preserve output order. C++ scans into a 21-byte name buffer; Java uses a 1024-byte BufferedInputStream, a 20-character token array and primitive head/neighbor/nextEdge lists; Rust retains its input String and writes through BufWriter. Each Java edge array has 6n slots; the queue has exactly V slots for the V distinct surnames, where V ≤ 3n. Duplicate edges remain in these lists and are scanned; a discovered vertex is queued once.

Go uses a word scanner with a 1024-byte token buffer rather than fmt.Fscan, hash IDs, integer adjacency and distance arrays, then sorts names for output. Each legal surname is at most 20 bytes, well within the token buffer. Python keeps surname bytes, reads team tokens by line, deduplicates teammate edges with sets and uses a growing discovery list as the queue; the teaching version retains strings and uses deque. Both compute the same shortest distances.

Recorded comparisons: C++: equal time with less memory; Go: equal time with less memory; Java: lower time and memory; Rust: lower time and memory; Python: lower time and memory. These are paired judge observations, not a portable speed guarantee.

## Language notes

The common [rating criteria](../../RATING_CRITERIA.md) apply uniformly: ordinary top ten OR top 15%, time only below 1024 KB; the prescribed exact-compiler small-cohort reference and one-tick time allowance replace ranks when applicable. Foreign times below 0.015 s are excluded before cohorts; our shorter times are floored.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1837_bfs.cpp](1837_bfs.cpp) | G++ 13.2 x64 | bfs | O(n log(n+1)) time; O(n) space | AC | 0.015 s | 552 KB | 11303519 |
| [1837_bfs.go](1837_bfs.go) | Go 1.14 x64 | bfs | Expected O(n log(n+1)) time; O(n) space | AC | 0.031 s | 1420 KB | 11290519 |
| [1837_bfs.java](1837_bfs.java) | Java 1.8 | bfs | Expected O(n log(n+1)) time; O(n) space | AC | 0.171 s | 4192 KB | 11290524 |
| [1837_bfs.py](1837_bfs.py) | Python 3.12 x64 | bfs | Expected O(n log(n+1)) time; O(n+I) space | AC | 0.093 s | 604 KB | 11303521 |
| [1837_bfs.rs](1837_bfs.rs) | Rust 1.75 x64 | bfs | Expected O(n log(n+1)) time; O(n+I) space | AC | 0.046 s | 468 KB | 11290528 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1837_bfs_optimized.cpp](1837_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O(n log(n+1)) time; O(n) space | AC | 0.015 s | 240 KB | 11333976 |
| [1837_bfs_optimized.go](1837_bfs_optimized.go) | Go 1.14 x64 | bfs | Expected O(n log(n+1)) time; O(n) space | AC | 0.031 s | 964 KB | 11303796 |
| [1837_bfs_optimized.java](1837_bfs_optimized.java) | Java 1.8 | bfs | O(n log(n+1)) time; O(n) space | AC | 0.109 s | 656 KB | 11303642 |
| [1837_bfs_optimized.rs](1837_bfs_optimized.rs) | Rust 1.75 x64 | bfs | O(n log(n+1)) time; O(n+I) space | AC | 0.031 s | 264 KB | 11303643 |
| [1837_bfs_optimized.py](1837_bfs_optimized.py) | Python 3.12 x64 | bfs | Expected O(n log(n+1)) time; O(n) space | AC | 0.078 s | 560 KB | 11335671 |
