# 1303. Minimal Coverage

[Timus 1303](https://acm.timus.ru/problem.aspx?space=1&num=1303) · difficulty 174 · greedy

Original problem from the Second Ural Team Student Programming Championship, Yekaterinburg, April 3–4, 1998.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given from 1 to 99 999 segments [Li, Ri] with integer ends
(−50 000 ≤ Li < Ri ≤ 50 000), choose as few of them as possible that
together cover [0, M], 1 ≤ M ≤ 5000. Print their number and the
chosen segments in increasing order of left ends, or `No solution`.

Time limit: 1 second. Memory limit: 64 MB.

## Input

M, then the segments, one pair per line, ended by the pair `0 0`.

## Output

The count and then the segments, one per line, or `No solution`.

## Checking

Any minimal cover is accepted. The checker verifies that the count is
the minimum, that every printed segment appears in the input (no more
often than there), that the left ends do not decrease, and that the
segments leave no point of [0, M] uncovered. When no cover exists, the
output must be `No solution`.

## Examples

### Example 1

Input:

```
6
-3 0
0 2
3 8
0 0
```

Output:

```
No solution
```

### Example 2

Input:

```
9
-2 0
-1 4
0 3
3 9
4 7
0 0
```

Output:

```
2
-1 4
3 9
```

## Solution

The classic greedy. Keep the right end c of the part [0, c] covered so
far, starting with c = 0. Among the segments with L ≤ c take the one
with the largest R. If even that R is not beyond c, a point just to the
right of c can never be covered: `No solution`. Otherwise take it and
set c = R. Stop when c ≥ M.

Taking the furthest reach is safe: whatever segment an optimal cover
uses at this point ends no further, so swapping it for ours keeps the
cover valid and the count the same.

With the segments sorted by left end, one pointer moves through them
once, since a segment passed over once cannot help later (its R is at
most the current c). The chosen segments come out in increasing order
of left ends automatically. Sorting takes `O(N log N)` time, followed
by a linear scan. Let K be the number chosen, I input bytes, Z output
bytes and B bounded I/O buffers. All simple versions store N input
segments and K selected segments/references. C++ and Go use
`O(N+K+B)` auxiliary space; sorting stack is within this bound. Java
also retains its output builder and sorting reference workspace:
`O(N+K+Z+B)`. Python retains input tokens, segments and formatted
answer strings: `O(I+N+K+Z+B)`. Rust retains the full input and uses
stable-sort scratch space but streams output: `O(I+N+K+B)`.
Every selected interval extends an integer frontier, so
`K ≤ min(N,M)`; with bounded endpoint widths Z is `O(K)`. Thus
the conventional simple-space bound is `O(N)`, and the optimized
bucket/answer bounds remain `O(M)` including stored selections.

Pitfalls:

- covering means no gap inside [0, M]: segments that only touch at a
  point, like [0, 2] and [2, 5], are fine (test 04), but [0, 4] and
  [5, 10] leave a gap (test 06);
- a segment ending at 0 does not help (tests 02 and 09);
- the pair `0 0` is only the end marker, since every real segment has
  L < R.

An independent acyclic endpoint DP with range-minimum queries checks
the optimal count on every stored/generated input. It is verified
against complete subset enumeration on 400 seeded small inputs;
both actual Python main functions are also checked on those inputs.
Each output is validated as its own minimal cover, not by comparing
the text of different valid covers.

## Optimized solutions

The optimized C++ solution neither stores nor sorts the segments. Since
the ends are integers and M ≤ 5000, it keeps one bucket for each left
end from 0 to M − 1 with the segment that reaches furthest from there;
segments starting below 0 share the bucket of 0, and segments that start
at M or later or end at 0 or earlier are dropped, since they never help.
On equal reaches a bucket keeps the smaller left end, so the same cover
is printed. The greedy then scans the M buckets once: `O(N + M)` time
and `O(M)` memory. The numbers are parsed by hand from 4 KB blocks
instead of with `scanf`: {1303_greedy_optimized.cpp}.

The optimized Go solution neither stores nor sorts the segments. Since
the ends are integers and M ≤ 5000, it keeps one bucket for each left
end from 0 to M − 1 with the segment that reaches furthest from there;
segments starting below 0 share the bucket of 0, and segments that start
at M or later or end at 0 or earlier are dropped, since they never help.
On equal reaches a bucket keeps the smaller left end, so the same cover
is printed. The greedy then scans the M buckets once: `O(N + M)` time
and `O(M)` memory. The numbers are parsed byte by byte from the buffered
reader instead of as words of a `bufio.Scanner`:
{1303_greedy_optimized.go}.

The optimized Java solution neither stores nor sorts the segments. Since
the ends are integers and M ≤ 5000, it keeps one bucket for each left
end from 0 to M − 1 with the segment that reaches furthest from there;
segments starting below 0 share the bucket of 0, and segments that start
at M or later or end at 0 or earlier are dropped, since they never help.
On equal reaches a bucket keeps the smaller left end, so the same cover
is printed. The greedy then scans the M buckets once: `O(N + M)` time
and `O(M)` memory instead of an array of up to 99 999 `long[]` pairs
sorted with a comparator. The numbers are parsed by hand from 4 KB
blocks instead of with `StreamTokenizer`: {1303_greedy_optimized.java}.

The optimized Python solution neither stores nor sorts the segments.
Since the ends are integers and M ≤ 5000, it keeps one bucket for each
left end from 0 to M − 1 with the segment that reaches furthest from
there; segments starting below 0 share the bucket of 0, and segments
that start at M or later or end at 0 or earlier are dropped, since they
never help. On equal reaches a bucket keeps the smaller left end, so the
same cover is printed. The greedy then scans the M buckets once:
`O(N + M)` time and `O(M)` memory. The input is read line by line,
relying on one pair per line, instead of being read and split all at
once: {1303_greedy_optimized.py}.

The optimized Rust solution neither stores nor sorts the segments. Since
the ends are integers and M ≤ 5000, it keeps one bucket for each left
end from 0 to M − 1 with the segment that reaches furthest from there;
segments starting below 0 share the bucket of 0, and segments that start
at M or later or end at 0 or earlier are dropped, since they never help.
On equal reaches a bucket keeps the smaller left end, so the same cover
is printed. The greedy then scans the M buckets once: `O(N + M)` time
and `O(M)` memory. The input is read line by line, relying on one pair
per line, instead of being read into one string:
{1303_greedy_optimized.rs}.

### Measured gains

Each optimized version has Accepted and reduces time or memory by at
least 30% against the base version in the same language. The base
sources are retained. Negative reduction means increased cost. The
asterisk concerns the rating target only.

- `1303_greedy_optimized.cpp`: time reduction +88.00%; memory reduction
  +87.46%; base: `1303_greedy.cpp`.

- `1303_greedy_optimized.go`: time reduction +67.39%; memory reduction
  +85.08%; base: `1303_greedy.go`.

- `1303_greedy_optimized.java`: time reduction +57.34%; memory reduction
  +89.70%; base: `1303_greedy.java`.

- `1303_greedy_optimized.py`: time reduction +31.60%; memory reduction
  +94.85%; base: `1303_greedy.py`.

- `1303_greedy_optimized.rs`: time reduction -106.67%; memory reduction
  +93.76%; base: `1303_greedy.rs`.

## Language notes

- All languages break ties the same way, by the first segment in
  sorted order, so they print the same cover.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1303_greedy.cpp](1303_greedy.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.125 s | 1372 KB | 11284796 |
| [1303_greedy.go](1303_greedy.go) | Go 1.14 x64 | greedy | O(N log N) | AC | 0.046 s | 8068 KB | 11284802 |
| [1303_greedy.java](1303_greedy.java) | Java 1.8 | greedy | O(N log N) | AC | 0.218 s | 8312 KB | 11284806 |
| [1303_greedy.py](1303_greedy.py) | Python 3.12 x64 | greedy | O(N log N) | AC | 0.250 s | 24780 KB | 11284804 |
| [1303_greedy.rs](1303_greedy.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.015 s | 3716 KB | 11284810 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1303_greedy_optimized.cpp](1303_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N + M) | AC | 0.015 s | 172 KB | 11307319 |
| [1303_greedy_optimized.go](1303_greedy_optimized.go) | Go 1.14 x64 | greedy | O(N + M) | AC | 0.015 s | 1204 KB | 11307326 |
| [1303_greedy_optimized.java](1303_greedy_optimized.java) | Java 1.8 | greedy | O(N + M) | AC | 0.093 s | 856 KB | 11307323 |
| [1303_greedy_optimized.py](1303_greedy_optimized.py) | Python 3.12 x64 | greedy | O(N + M) | AC | 0.171 s | 1276 KB | 11328271 |
| [1303_greedy_optimized.rs](1303_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(N + M) | AC | 0.031 s | 232 KB | 11307329 |
