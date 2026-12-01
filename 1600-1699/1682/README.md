# 1682. Crazy Professor

[Timus 1682](https://acm.timus.ru/problem.aspx?space=1&num=1682) · difficulty 537 · dsu

Original problem by Pavel Egorov, from the Tenth Ural State University Open Personal Contest, February 28, 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

The numbers 1, 2, 3, … are written one by one. A new number a is joined
to every earlier number b with b + a² ≡ 0 or a + b² ≡ 0 (mod k). Print
the number after which the graph first has a cycle, or −1 if it never
does.

Time limit: 1 second. Memory limit: 64 MB.

## Input

k (1 ≤ k ≤ 100000).

## Output

That number.

## Checking

The repository uses `judging: tokens`: exactly one output token must match the expected integer text. Whitespace layout and the final newline do not matter; leading zeros, a plus sign, missing or extra tokens do not match. The answer is the vertex number after adding all its incident edges to earlier vertices, not an edge count or a cycle length. The two congruences specify one undirected edge when both hold, never two parallel edges. Although the required output allows −1, the triangle k, 2 k, 3 k proves a cycle for every legal k. Our example is k=7; the former published k=2 example remains as test 14.

## Examples

### Example 1

Input:

```
7
```

Output:

```
10
```

## Solution

Whether two numbers are joined depends only on their residues. Every
residue r has the partner s = −r² mod k, and all numbers with residue
r are joined to all numbers with residue s. If s ≠ r, two numbers of
each residue already form a 4-cycle; if s = r, three numbers of residue
r form a triangle. Both happen by the number 3 k, so a cycle always
appears and −1 is never printed.

So simulate. Keep the numbers written so far grouped by residue and a
disjoint-set union over the numbers. For a new number a with residue r,
the earlier neighbours are the numbers with residue −r² mod k, together
with those whose residue s satisfies s² ≡ −r; the residues s with a
given −s² mod k are listed in advance. Add the edges one by one: an
edge between two numbers already in one tree closes the first cycle,
and a is the answer. Any other edge joins two trees, which happens
fewer than 3 k times in total, so the work is `O(k log k)`.

Pitfalls:

- the two conditions can name the same residue; take it once, or the
  same edge counts twice and makes a false cycle;
- for k = 1 every pair is joined and the answer is 3;
- r · r approaches 10¹⁰, beyond 32 bits, so square residues in 64-bit
  arithmetic.

The answers match an independent accepted implementation for every
k ≤ 299 and for 34 larger k.

## Optimized solutions

C++, Go and Rust retain the residue-class simulation but replace nested vectors with flat chains. Precompute F(s)=−s² mod k, a head per target residue and one next pointer per residue. A second head array and one next pointer per written number enumerate earlier numbers of a residue. For new a, first process class F(a mod k), then the reverse-square classes pointing to a mod k, skipping F(a mod k) there. This is exactly the union of the two congruence conditions, without per-number copying, sorting or duplicate edges. Use 32-bit indices and signed 32-bit DSU parents, with a negative component size at roots, union by size and path compression. Grow the vertex arrays only as numbers are written; do not allocate every possible vertex in advance. Squares are computed in 64 bits because (k−1)² can exceed 32 bits. The implementation uses the bound 3 k from the triangle k, 2 k, 3 k. For k ≥ 3, F(1) = k − 1, so those two residue classes form a four-cycle once each appears twice, by 2 k − 1. Before the first cycle every processed edge joins two trees, so fewer than 3 k edges succeed; the reverse residue lists are traversed at most three times each. Time O(k α(k)), space O(k+a) for a≤3 k. Rust also uses bounded C-runtime I/O and a C entry point. All simple files remain; Java/Python reuse bases.

The Java and CPython teaching files provide their families’ current coverage without identical optimized copies, but by different admission methods. Java uses ordinary ranks; CPython uses the exact-interpreter sparse-reference override. The detailed limits and the qualitative Go decision appear in Language notes below. All distinct teaching sources remain for correctness and clarity.

## Language notes

The teaching versions group residues in nested lists/vectors and use path compression without union by size, giving the stated conservative O(k log k) bound. C++ copies/sorts/uniques neighbour classes, Go copies only when adding the missing forward class, Java/Rust copy and check membership, and Python builds a set union. Their total temporary residue-list work is O(k log k) or better because each inverse list is visited at most three times. Parent and written-vertex storage is O(a), inverse classes O(k), with a≤3 k: total O(k+a)=O(k), including the container headers. Java reserves its parent array for 3 k+2 entries up front; other teaching parent arrays grow. Iterative find avoids recursion depth.

The flat C++/Go/Rust alternatives store four k-entry 32-bit arrays (square, reverse head, reverse next, written head), plus growing signed-32-bit parents and unsigned-32-bit written links. Reverse nodes encode residue s as s+1 so zero is a null link; written vertices start at one. Each forward/reverse class is processed exactly once per vertex: the repeated forward class is skipped in the reverse list. Prior written lists contain only earlier vertices, so no self-loops are introduced. Squaring uses 64 bits; (k−1)²≤9999800001, indices/sizes≤3 k≤300000 fit the stored 32-bit types. Every edge before the first closing edge joins components, so there are O(k) join attempts; each reverse list is visited at most three times. Union by size plus path compression gives O(k α(k)) work and O(k+a) storage, matching the accepted C++ reference. C-runtime Rust I/O keeps its SAFETY comments.

Current coverage follows the shared [rating criteria](../../RATING_CRITERIA.md). All rows use at least 1024 KB, so both metrics are required. C++ uses its flat alternative (time 1/48, memory 3/48); its teaching source misses the usual thresholds. Java teaching #11328289 at 0.203 s / 26420 KB has time place 3/12 and memory 6/12, both top ten: its obsolete asterisk is removed. Python teaching #11288840 at 0.359 s / 27804 KB has FOUR exact CPython rivals; choose third #10762000 at 0.453 s / 41132 KB. Limits are max(0.52095 s, 0.468 s tick)=0.52095 s and 47301.80 KB. It passes that override, not a top-ten alternative. Its displayed family rank 1/7 does not replace the sparse test. Rust’s one exact rival #10760819 at 0.031 s / 8080 KB gives limits 0.046 s / 9292.00 KB; the flat 0.015 s / 3380 KB version passes, while teaching 0.109 s / 12944 KB remains for explanation.

Go has no eligible rivals even after same-language fallback. Its numerical rating is unknown, not a measured failure or an empty-sample pass. The current fast file is accepted #11315699, approved by individual qualitative comparison with C++ #11315690 for the same residue-chain algorithm and bounds. This review is bound to current source and statement hashes; it is not a cross-language time/memory rank. The Go asterisk remains to indicate unknown numerical rating, while the applied qualitative approval covers the language. All source bytes and Accepted/compiler/time/memory pairs are unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1682_dsu.cpp](1682_dsu.cpp) | G++ 13.2 x64 | dsu | O(k log k) | AC | 0.062 s | 7344 KB | 11288833 |
| [1682_dsu.go](1682_dsu.go) | Go 1.14 x64 | dsu | O(k log k) | AC | 0.062 s | 15044 KB | 11288837 |
| [1682_dsu.java](1682_dsu.java) | Java 1.8 | dsu | O(k log k) | AC | 0.203 s | 26420 KB | 11328289 |
| [1682_dsu.py](1682_dsu.py) | Python 3.12 x64 | dsu | O(k log k) | AC | 0.359 s | 27804 KB | 11288840 |
| [1682_dsu.rs](1682_dsu.rs) | Rust 1.75 x64 | dsu | O(k log k) | AC | 0.109 s | 12944 KB | 11288844 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1682_dsu_optimized.cpp](1682_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O(k α(k)) | AC | 0.015 s | 3076 KB | 11315690 |
| [1682_dsu_optimized.go](1682_dsu_optimized.go) \* | Go 1.14 x64 | dsu | O(k α(k)) | AC | 0.031 s | 6364 KB | 11315699 |
| [1682_dsu_optimized.rs](1682_dsu_optimized.rs) | Rust 1.75 x64 | dsu | O(k α(k)) | AC | 0.015 s | 3380 KB | 11315696 |

\* Accepted; numerical rating is unknown because no eligible Go rivals exist. An applied qualitative algorithm review covers this position.
