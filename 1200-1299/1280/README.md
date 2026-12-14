# 1280. Verify precedence rules through inverse permutation positions

[Timus 1280](https://acm.timus.ru/problem.aspx?space=1&num=1280) · difficulty 140 · graphs

Original problem by Sergey Volchenkov, Vladimir Pinaev and Michael Kopachev, from the Central Russia regional quarterfinal of the ACM ICPC 2003–2004, Rybinsk, October 15–16, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are 1 ≤ N ≤ 1000 subjects and 0 ≤ M ≤ 100 000 rules "s u":
subject s must be studied before subject u. Is the given order of all N
subjects consistent with every rule?

Time limit: 1 second. Memory limit: 64 MB.

## Input

N and M, the M rules, then the order of the N subjects. Subjects are
numbered from 1 to N. Each rule endpoint is in `1..N`, and the given
order is guaranteed to be a permutation of these `N` subject numbers.

## Output

`YES` or `NO`.

## Checking

As in `tests.json`, compare whitespace-separated tokens: exactly one
case-sensitive `YES` or `NO`, according to whether every prerequisite
is satisfied. Whitespace around it is ignored; extra tokens are rejected.

## Examples

### Example 1

Input:

```
4 4
1 3
2 3
3 4
1 4
2 1 3 4
```

Output:

```
YES
```

### Example 2

Input:

```
4 4
1 3
2 3
3 4
1 4
4 2 3 1
```

Output:

```
NO
```

## Solution

Store the M prerequisite pairs. Build the inverse permutation `place[order[i]] = i`, mapping each subject to its position in the proposed order. A rule s→u is satisfied exactly when `place[s] < place[u]`; return YES precisely when every rule satisfies this inequality. This is both necessary and sufficient because the requirement contains exactly these before-relations.

Let I be input bytes and B the bounded input-buffer capacity. Basic time is O(I+N+M). Buffered C++/Go/Java keep O(N+M+B) auxiliary storage; whole-input Python/Rust additionally retain O(I) text/tokens, for O(I+N+M) storage. Bounded-width tokens give O(N+M) time under ordinary input formatting.

Checking the proposed permutation also detects cycles: every directed cycle contains a rule that fails to point strictly forward. Otherwise the strict position inequalities around the cycle would contradict themselves. A self-loop has equal endpoint positions, so it is rejected too. A separate topological sort is unnecessary.

Pitfalls:

- one violated rule is enough for `NO`; the plan in test 02 violates
  three rules: 1 → 3, 3 → 4, and 1 → 4;
- a rule may lead from a subject to itself, which no order satisfies
  (test 04);
- rules may repeat (test 07);
- with no rules every order is right (test 06).

## Optimized solutions

The optimized C++ solution parses the numbers by hand from a 4 KB buffer
instead of `scanf` and keeps the rules as a bit matrix, one
`std::bitset` row per subject, instead of two `int` arrays of up to
100 000 rules. For `N ≤ 1000` the matrix takes about 125 KB, and
repeated rules share one bit. The check then tests all `N²` pairs of
subjects, at most a million bits.

The optimized Go solution parses the numbers byte by byte from the
`bufio.Reader` instead of `fmt.Fscan` and keeps the ends of the rules in
two `uint16` slices, which hold subject numbers up to 1000, instead of
`int` slices four times as large.

The optimized Java solution parses the numbers by hand from a 4 KB
buffer instead of `StreamTokenizer` and keeps the rules as a bit matrix
in a `long` array, `N` rows of `⌈N / 64⌉` words, about 125 KB for
`N ≤ 1000`, instead of two `int` arrays of up to 100 000 rules. The
check then tests all `N²` pairs of subjects.

The optimized Python solution reads the input in 8 KB chunks and
converts the tokens chunk by chunk instead of splitting the whole input
at once, and keeps the ends of the rules in an `array("H")` of unsigned
16-bit numbers, which hold subject numbers up to 1000, instead of a list
of tuples.

The optimized Rust solution parses the numbers by hand from a 4 KB
buffer instead of reading the whole input into a `String`, and keeps the
rules as `(u16, u16)` pairs, which hold subject numbers up to 1000,
instead of `(usize, usize)` pairs four times as large.

Optimized Go, Python and Rust keep the endpoint arrays plus positions
and bounded input buffers, using `O(N + M + B)` space and
`O(I + N + M)` time. Python keeps only an 8 KB chunk of tokens plus
an unfinished token, not the whole input. The C++ matrix is fixed at
`W = 1000`: `(W+1)` rows of `ceil((W+1)/64)` 64-bit words, about
125 KiB even when `N` is small, plus `O(W+B)` positions and buffers.
Java allocates `N·ceil(N/64)` 64-bit words plus `O(N+B)` positions and
buffers. Both matrix versions take `O(I + M + N²)` time because they
test every pair; repeated rules share a bit.

### Measured gains

The comparisons use the selected paired measurements in the tables.
The saved audit admits every optimized source under the shared
[rating criteria](../../RATING_CRITERIA.md): C++, Java and Rust use the
ordinary ranking rule on time only (all below 1024 KB); Go and Python
use the exact-compiler sparse-cohort reference rule on time and memory.
Meaningful simple versions are retained, including base C++ and Python
whose saved receipts do not meet the optimized admission criteria.

- C++ optimized implementation: time reduction +86.24%; memory reduction
  +76.23%; base: C++ basic implementation.

- Go optimized implementation: time reduction +75.20%; memory reduction
  +61.24%; base: Go basic implementation.

- Java optimized implementation: time reduction +0.00%; memory reduction
  +57.10%; base: Java basic implementation.

- Python optimized implementation: time reduction +0.00%; memory reduction
  +92.63%; base: Python basic implementation.

- Rust optimized implementation: time reduction +0.00%; memory reduction
  +84.16%; base: Rust basic implementation.

## Language notes

- All languages store the places in an array and check every rule
  against them.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1280_graphs.cpp](1280_graphs.cpp) | G++ 13.2 x64 | graphs | O(I + N + M) | AC | 0.109 s | 976 KB | 11284403 |
| [1280_graphs.go](1280_graphs.go) | Go 1.14 x64 | graphs | O(I + N + M) | AC | 0.125 s | 3416 KB | 11284414 |
| [1280_graphs.java](1280_graphs.java) | Java 1.8 | graphs | O(I + N + M) | AC | 0.140 s | 1324 KB | 11284421 |
| [1280_graphs.py](1280_graphs.py) | Python 3.12 x64 | graphs | O(I + N + M) | AC | 0.171 s | 24372 KB | 11284417 |
| [1280_graphs.rs](1280_graphs.rs) | Rust 1.75 x64 | graphs | O(I + N + M) | AC | 0.015 s | 3688 KB | 11284425 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1280_graphs_optimized.cpp](1280_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(I + N² + M) | AC | 0.015 s | 232 KB | 11304469 |
| [1280_graphs_optimized.go](1280_graphs_optimized.go) | Go 1.14 x64 | graphs | O(I + N + M) | AC | 0.031 s | 1324 KB | 11304470 |
| [1280_graphs_optimized.java](1280_graphs_optimized.java) | Java 1.8 | graphs | O(I + N² + M) | AC | 0.140 s | 568 KB | 11304471 |
| [1280_graphs_optimized.py](1280_graphs_optimized.py) | Python 3.12 x64 | graphs | O(I + N + M) | AC | 0.171 s | 1796 KB | 11304472 |
| [1280_graphs_optimized.rs](1280_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(I + N + M) | AC | 0.015 s | 584 KB | 11304473 |
