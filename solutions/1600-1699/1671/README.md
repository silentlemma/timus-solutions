# 1671. Components after edge deletions

[Timus 1671](https://acm.timus.ru/problem.aspx?space=1&num=1671) · difficulty 105 · dsu

Original problem by Dmitry Poletaev (prepared by Alex Samsonov), from the Ural SU Contest at the Petrozavodsk Summer Training Camp, August 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

An undirected graph has N vertices and M edges. Delete Q distinct edges in the specified order. After each deletion, report the number of connected components.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains N and M (2 ≤ N ≤ 100000, 1 ≤ M ≤ 100000). Each of the next M lines gives two distinct endpoints numbered from 1 to N. Edges are numbered from 1 to M in input order. The following line contains Q (1 ≤ Q ≤ M); the last line contains the Q distinct edge indices to delete, in deletion order.

## Output

The Q numbers of pieces, separated by spaces.

## Checking

The suite compares output tokens exactly. Stored cases have saved expected answers; generated cases use the readable C++ reverse-DSU reference. A forward graph-search recount is an independent validation method, but is not executed by this manifest.

## Examples

### Example 1

Input:

```
5 5
1 2
1 2
2 3
3 1
4 5
4
1 3 4 5
```

Output:

```
2 2 3 4
```

### Example 2

Input:

```
4 1
2 4
1
1
```

Output:

```
4
```

## Solution

Cutting is hard to follow, but joining is easy with a disjoint set
union, so the process runs backwards. Start from the web as it is after
all the cuts: join every thread that is never cut. Then go through the
cuts from the last to the first: the current number of pieces is the
answer after that cut, and then the thread goes back in. Each join that
connects two different sets lowers the count by one. With path
compression this is `O((N + M) log N)`.

Space: the DSU keeps N+1 parents, the endpoint arrays store 2 M vertex labels, a cut marker stores M flags, and the removal sequence and answers use O(Q) entries. Thus the graph/DSU auxiliary storage is O(N+M+Q)=O(N+M), since Q≤M; this is not an O(N)-only algorithm. The teaching implementations keep a separate answer array/list. Reusing processed cut slots removes that extra Q-entry container without changing the asymptotic space. All find operations are iterative, so no O(N) recursive call stack is needed. Input and formatted-output buffers are additional storage, specified below.

Pitfalls:

- the same two knots may be joined by several threads, and cutting one
  of them changes nothing (test 03);
- the answer after a cut is the count before putting that thread back.

## Optimized solutions

The optimized C++ solution parses the numbers by hand from 8 KB blocks
read with `fread` instead of calling `scanf` for each, joins by size,
with a root holding minus the size of its set, so that the trees stay
shallow, writes each answer over the cut it belongs to once that cut is
processed instead of keeping a second array, and prints the answers with
`printf` instead of collecting them in a string:
optimized C++ implementation.

The optimized Go solution parses the numbers byte by byte from a 64 KB
buffered reader and prints them with `strconv` through a 64 KB writer,
instead of `fmt.Fscan` and `fmt.Fprint`; the union-find is the same:
optimized Go implementation.

The optimized Java solution parses the numbers by hand from 8 KB blocks
instead of `StreamTokenizer`, joins by size, with a root holding minus
the size of its set, so that the trees stay shallow, writes each answer
over the cut it belongs to once that cut is processed instead of keeping
a second array, and prints the digits through an 8 KB byte buffer
instead of collecting the output in a `StringBuilder`:
optimized Java implementation.

The alternative Python solution reads the input line by line and keeps the
ends of the threads and the cuts in arrays of 32-bit unsigned integers,
which hold them since they are at most 100000, instead of keeping every
token of the input as a byte string; it joins by size, with a root
holding minus the size of its set, so that the trees stay shallow, and
writes each answer over the cut it belongs to once that cut is processed
instead of building a second list: alternative Python implementation.

The optimized Rust solution parses the numbers straight from the input
bytes instead of collecting them all into a vector first, keeps the
threads as pairs of `u32` and the parents as `i32`, which hold them
since N and M are at most 100000, instead of `usize`, joins by size,
with a root holding minus the size of its set, so that the trees stay
shallow, writes each answer over the cut it belongs to once that cut is
processed, and prints through a `BufWriter` instead of joining a vector
of strings: optimized Rust implementation.

### Measured gains

Every retained implementation has its own Accepted receipt; optimized table roles follow the shared implementation policy. The base sources are retained. Negative reduction means increased cost. The asterisk concerns the rating target only.

- optimized C++ implementation: time reduction +83.42%; memory reduction
  +50.73%; base: basic C++ implementation.

- optimized Go implementation: time reduction +81.87%; memory reduction
  +21.86%; base: basic Go implementation.

- optimized Java implementation: time reduction +10.71%; memory reduction
  +67.75%; base: basic Java implementation.

- alternative Python implementation: time reduction -4.57%; memory reduction
  +70.52%; base: basic Python implementation.

- optimized Rust implementation: time reduction +32.61%; memory reduction
  +65.71%; base: basic Rust implementation.

## Language notes

All teaching versions use path compression without union by size: the stated O((N+M) log N) is a conservative amortized bound, including initialization and Q≤M removals. Alternative Go retains that same unbalanced DSU and a separate answer slice; its improvement is buffered decimal I/O. Alternative C++, Java, Python and Rust combine path compression with union by size and therefore take O((N+M) α(N)) amortized DSU work, where α is inverse Ackermann; their four complexity cells use that tighter bound.

C++/Java alternatives stream through fixed 8192-byte input buffers; Go uses refillable 65536-byte reader/writer buffers, not a cap on total input. Python teaching retains all input byte tokens; the alternative retains 2 M endpoints and Q cut/answer entries in `array("I")` (four-byte elements on the judge), a Python-int parent list and M-byte marker. It only tokenizes one line at a time, but the last cut line can itself contain Q values, and the final join still materializes output strings. If I is raw input size, L the longest line and B formatted output size, read-all Python/Rust variants retain O(I) input and assembled-output variants O(B); streamed Python can transiently use O(L+B). Alternative Rust still reads ALL raw bytes with read_to_end; it avoids the second full integer vector, not the input bytes. Its endpoint pairs/cuts use `u32`, parents use `i32`, with magnitudes at most 100000.

Use the shared [rating criteria](../../RATING_CRITERIA.md) and complete source-matched measurements in the tables. Teaching versions are retained. Qualifying coverage is assessed separately for each language; a distinct optional implementation can keep its rating marker, but every retained star blocks green readiness. Each separately labelled optimized source needs its own qualification.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1671_dsu.cpp](1671_dsu.cpp) | G++ 13.2 x64 | dsu | O((N + M) log N) | AC | 0.187 s | 2736 KB | 11304020 |
| [1671_dsu.go](1671_dsu.go) | Go 1.14 x64 | dsu | O((N + M) log N) | AC | 0.171 s | 7576 KB | 11304036 |
| [1671_dsu.java](1671_dsu.java) | Java 1.8 | dsu | O((N + M) log N) | AC | 0.140 s | 6400 KB | 11304022 |
| [1671_dsu.py](1671_dsu.py) | Python 3.12 x64 | dsu | O((N + M) log N) | AC | 0.328 s | 35904 KB | 11304037 |
| [1671_dsu.rs](1671_dsu.rs) | Rust 1.75 x64 | dsu | O((N + M) log N) | AC | 0.046 s | 11480 KB | 11304038 |
| [1671_dsu_parsing.py](1671_dsu_parsing.py) | Python 3.12 x64 | dsu | O((N + M) α(N)) | AC | 0.343 s | 10584 KB | 11304034 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1671_dsu_optimized.cpp](1671_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O((N + M) α(N)) | AC | 0.031 s | 1348 KB | 11304032 |
| [1671_dsu_optimized.go](1671_dsu_optimized.go) | Go 1.14 x64 | dsu | O((N + M) log N) | AC | 0.031 s | 5920 KB | 11304261 |
| [1671_dsu_optimized.java](1671_dsu_optimized.java) | Java 1.8 | dsu | O((N + M) α(N)) | AC | 0.125 s | 2064 KB | 11304033 |
| [1671_dsu_optimized.rs](1671_dsu_optimized.rs) | Rust 1.75 x64 | dsu | O((N + M) α(N)) | AC | 0.031 s | 3936 KB | 11304035 |
