# 1779. A graph with no three equal degrees

[Timus 1779](https://acm.timus.ru/problem.aspx?space=1&num=1779) · difficulty 344 · constructive

Original problem by Ivan Burmistrov, from the XV Open USU Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Build a friendship graph on n students in which no three students have
the same number of friends, or report that none exists.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

n (3 ≤ n ≤ 200).

## Output

Print the number k of friendships on the first line, followed by exactly k lines of endpoint pairs. Students are numbered 1..n. Friendship is undirected: no self-loops or repeated unordered pairs, and every degree must occur at most twice, including degree zero. Any valid graph is accepted, not only our construction. The prescribed impossible-case output is the single token -1; our construction proves that every legal n has a graph.

## Checking

The checker requires a count k on its own line followed by exactly k lines of two endpoints. It accepts unsigned decimal digits, leading zeros and flexible spacing within a line. It checks bounds, rejects loops and repeated unordered pairs, and counts degree frequencies over all n vertices, including isolated ones. The order and orientation of the edges may vary. Only a reference file containing just −1 triggers the special case requiring a single line with -1. This trusts the reference instead of proving impossibility. Every valid n admits a construction here.

## Examples

### Example 1

Input:

```
8
```

Output:

```
12
1 2
1 3
1 4
1 5
1 6
1 7
2 3
2 4
2 5
2 6
3 4
3 5
```

## Solution

Connect i < j when i + j > n. The i candidates for vertex i have labels from n−i+1 to n. Discard i itself exactly when 2i > n, so the degree is dᵢ = i − [2i > n]. Each degree from 1 to n−1 occurs once except ⌊n/2⌋, which occurs twice. A graph therefore exists for every valid n. Half the degree sum is k = ⌊n/2⌋·⌈n/2⌉ = ⌊n²/4⌋, at most 10000 edges. For n = 2h we get h² edges and for n = 2h+1 we get h(h+1).

The basic versions examine at most n(n−1)/2 ≤ 19900 pairs and use O(n²) time and storage. C++ and Go keep pair arrays, Java builds a StringBuilder, Python retains the pairs, lines and joined text, and Rust stores a vector of pairs and formatted output. Each endpoint needs at most three digits and the count at most five. Readers that keep the input line also use O(I) space for its I bytes.

The example for n = 8 uses the complementary graph with i + j ≤ 8. Its 12 edges give degrees 6, 5, 4, 3, 3, 2, 1, 0. The isolated student is allowed. The programs produce 16 edges instead. The checker accepts both graphs.

## Optimized solutions

Rust computes the number of edges as ⌊n/2⌋·⌈n/2⌉, then for each i prints j from max(i+1, n−i+1) through n. This enumerates exactly the pairs with i < j and i + j > n without saving them.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Rust** — same time, less memory.

## Language notes

The optimized version writes edges to a buffered stream, so the edge list uses constant working space. The input line still occupies O(I) bytes.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1779_constructive.cpp](1779_constructive.cpp) | G++ 13.2 x64 | constructive | O(n^2) | AC | 0.015 s | 268 KB | 11328303 |
| [1779_constructive.go](1779_constructive.go) | Go 1.14 x64 | constructive | O(n^2) | AC | 0.015 s | 2140 KB | 11289749 |
| [1779_constructive.java](1779_constructive.java) | Java 1.8 | constructive | O(n^2) | AC | 0.109 s | 2568 KB | 11289754 |
| [1779_constructive.py](1779_constructive.py) | Python 3.12 x64 | constructive | O(n^2) | AC | 0.093 s | 1952 KB | 11289751 |
| [1779_constructive.rs](1779_constructive.rs) | Rust 1.75 x64 | constructive | O(n^2) | AC | 0.015 s | 644 KB | 11289755 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1779_constructive_optimized.rs](1779_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n²) | AC | 0.015 s | 216 KB | 11310555 |
