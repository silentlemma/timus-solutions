# 1116. Cutting one piecewise-constant function by the domain of another

[Timus 1116](https://acm.timus.ru/problem.aspx?space=1&num=1116) · difficulty 333 · two_pointers

Original problem by Oleg Kats, from the USU Open Collegiate Programming Contest, October 2001, Junior Session.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A piecewise-constant function is a list of disjoint half-open intervals
`[A, B)` with a value `Y` on each, sorted by `A`; two touching intervals
never have the same value. Given two such functions `F1` and `F2` (each
with `1 ≤ N ≤ 15000` intervals, `|A|, |B| < 32000`, `A < B`, `|Y| ≤ 100`),
build `F`: it equals `F1` wherever `F1` is defined and `F2` is not, and is
undefined everywhere else.

All interval endpoints A,B and values Y are integers.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

Two lines, one per function: `N`, then `N` triples `A B Y`.

## Output

One line in the same format describing `F`; `0` alone if `F` is defined
nowhere.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
2 -6 0 7 0 5 -2
2 -4 1 4 3 4 6
```

Output:

```
3 -6 -4 7 1 3 -2 4 5 -2
```

## Solution

Both lists are sorted, so a single pass with two pointers is enough. For
each interval `[A, B)` of `F1`, walk a cursor from `A` to `B`: skip the
intervals of `F2` that end at or before the cursor; if the next one
already covers the cursor, jump the cursor to its end; otherwise emit the
piece from the cursor to the start of that interval (or to `B`) with the
value `Y`. The pointer into `F2` never moves back, so the whole pass is
`O(N1 + N2)`.

Let Q be the output count. Each masking interval can add at most one split, so Q ≤ N1+N2. The basic versions retain both lists and collect result pieces or text. With I bytes of input and P bytes of output, O(I+N1+N2+Q+P) covers input and output storage too. Optimized C++ and Go store the first list and stream the masks one at a time. They reserve N1+N2 result slots and fill Q of them, using O(N1+N2) auxiliary space. Optimized Rust keeps both lists and reserves space for N1+N2 result triples. The optimized Python version keeps the first list, split tokens of one line and output fragments. It needs O(I+N1+N2+Q+P) space including the joined answer.

The pieces need no merging: pieces cut from one interval are separated by
holes, and pieces of two different intervals can only touch where the
intervals touched, and those have different values.

Pitfalls:

- the intervals are half-open: `[0, 2)` and `[2, 4)` touch but do not
  overlap, so an interval of `F2` ending at `x` does not cover `x`;
- an interval of `F2` may span several intervals of `F1`, so its pointer
  must not advance just because one interval of `F1` is finished;
- when nothing is left, the answer is the single number `0`.

The answers were checked against a brute force that evaluates both
functions on every unit cell of the coordinate range and merges runs of
equal values back into intervals, on every test and 100 random pairs.

## Optimized solutions

Basic C++ reads int fields with scanf, builds one string with std::to_string and prints it with puts. The optimized sweep packs signed interval fields into 16 bits and uses separate 16 KiB buffers to parse and write decimal values. Once the sweep finishes, it writes the count followed by the stored triples.

The C++ and Go versions store each interval as three signed 16-bit values. They keep the first list and read the second as needed, retaining only the current masking interval. Each masking interval is read at most once. The output intervals are collected in a compact array because their count must be printed first. Time is O(N1 + N2).

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Go** — less time, less memory.
- **Python** — less time, less memory.
- **Rust** — same time, less memory.

## Language notes

Optimized Python converts only the endpoints of each mask and uses 32000, outside the coordinate range, after the last mask. A mask spanning several pieces stays active. Rust parses signed 16-bit integers directly from buffered bytes and formats each result triple in a reusable 21-byte buffer. Both know the result count before printing the first field.
## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1116_two_pointers.cpp](1116_two_pointers.cpp) | G++ 13.2 x64 | two_pointers | O(N1 + N2) | AC | 0.046 s | 1880 KB | 11279235 |
| [1116_two_pointers.go](1116_two_pointers.go) | Go 1.14 x64 | two_pointers | O(N1 + N2) | AC | 0.062 s | 6832 KB | 11279236 |
| [1116_two_pointers.java](1116_two_pointers.java) | Java 1.8 | two_pointers | O(N1 + N2) | AC | 0.125 s | 5400 KB | 11279239 |
| [1116_two_pointers.py](1116_two_pointers.py) | Python 3.12 x64 | two_pointers | O(N1 + N2) | AC | 0.14 s | 13144 KB | 11279238 |
| [1116_two_pointers.rs](1116_two_pointers.rs) | Rust 1.75 x64 | two_pointers | O(N1 + N2) | AC | 0.015 s | 2112 KB | 11279241 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1116_two_pointers_optimized.cpp](1116_two_pointers_optimized.cpp) | G++ 13.2 x64 | two_pointers | O(N1 + N2) | AC | 0.015 s | 412 KB | 11326648 |
| [1116_two_pointers_optimized.go](1116_two_pointers_optimized.go) | Go 1.14 x64 | two_pointers | O(N1 + N2) | AC | 0.031 s | 1712 KB | 11310385 |
| [1116_two_pointers_optimized.py](1116_two_pointers_optimized.py) | Python 3.12 x64 | two_pointers | O(N1 + N2) | AC | 0.093 s | 8568 KB | 11344155 |
| [1116_two_pointers_implementation_optimized.rs](1116_two_pointers_implementation_optimized.rs) | Rust 1.75 x64 | two_pointers, implementation | O(N1 + N2) | AC | 0.015 s | 440 KB | 11344255 |
