# 1223. The fewest egg drops that find the critical floor

[Timus 1223](https://acm.timus.ru/problem.aspx?space=1&num=1223) · difficulty 292 · dp

Original problem from the Seventh Ural State University Collegiate Programming Contest, based on folklore, proposed by Alexander Klepinin with original text by Nikita Shamgunov.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `f` floors numbered from 1 to `f` and `e` identical eggs,
with `1 ≤ e, f ≤ 1000`. An unknown `E` lies in `0..f`: an egg survives
at every floor at most `E` and breaks above it. If it breaks at floor 1,
then `E = 0`; if it survives at floor `f`, then `E = f`.

Find the fewest drops needed to determine `E` in the worst case.
Surviving eggs can be reused. There are at most 1000 queries;
the pair `0 0` terminates the input and is not a query.

Time limit: 1 second. Memory limit: 64 MB.

## Input

One query per line: the number of eggs and the number of floors.

## Output

For each query print the minimum worst-case number of drops on a separate line.

## Checking

`tests/tests.json` uses `tokens`: compare decimal answer tokens as exact text in query order, ignoring intervening whitespace/newlines. This is lexical equality, not parsing and comparing integer values: `03` differs from `3`. Extra or missing tokens fail; do not answer the `0 0` sentinel. The own example crosses the two-egg capacity 6/7 boundary. Historical source-bound validation also checked the teaching PyPy source on 21000 queries in batches of at most 1000: all floors 1..1000 for eggs 1..20 plus 1000 random queries. That historical count describes Python executions, not 21000 executions of each native source; it used capacity sums `Σ C(d,i)` and binary search independently of minimax/inverse DP.

## Examples

### Example 1

Input:

```
2 6
2 7
3 7
1 1
1000 1000
0 0
```

Output:

```
3
4
3
1
10
```

## Solution

The new teaching sources use the literal minimax recurrence. Let
`D(e,f)` be the minimum worst-case drops with `e` eggs and `f` floors.
There are no drops for zero floors, and `D(1,f)=f`. If the first drop is
from floor `x`, breaking leaves `x−1` floors and one fewer egg; surviving
leaves `f−x` floors with the same eggs. Therefore
`D(e,f)=1+min₁≤ₓ≤f max(D(e−1,x−1),D(e,f−x))`. Every strategy has a first
floor and must handle both outcomes, giving the lower bound; choosing
the best floor and recursively using optimal strategies attains it.

Compute increasing eggs and floors. Both terms are already available:
one uses the preceding egg row and the other a smaller floor count.
There are `F+1` possible critical floors and binary outcomes, requiring
at least `ceil(log₂(F+1))` drops. With ten eggs, ordinary binary search
attains that bound for every `F≤1000`, using at most ten drops and losing
at most one egg each time. More than ten eggs cannot help. Thus keeping
ten rows is proved, not an arbitrary cutoff.

With `E=10`, `F=1000`, preprocessing costs `O(EF²)` time and `O(EF)`
integer cells; each query is `O(1)`.

## Optimized solutions

The inverse DP asks how many floors d drops cover with e eggs. One trial covers the tested floor, the lower part with one fewer egg and the upper part with the same number. Thus R(d,e)=1+R(d−1,e−1)+R(d−1,e), with zero boundary values. The first d covering the query is optimal.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **PyPy 3.10 x64 → Python 3.12 x64** — less time, less memory.
- **Go** — less time, less memory.

## Language notes

The basic tables contrast direct minimax with inverse preprocessing. Filling the first sufficient drop count for each pair of bounds costs O(EF) time and space, then O(1) per query. Fast Python uses CPython, whereas the direct version runs on PyPy. The compact Go variant instead updates egg counts in descending order for each query, taking O(ed) time and O(e) space for its capped egg count and answer.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1223_bruteforce_dp.cpp](1223_bruteforce_dp.cpp) | G++ 13.2 x64 | bruteforce, dp | O(EF^2 + Q) | AC | 0.015 s | 152 KB | 11308226 |
| [1223_bruteforce_dp.go](1223_bruteforce_dp.go) | Go 1.14 x64 | bruteforce, dp | O(EF^2 + Q) | AC | 0.031 s | 1208 KB | 11308230 |
| [1223_bruteforce_dp.java](1223_bruteforce_dp.java) | Java 1.8 | bruteforce, dp | O(EF^2 + Q) | AC | 0.109 s | 584 KB | 11308235 |
| [1223_bruteforce_dp.py](1223_bruteforce_dp.py) | PyPy 3.10 x64 | bruteforce, dp | O(EF^2 + Q) | AC | 0.265 s | 2916 KB | 11308219 |
| [1223_bruteforce_dp.rs](1223_bruteforce_dp.rs) | Rust 1.75 x64 | bruteforce, dp | O(EF^2 + Q) | AC | 0.015 s | 344 KB | 11308239 |
| [1223_dp.cpp](1223_dp.cpp) | G++ 13.2 x64 | dp | O(EF + Q) | AC | 0.015 s | 172 KB | 11283700 |
| [1223_dp.go](1223_dp.go) | Go 1.14 x64 | dp | O(EF + Q) | AC | 0.031 s | 1216 KB | 11283701 |
| [1223_dp.java](1223_dp.java) | Java 1.8 | dp | O(EF + Q) | AC | 0.078 s | 668 KB | 11283703 |
| [1223_dp.rs](1223_dp.rs) | Rust 1.75 x64 | dp | O(EF + Q) | AC | 0.015 s | 376 KB | 11283704 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1223_dp_optimized.py](1223_dp_optimized.py) | Python 3.12 x64 | dp | O(EF + Q) | AC | 0.078 s | 812 KB | 11283702 |
| [1223_dp_optimized.go](1223_dp_optimized.go) | Go 1.14 x64 | dp | O(Σ Kᵢ·Dᵢ) | AC | 0.015 s | 804 KB | 11328268 |
