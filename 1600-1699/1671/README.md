# 1671. Anansi's Cobweb

[Timus 1671](https://acm.timus.ru/problem.aspx?space=1&num=1671) · difficulty 105 · dsu

Original problem by Dmitry Poletaev (prepared by Alex Samsonov), from the Ural SU Contest at the Petrozavodsk Summer Training Camp, August 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A cobweb has N knots and M threads between pairs of knots. Q of the
threads are cut one by one in a given order. After each cut, print how
many pieces (connected parts) the web falls into.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N and M (2 ≤ N ≤ 100000, 1 ≤ M ≤ 100000), the M threads as pairs of
different knots numbered from 1 to N, then Q (1 ≤ Q ≤ M) and the
numbers of the threads to cut, all different; the threads are numbered
from 1 to M in input order.

## Output

The Q numbers of pieces, separated by spaces.

## Checking

The repository uses `judging: tokens`: exactly Q output tokens must match the expected component counts in cut order. Spaces and line breaks between tokens are ignored; integer spelling is compared as text, so leading zeros or plus signs do not match the stored answer. Missing or extra tokens fail. Counts include isolated vertices and initially disconnected components; parallel edges are distinct by input index. The examples show the state after each removal, not before it. Former published examples remain as tests 08 and 09.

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

Independent tests remove edges in forward order and recount connected components by graph search after every cut, including isolated vertices and distinct parallel edges. This checks the reverse-time off-by-one convention without reusing DSU.

## Optimized solutions

The optimized C++ solution parses the numbers by hand from 8 KB blocks
read with `fread` instead of calling `scanf` for each, joins by size,
with a root holding minus the size of its set, so that the trees stay
shallow, writes each answer over the cut it belongs to once that cut is
processed instead of keeping a second array, and prints the answers with
`printf` instead of collecting them in a string:
[1671_dsu_optimized.cpp](1671_dsu_optimized.cpp).

The optimized Go solution parses the numbers byte by byte from a 64 KB
buffered reader and prints them with `strconv` through a 64 KB writer,
instead of `fmt.Fscan` and `fmt.Fprint`; the union-find is the same:
[1671_dsu_optimized.go](1671_dsu_optimized.go).

The optimized Java solution parses the numbers by hand from 8 KB blocks
instead of `StreamTokenizer`, joins by size, with a root holding minus
the size of its set, so that the trees stay shallow, writes each answer
over the cut it belongs to once that cut is processed instead of keeping
a second array, and prints the digits through an 8 KB byte buffer
instead of collecting the output in a `StringBuilder`:
[1671_dsu_optimized.java](1671_dsu_optimized.java).

The optimized Python solution reads the input line by line and keeps the
ends of the threads and the cuts in arrays of 32-bit unsigned integers,
which hold them since they are at most 100000, instead of keeping every
token of the input as a byte string; it joins by size, with a root
holding minus the size of its set, so that the trees stay shallow, and
writes each answer over the cut it belongs to once that cut is processed
instead of building a second list: [1671_dsu_optimized.py](1671_dsu_optimized.py).

The optimized Rust solution parses the numbers straight from the input
bytes instead of collecting them all into a vector first, keeps the
threads as pairs of `u32` and the parents as `i32`, which hold them
since N and M are at most 100000, instead of `usize`, joins by size,
with a root holding minus the size of its set, so that the trees stay
shallow, writes each answer over the cut it belongs to once that cut is
processed, and prints through a `BufWriter` instead of joining a vector
of strings: [1671_dsu_optimized.rs](1671_dsu_optimized.rs).

### Measured gains

Each optimized version has Accepted and reduces time or memory by at
least 30% against the base version in the same language. The base
sources are retained. Negative reduction means increased cost. The
asterisk concerns the rating target only.

- `1671_dsu_optimized.cpp`: time reduction +83.42%; memory reduction
  +50.73%; base: `1671_dsu.cpp`.

- `1671_dsu_optimized.go`: time reduction +81.87%; memory reduction
  +21.86%; base: `1671_dsu.go`.

- `1671_dsu_optimized.java`: time reduction +10.71%; memory reduction
  +67.75%; base: `1671_dsu.java`.

- `1671_dsu_optimized.py`: time reduction -4.57%; memory reduction
  +70.52%; base: `1671_dsu.py`.

- `1671_dsu_optimized.rs`: time reduction +32.61%; memory reduction
  +65.71%; base: `1671_dsu.rs`.

## Language notes

All teaching versions use path compression without union by size: the stated O((N+M) log N) is a conservative amortized bound, including initialization and Q≤M removals. Optimized Go retains that same unbalanced DSU and a separate answer slice; its improvement is buffered decimal I/O. Optimized C++, Java, Python and Rust combine path compression with union by size and therefore take O((N+M) α(N)) amortized DSU work, where α is inverse Ackermann; their four complexity cells use that tighter bound.

C++/Java alternatives stream through fixed 8192-byte input buffers; Go uses refillable 65536-byte reader/writer buffers, not a cap on total input. Python teaching retains all input byte tokens; the alternative retains 2 M endpoints and Q cut/answer entries in `array("I")` (four-byte elements on the judge), a Python-int parent list and M-byte marker. It only tokenizes one line at a time, but the last cut line can itself contain Q values, and the final join still materializes output strings. If I is raw input size, L the longest line and B formatted output size, read-all Python/Rust variants retain O(I) input and assembled-output variants O(B); streamed Python can transiently use O(L+B). Optimized Rust still reads ALL raw bytes with read_to_end; it avoids the second full integer vector, not the input bytes. Its endpoint pairs/cuts use `u32`, parents use `i32`, with magnitudes at most 100000.

Current coverage uses the shared [rating criteria](../../RATING_CRITERIA.md), not a separate 30% improvement admission. Every displayed run is at least 1024 KB and therefore needs both metrics. The optimized source qualifies in all five families. Teaching Go, Java and Rust also qualify; teaching C++ fails both usual rank limits, and teaching Python meets the time rank but misses memory. Keep all five teaching versions for correctness and clarity. Go has five exact-version rivals and uses third #9596821 at 0.25 s / 12128 KB, limits 0.2875 s / 13947.20 KB. Rust has three exact-version rivals and uses third #11231297 at 0.093 s / 11284 KB, limits 0.109 s / 12976.60 KB. Java alternatives both meet top ten in both metrics; Python optimized places 10/53 in time and 1/53 in memory. The historical gains above describe the paired Accepted runs only; slower reported Python time alongside lower memory is preserved, not called a controlled speedup. Source bytes and all Accepted/compiler/time/memory pairs are unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1671_dsu.cpp](1671_dsu.cpp) | G++ 13.2 x64 | dsu | O((N + M) log N) | AC | 0.187 s | 2736 KB | 11304020 |
| [1671_dsu.go](1671_dsu.go) | Go 1.14 x64 | dsu | O((N + M) log N) | AC | 0.171 s | 7576 KB | 11304036 |
| [1671_dsu.java](1671_dsu.java) | Java 1.8 | dsu | O((N + M) log N) | AC | 0.140 s | 6400 KB | 11304022 |
| [1671_dsu.py](1671_dsu.py) | Python 3.12 x64 | dsu | O((N + M) log N) | AC | 0.328 s | 35904 KB | 11304037 |
| [1671_dsu.rs](1671_dsu.rs) | Rust 1.75 x64 | dsu | O((N + M) log N) | AC | 0.046 s | 11480 KB | 11304038 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1671_dsu_optimized.cpp](1671_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O((N + M) α(N)) | AC | 0.031 s | 1348 KB | 11304032 |
| [1671_dsu_optimized.go](1671_dsu_optimized.go) | Go 1.14 x64 | dsu | O((N + M) log N) | AC | 0.031 s | 5920 KB | 11304261 |
| [1671_dsu_optimized.java](1671_dsu_optimized.java) | Java 1.8 | dsu | O((N + M) α(N)) | AC | 0.125 s | 2064 KB | 11304033 |
| [1671_dsu_optimized.py](1671_dsu_optimized.py) | Python 3.12 x64 | dsu | O((N + M) α(N)) | AC | 0.343 s | 10584 KB | 11304034 |
| [1671_dsu_optimized.rs](1671_dsu_optimized.rs) | Rust 1.75 x64 | dsu | O((N + M) α(N)) | AC | 0.031 s | 3936 KB | 11304035 |
