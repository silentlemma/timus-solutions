# 1779. The Great Team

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

Print the number k of friendships on the first line, followed by exactly k lines of endpoint pairs. Students are numbered1..n. Friendship is undirected: no self-loops or repeated unordered pairs, and every degree must occur at most twice, including degree zero. Any valid graph is accepted, not only our construction. The prescribed impossible-case output is the single token -1; our construction proves that every legal n has a graph.

## Checking

The constructive checker uses tokens, not exact example text or line breaks. Normally all tokens must be nonnegative digit-only integers: one k then exactly2k endpoints. It verifies endpoint bounds, distinct endpoints, uniqueness of unordered pairs and degree multiplicities for ALL n vertices, including isolated ones. Pair order/orientation, whitespace and leading zeroes may vary; signs, fractions, extra/missing tokens and invalid graphs fail. The expected graph is ignored. Only if the expected file is exactly -1 does that branch trust it and require exactly -1; that is not a separate impossibility proof. Every legal n here has a witness, so current valid fixtures reject -1. No numerical tolerance applies.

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

Join i<j whenever i+j>n. Vertex i has i candidate neighbours n−i+1..n, excluding itself exactly when2i>n: degree dᵢ=i−[2i>n]. Degrees1..n−1 occur once except floor(n/2), which occurs twice. Thus no degree occurs three times and every n is feasible; no -1 branch is needed. The degree sum gives k=floor(n/2)·ceil(n/2)=floor(n²/4), at most10000 edges. With n=2h this is h²; with n=2h+1 it is h(h+1).

All bases enumerate at most n(n−1)/2≤19900 candidate pairs, with O(n²) time and O(n²) retained pairs or output. C++/Go store pair arrays, Java builds a StringBuilder, Python keeps pairs plus lines and their join, Rust keeps a pair Vec and formatted output. Add physical input storage O(I) for full-line/String readers. Compact variants stream, as described below. These bounds include actual output: every endpoint has at most three digits and the constructed count at most five.

Our own n=8 example instead lists the complement edges i+j≤8, giving12 friendships and degrees6,5,4,3,3,2,1,0. It is valid with an isolated student. Our sources print another valid graph with16edges; the checker accepts both. Degree multisets, edge counts and semantic checker acceptance are checked for every n3..200, independently of historical Accepted timings.

## Optimized solutions

Go/Rust print k=floor(n/2)·ceil(n/2), then for each i enumerate j=max(i+1,n−i+1)..n. This skips rejected pairs and emits exactly the same graph as the base. Time O(n²), constant auxiliary graph/output state: no edge list or whole answer is retained. Fixed library buffers are reused. Rust still reads one whole input line, adding O(I) physical input space.

Go uses24bytes of formatting scratch. Header≤10000 plus newline fits6bytes, each pair≤3+1+3+1=8bytes. The prefix for i is reused; appending j starts after the prefix, and bufio.Writer consumes/copies each line before scratch reuse. There is no hidden growing output slice. Rust writes each pair with writeln! to BufWriter and flushes normally. All native arithmetic is bounded by n²≤40000.

Paired Accepted remain Go compact0.031s/912KB versus base0.015s/2140KB and Rust compact0.015s/216KB versus base0.015s/644KB. Go uses less measured memory and more measured time; Rust time is tied. Qualifying bases cover fast requirements without identical duplicate files; all simple versions remain.

## Language notes

Apply shared [criteria](../../RATING_CRITERIA.md): top10 OR top15%, time alone below1024KB;1–10 exact-compiler foreign entries use a sparse reference instead of rank, with the larger relative/one-tick time allowance. Exclude foreign times below0.015s; neither first-place targets nor30%improvement rules apply.

Current cache: C++24peers,268KB base passes time1/25 alone. Java20peers,2568KB base passes BOTH time4/21 and memory9/21; remove its stale star. CPython has THREE exact peers (not all eight Python/PyPy): third#10601023(0.125s/17172KB), limits0.14375s/19747.80KB;1952KB base passes BOTH, so its star is also removed. Rust has no current peer, fallback to one Rust1.45 result:644KB base and216KB compact each pass time1/2 alone. No peerless Rust review is needed.

Go has no foreign result even after language fallback. Individually reviewed base Go and distinct streaming Go against exact Accepted C++: same valid graph, at most19900 base pair checks/10000 emitted edges, bounded integer formatting, O(n²) base storage versus constant compact graph/output state. This is qualitative admission, not a fabricated numeric place or mixed metrics. The old model-assisted base review is preserved under its renewed individual review; streaming Go is a new individual review. Its old failure star is removed on that evidence. All table IDs/time/memory pairs remain unchanged.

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
| [1779_constructive_optimized.go](1779_constructive_optimized.go) | Go 1.14 x64 | constructive | O(n²) | AC | 0.031 s | 912 KB | 11311102 |
| [1779_constructive_optimized.rs](1779_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n²) | AC | 0.015 s | 216 KB | 11310555 |
