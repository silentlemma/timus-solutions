# 1521. Order-statistic elimination around a circle

[Timus 1521](https://acm.timus.ru/problem.aspx?space=1&num=1521) · difficulty 121 · fenwick

Original problem by Ilya Grebnov, Nikita Rybak and Dmitry Kovalioff, from Timus Top Coders: Third Challenge.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

N soldiers (1 ≤ N ≤ 100000), numbered 1 to N, march in a circle. In
each round one soldier leaves: first soldier K (1 ≤ K ≤ N), then each
time the soldier K places ahead of the one who left last, counting only
those still marching. Print the soldiers in the order they leave.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The single input line contains the integers N and K.

## Output

The numbers of the soldiers in the order they leave.

## Checking

Repository tests compare the complete output after stripping trailing whitespace only. Print all N labels in the unique elimination order on one line, separated by one space. Leading spaces, changed internal spacing or extra tokens are significant.

## Examples

### Example 1

Input:

```
8 5
```

Output:

```
5 2 8 7 1 4 6 3
```

## Solution

Number the soldiers still marching 0, 1, … in circle order. If the last
one to leave had rank r among them, the next one has rank
(r + K − 1) mod (soldiers left), since the leaver's place is taken by
the soldier behind. A Fenwick tree holds 1 for each soldier still
marching; descending it by powers of two finds the soldier of a given
rank in `O(log N)`, and removing a soldier is a point update.
`O(N log N)` in all.

Pitfalls:

- deleting from a plain list costs `O(N)` per round, `O(N²)` in all,
  too slow for 100000 soldiers (gen1);
- K = 1 sends the soldiers out in order (test 03, gen5);
- K = N starts from the last soldier (test 04, gen4).

All versions keep a Fenwick tree with O(N) counts; no quadratic elimination list is used. Let L be the complete decimal output length, O(N log N) characters, and I the input length. Simple C++, Java and Rust retain an L-character output builder; simple Python keeps N removed indices and creates the L-character final output. These use O(N + L) auxiliary storage, plus any retained O(I) input. Simple Go already writes through a bounded bufio.Writer, so it does not keep the full order. Alternative native output is streamed through fixed buffers (C++ also reserves a fixed maximum-size tree); alternative Python retains at most B = 1024 strings, or O(B log N) characters, beside its O(N) tree. Rust and Python retain O(I) input; other input buffers are bounded. The unused S in the previous Python table bound is replaced by the defined batch size B.

## Optimized solutions

optimized Python implementation uses a Python list, as does the current teaching Python source. Relative to that base it initializes counts directly as i & -i, combines rank selection and removal in one binary-lifting descent, and flushes at most B = 1024 formatted eliminations per batch instead of keeping the entire order. Neither current Python file replaces a packed teaching array. Time O(N log N); tree O(N) entries plus O(B log N) output characters. The simple two-pass version remains.

The current optimized Python row uses PyPy and satisfies the shared family criteria for both time and memory. Earlier CPython observations describe a different interpreter and a different paired measurement; they do not isolate an algorithmic improvement. Keep every time and memory pair with its own listed submission.

- optimized Python implementation: 0.218 s / 6620 KB; retained teaching base basic Python implementation (Python 3.12 x64): 0.64 s / 12028 KB.

The alternative C++ solution fills the tree directly, each node with the
length of its range, since every soldier marches at the start, and
removes the soldier during the search itself: the nodes where the
descent does not step forward are exactly the nodes whose range holds
the soldier found, so it decrements them on the way down instead of
making a second pass. It keeps the tree in a static array and prints
each number with `printf` as soon as it is found instead of collecting
the output in a string: {alternative C++ implementation}.

The optimized Go solution fills the tree directly, each node with the
length of its range, since every soldier marches at the start, and
removes the soldier during the search itself: the nodes where the
descent does not step forward are exactly the nodes whose range holds
the soldier found, so it decrements them on the way down instead of
making a second pass. The counts are `int32`, which holds them since
they are at most N ≤ 100000; N and K are read byte by byte instead of
`fmt.Scan`, and the numbers are formatted with `strconv.AppendInt` into
one reused buffer: {optimized Go implementation}.

The optimized Java solution fills the tree directly, each node with the
length of its range, since every soldier marches at the start, and
removes the soldier during the search itself: the nodes where the
descent does not step forward are exactly the nodes whose range holds
the soldier found, so it decrements them on the way down instead of
making a second pass. It reads N and K digit by digit from `System.in`
instead of `BufferedReader` and `StringTokenizer`, and writes the digits
through a 4 KB `BufferedOutputStream` instead of collecting the output
in a `StringBuilder`: {optimized Java implementation}.

The optimized Rust solution fills the tree directly, each node with the
length of its range, since every soldier marches at the start, and
removes the soldier during the search itself: the nodes where the
descent does not step forward are exactly the nodes whose range holds
the soldier found, so it decrements them on the way down instead of
making a second pass. The counts are `u32`, which holds them since they
are at most N ≤ 100000, instead of `usize`, and the numbers go through a
`BufWriter` instead of being collected in a `String`:
{optimized Rust implementation}.

### Measured gains

These are historical paired-run comparisons, not a separate admission rule. The base sources are retained. A negative reduction means increased cost; one timer tick alone does not establish a computational speedup. Current admission uses the shared rating criteria below.

- alternative C++ implementation: time reduction -48.39%; memory reduction
  +75.84%; base: basic C++ implementation.

- optimized Go implementation: time reduction +25.81%; memory reduction
  +46.34%; base: basic Go implementation.

- optimized Java implementation: time reduction +26.90%; memory
  reduction +82.85%; base: basic Java implementation.

- optimized Rust implementation: time reduction +0.00%; memory reduction
  +74.68%; base: basic Rust implementation.

## Language notes

The rank recurrence is common to every language; all optimized versions fuse removal into selection. Go stores int32 counts instead of native int, Rust u32 instead of usize; Java uses int in both versions and streams through a 4 KB BufferedOutputStream. Both Python files use lists: batching and fused descent, not replacing the teaching tree type, distinguish the current optimized file.

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1521_fenwick.cpp](1521_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(N log N) | AC | 0.031 s | 2136 KB | 11287371 |
| [1521_fenwick.go](1521_fenwick.go) | Go 1.14 x64 | fenwick | O(N log N) | AC | 0.062 s | 2460 KB | 11287372 |
| [1521_fenwick.java](1521_fenwick.java) | Java 1.8 | fenwick | O(N log N) | AC | 0.171 s | 5016 KB | 11287374 |
| [1521_fenwick.py](1521_fenwick.py) | Python 3.12 x64 | fenwick | O(N log N) | AC | 0.640 s | 12028 KB | 11287373 |
| [1521_fenwick.rs](1521_fenwick.rs) | Rust 1.75 x64 | fenwick | O(N log N) | AC | 0.031 s | 2512 KB | 11287375 |
| [1521_fenwick_optimized.cpp](1521_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(N log N) | AC | 0.046 s | 516 KB | 11304369 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1521_fenwick_optimized.go](1521_fenwick_optimized.go) | Go 1.14 x64 | fenwick | O(N log N) | AC | 0.046 s | 1320 KB | 11304370 |
| [1521_fenwick_optimized.java](1521_fenwick_optimized.java) | Java 1.8 | fenwick | O(N log N) | AC | 0.125 s | 860 KB | 11304371 |
| [1521_fenwick_optimized.py](1521_fenwick_optimized.py) | PyPy 3.10 x64 | fenwick | O(N log N) time; O(N) counts + O(B log N) output; B=1024 | AC | 0.218 s | 6620 KB | 11326706 |
| [1521_fenwick_optimized.rs](1521_fenwick_optimized.rs) | Rust 1.75 x64 | fenwick | O(N log N) | AC | 0.031 s | 636 KB | 11304373 |
