# 1178. Pairing up cities with straight roads that do not cross

[Timus 1178](https://acm.timus.ru/problem.aspx?space=1&num=1178) · difficulty 151 · geometry

Original problem by Pavel Atnashev, from the Third USU Personal Programming Contest, Ekaterinburg, February 16, 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There is an even number `N ≤ 10000` of cities at integer points with
coordinates up to `10⁹` in absolute value, no three on one line. Join
them in pairs by straight roads, each city in exactly one road, so that no
two roads cross.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`, then `N` lines, each with the two coordinates of a city.

## Output

`N/2` lines, each with the numbers of the two cities a road joins.

## Checking

Any plan is accepted if it pairs every city exactly once and no two roads
meet; the checker compares the roads whose x-ranges overlap.

## Examples

### Example 1

Input:

```
6
0 5
3 4
5 0
0 -5
-3 -4
-5 0
```

Output:

```
6 5
4 1
2 3
```

## Solution

Sort the cities by `x` and join the first with the second, the third
with the fourth, and so on. Each road then lies in its own vertical strip
between the `x` of its ends, and the strips of different roads overlap at
most in one border line. On that line each road has only an end, and the
ends are different cities, so the roads do not meet there. A road can be
vertical when its two cities share `x`, but then no other city lies on
that line, as no three cities are on one line. So no two roads meet.
`O(N log N)`.

Storage is O(N) words for city coordinates/indices or packed keys,
plus library-sort workspace: linear for stable Java/Python/Rust
sorts, logarithmic stack for C++/Go and optimized Rust. The O(N)
city array is still necessary when sorting in place. Java/Python/Rust
bases additionally retain I input bytes or characters; Java/Rust
output strings and Python output lines can occupy O(N log(N+1))
characters. Optimized Java retains such an output string too,
whereas optimized Python/Rust emit through bounded buffers.
Java/Rust optimized input buffers are 4 KB; Python keeps one
input line at a time. The coordinate/index bounds keep each
packed key fixed in size (Python needs at most 76 bits). Overall
time is O(I+N log N+N log(N+1)) including decimal output, and
O(N log N) when bounded-size coordinates/labels are counted as words.

Java 8 primitive long sorting may also allocate a linear merge buffer; its dual-pivot quicksort path has O(N²) worst-case time, despite usual O(N log N) behavior.

Pitfalls:

- ties on `x` need no special care, though the solutions break them by
  `y` to make the output reproducible;
- coordinates reach `10⁹` and fit in 32-bit integers; the solution
  only compares them.

Every printed plan passed the checker on all tests, including ten
thousand cities on conics with many shared `x` values.

## Optimized solutions

The optimized Java solution parses the numbers by hand from a 4 KB
buffer instead of collecting all lines into one string for a
`StringTokenizer`, and sorts a plain `long` array instead of boxed
`Integer` city numbers with a comparator. Each key is `x + 10⁹`, at most
2·10⁹ and so 31 bits, shifted above the 14-bit city index (less than
10000 < 2¹⁴). Only `x` is in the key: since no three cities are on one
line, at most two share an `x`, and one pass afterwards swaps such a
neighbouring pair when their `y` are in the wrong order:
{1178_geometry_optimized.java}.

The optimized Python solution relies on one city per line and reads the
lines one by one instead of splitting the whole input. It packs each
city into one integer, `x + 10⁹` and `y + 10⁹` of 31 bits each above the
14-bit city number, so that a plain `sort` orders the cities by `(x, y)`
without a key function or tuples, and it writes the pairs as it goes
instead of collecting a list of lines: {1178_geometry_optimized.py}.

The optimized Rust solution parses the numbers by hand from a 4 KB
buffer instead of reading the whole input into a `String` and a vector
of all numbers. It sorts `(x, y, number)` tuples of `i32`, enough for
coordinates up to `10⁹` in absolute value, with `sort_unstable`, which
needs no extra buffer, and writes through a `BufWriter`:
{1178_geometry_optimized.rs}.

### Measured gains

All optimized sources meet the shared [rating criteria](../../RATING_CRITERIA.md)
according to the source-bound cache. Below 1024 KB only time is
compared: optimized Java/Rust and simple C++/Rust. Optimized Python
and simple Go require both metrics and pass. Java/Python bases
remain unstarred teaching versions despite missing the target.
The following percentages describe measured tradeoffs, not an
independent 30% admission requirement; simple sources are preserved.

- `1178_geometry_optimized.java`: time reduction +33.57%; memory
  reduction +85.16%; base: `1178_geometry.java`.

- `1178_geometry_optimized.py`: time reduction +0.00%; memory reduction
  +66.30%; base: `1178_geometry.py`.

- `1178_geometry_optimized.rs`: time reduction -106.67%; memory
  reduction +61.78%; base: `1178_geometry.rs`.

## Language notes

- All languages sort the cities by `x`, breaking ties by `y`.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1178_geometry.cpp](1178_geometry.cpp) | G++ 13.2 x64 | geometry | O(N log N) | AC | 0.015 s | 388 KB | 11283266 |
| [1178_geometry.go](1178_geometry.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.031 s | 1676 KB | 11283270 |
| [1178_geometry.java](1178_geometry.java) | Java 1.8 | geometry | O(N log N) | AC | 0.140 s | 6872 KB | 11283277 |
| [1178_geometry.py](1178_geometry.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.078 s | 3276 KB | 11283275 |
| [1178_geometry.rs](1178_geometry.rs) | Rust 1.75 x64 | geometry | O(N log N) | AC | 0.015 s | 764 KB | 11283279 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1178_geometry_optimized.java](1178_geometry_optimized.java) | Java 1.8 | geometry | O(N log N) typical; O(N²) worst-case sort | AC | 0.093 s | 1020 KB | 11305836 |
| [1178_geometry_optimized.py](1178_geometry_optimized.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.078 s | 1104 KB | 11305838 |
| [1178_geometry_optimized.rs](1178_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(N log N) | AC | 0.031 s | 292 KB | 11305833 |
