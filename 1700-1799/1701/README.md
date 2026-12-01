# 1701. Ostap and Partners

[Timus 1701](https://acm.timus.ru/problem.aspx?space=1&num=1701) · difficulty 639 · dsu

Original problem by Dmitry Ivankov, from the Thirteenth Ural Championship in Sports Programming, April 4, 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A notebook holds statements "employee i earns d more than employee j".
Employee 0, Vasily, earns 0, and nobody else earns more than 10⁹ (or
less than 0). Find salaries that fit every statement, or the number of
the first statement that cannot be fitted together with the earlier
ones.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

n and m (1 ≤ n, m ≤ 50000), then m statements i j d
(0 ≤ i, j < n; |d| ≤ 20000).

## Output

If all m statements are feasible, print Possible on the first line, then n integer salaries, one per line in employee order 0..n−1. Every salary is in[0,10^9], and employee 0 must receive 0. Any valid assignment is allowed. Otherwise print only Impossible after i statements, where i is the 1-based first infeasible prefix length; the preceding i−1 statements must still be feasible.

## Checking

The manifest uses `judging: checker`. For Possible the checker requires n integer salaries, employee 0 equal to 0, all bounds and every input equality. Whitespace between salaries may vary even though the statement requests one per line. For Impossible it trusts the first line of the supplied expected output for the earliest failing index, compares that line exactly after stripping outer whitespace, and now rejects every additional nonempty output line; trailing blank lines are harmless. It does not independently solve prefix feasibility or execute an Accepted program. `python tests/checker.py --self-test` covers both branches, including the former extra-output hole. The three examples are our own; the former ones remain tests 13–15.

## Examples

### Example 1

Input:

```
4 3
1 2 4
2 0 7
3 1 -2
```

Output:

```
Possible
0
11
7
9
```

### Example 2

Input:

```
2 3
1 0 6
0 1 -6
1 0 5
```

Output:

```
Impossible after 3 statements
```

### Example 3

Input:

```
3 2
1 2 7
1 0 6
```

Output:

```
Impossible after 2 statements
```

## Solution

Process the statements in order with a weighted union-find. Each
employee stores the difference between their salary and their parent's,
so salary(x) = salary(root) + offset(x) once the path is compressed.
Each set also keeps the range of values its root's salary may take
while all its salaries stay within 0 … 10⁹. Vasily's set starts with
the single value 0.

A statement salary(i) − salary(j) = d inside one set must agree with
the offsets. Between two sets it fixes salary(rⱼ) = salary(rᵢ) + shift.
The joined root's range is then the old range intersected with the other
root's range moved by −shift, and an empty range means the statement
breaks things. At the end every root takes the lowest value of its
range, and every salary follows from the offsets.
`O((n + m) α(n))`.

Auxiliary space: the teaching DSU stores five n-entry arrays (parent,size,offset,low,high). C++ uses two int arrays and three long-long arrays; current x64 Go uses two native-int and three int64 arrays; Java uses two int and three long arrays. Their payloads are respectively 32 n,40 n,32 n bytes before container/runtime buffers. C++/Go/Rust teaching finds temporarily store an O(log(n+1)) path under union by size; teaching Java makes scalar passes and Python uses a temporary path list. C++/Java also accumulate B output characters; Go streams through buffered output.

Teaching Python reads all 3 m+2 input byte tokens and stores five lists, boxed values and output strings: O(I+m+n+B) space for input length I. Teaching Rust retains the raw input and 3 m+2 parsed i64 values, five n-entry arrays and accumulated output: O(I+m+n+B). These versions do not have total O(n) storage merely because the DSU does.

Optimized C++/Go/Rust use four 32-bit fields per employee, and Java four int arrays:16 n payload bytes, plus buffered I/O and at most logarithmic recursive find depth. C++ has an 8192-byte parser, Go buffered input/output and 10 scratch digits, Rust reuses a line and `BufWriter`, Java uses buffered streams and 10 scratch digits. Python’s optimized solver streams statements into four lists and uses scalar path halving; its salary generator is consumed by join, which still materializes O(n) salary strings and B output characters. Include the current line/input buffering as well. Since each salary has at most 10 digits, B≤9+11 n, so output remains O(n) under these bounds. No solution stores an n-by-n constraint matrix.

Pitfalls:

- a statement can contradict only the bounds, not the other statements:
  in the third example the second statement makes a salary negative;
- a statement may compare an employee with themselves, and then d must
  be 0 (test 05);
- the upper bound never binds here, since |d| ≤ 20000 and at most
  49999 links keep every difference below 10⁹, but the lower bound does;
- the finds use iterative path compression; union by size keeps the
  trees shallow.

Independent local checks rebuild the equality graph, assign potentials by traversal and intersect salary bounds for each component. They locate the first infeasible prefix without using a weighted DSU. The checker itself relies on the supplied expected Impossible index.

## Optimized solutions

The C++ version uses one record per employee. At a root, the parent field stores the negative component size. At other nodes it stores the parent index. Path compression accumulates the salary difference up to the root, and union by size keeps the recursion shallow. A byte buffer reads the comparisons without creating input tokens. Time is O((n + m) α(n)), and space is O(n). The metrics come from submission 11316975.

The Python version reads the statements one line at a time and uses path halving in the weighted disjoint-set structure. It keeps only the component data and the salaries needed for output. This uses O(n) space. Metrics come from submission 11317043.

Rust reads one comparison at a time and reuses the line buffer. Each disjoint-set record stores the parent or negative size, the offset to the parent, and the feasible salary interval for a root. Submission 11317269 took 0.046 s and used 992 KB, versus 0.031 s and 5152 KB for the base.

Go reads comparisons through a buffered byte parser. The weighted disjoint set uses one record of four 32-bit integers per employee and writes salaries through a reusable digit buffer. Submission 11317271 took 0.015 s and used 1712 KB, versus 0.109 s and 5968 KB for the base.

Java parses comparisons directly from a byte buffer and stores the disjoint-set data in four integer arrays. It reuses a digit buffer for salary output. Submission 11317272 took 0.125 s and used 1320 KB, versus 0.14 s and 6400 KB for the base.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11318326 · Java 1.8 №11318331 · Python 3.12 x64 №11318337 · Rust 1.75 x64 №11318346.

## Language notes

Apply the shared [rating criteria](../../RATING_CRITERIA.md). Only optimized C++928 KB and Rust 992 KB compare time alone; the other eight runs compare both metrics. C++ is covered by its record alternative (time 1/36), while teaching 17/36 time and 12/36 memory misses. Java has five exact-version rivals: third #7639002 (0.280 s /5068 KB), limits 0.3220 s /5828.20 KB. Optimized 0.125 s /1320 KB passes both; teaching 0.140 s /6400 KB misses memory.

CPython has seven exact-version rivals: third #11125593 (0.312 s /15584 KB), limits 0.35880 s /17921.60 KB. Optimized 0.234 s /7652 KB passes both; teaching 0.343 s /18168 KB misses memory. Ordinary top-ten ranks cannot replace either sparse comparison. Rust has no current-version rival but one older Rust 1.45 rival after same-language fallback; ordinary ranks admit both teaching and optimized sources. Go has no eligible rival even after fallback, so its numerical rank is unknown. A source-bound qualitative approval of its optimized version against Accepted C++ is revalidated privately for this description; retain the existing Go asterisk with the unknown explanation below. No measured Python/Rust/Java failure is asserted for their optimized versions. All paired Accepted fields and meaningful simple versions remain.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1701_dsu.cpp](1701_dsu.cpp) | G++ 13.2 x64 | dsu | O((n + m) α(n)) | AC | 0.109 s | 2768 KB | 11318326 |
| [1701_dsu.go](1701_dsu.go) | Go 1.14 x64 | dsu | O((n + m) α(n)) | AC | 0.109 s | 5968 KB | 11322029 |
| [1701_dsu.java](1701_dsu.java) | Java 1.8 | dsu | O((n + m) α(n)) | AC | 0.14 s | 6400 KB | 11318331 |
| [1701_dsu.py](1701_dsu.py) | Python 3.12 x64 | dsu | O((n + m) α(n)) | AC | 0.343 s | 18168 KB | 11318337 |
| [1701_dsu.rs](1701_dsu.rs) | Rust 1.75 x64 | dsu | O((n + m) α(n)) | AC | 0.031 s | 5152 KB | 11318346 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1701_dsu_optimized.cpp](1701_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O((n + m) α(n)) | AC | 0.015 s | 928 KB | 11316975 |
| [1701_dsu_optimized.go](1701_dsu_optimized.go) \* | Go 1.14 x64 | dsu | O((n + m) α(n)) | AC | 0.015 s | 1712 KB | 11317271 |
| [1701_dsu_optimized.java](1701_dsu_optimized.java) | Java 1.8 | dsu | O((n + m) α(n)) | AC | 0.125 s | 1320 KB | 11317272 |
| [1701_dsu_optimized.py](1701_dsu_optimized.py) | Python 3.12 x64 | dsu | O((n + m) α(n)) | AC | 0.234 s | 7652 KB | 11317043 |
| [1701_dsu_optimized.rs](1701_dsu_optimized.rs) | Rust 1.75 x64 | dsu | O((n + m) α(n)) | AC | 0.046 s | 992 KB | 11317269 |

\* Accepted. Go has no eligible rival, so numerical rating is unknown. A source-bound qualitative approval is recorded privately; retaining this marker does not assert a measured failure.
