# 1210. The cheapest climb through levels of planets

[Timus 1210](https://acm.timus.ru/problem.aspx?space=1&num=1210) · difficulty 169 · dp

Original problem by Leonid Volkov, from the USU Open Collegiate Programming Contest, October 2002, Junior Session.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Planets are arranged in levels 0 to `N`, `0 < N < 30`, at most 30 per
level, and level 0 holds a single planet, the traveller's home. Links
lead only from a planet of one level to planets of the next, and each
costs an integer from `−32768` to `32767`; a negative cost means the
spirit guarding it pays the traveller. Find the cheapest route from home
to any planet of level `N`; it may be negative. A route is known to
exist.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`, then `N` blocks separated by lines holding `*`. Block `i` starts
with the number `K_i` of planets on level `i`, numbered from 1 to `K_i`;
then, for each of them in that order, a line of pairs "planet of level
`i − 1`, cost" ended by `0`.

## Output

The least total cost.

## Examples

### Example 1

Input:

```
3
3
1 8 0
1 3 0
0
*
2
1 -4 2 7 0
3 -100 0
*
2
1 2 2 -30000 0
1 -9 0
```

Output:

```
-5
```

## Solution

The map is layered and every link climbs one level, so there are no
cycles and negative costs do no harm: the cheapest way to a planet is the
cheapest way to one of the planets linking to it plus that link. Keep the
cheapest cost for every planet of the current level, starting with 0 for
home, and build the next level's costs from the incoming links listed in
its block. The answer is the smallest cost on level `N`.

Let `P` be the total number of planets in levels 1 through N, `L` the number of links, and `W ≤ 30` the maximum level width. Initializing and visiting even a planet with no incoming links takes work: the algorithm is `O(N + P + L)` time on bounded integer tokens. Reading an input of `I` bytes also costs `O(I)` byte processing. Only two levels of costs are retained, `O(W)` auxiliary DP space; the graph is not stored. Simple Python retains split input tokens and simple Rust retains its input String, adding `O(I)` space. Simple Java also retains the current input line, so its reader adds `O(H + B)` for maximum line length H and library buffer B. Simple C++/Go use bounded buffers and current tokens. Optimized C++/Java/Rust add a 4096-byte input buffer; optimized Python adds chunks, split tokens and one unfinished token, `O(B + T)` for chunk size B and maximum token length T, bounded for legal numbers.

Pitfalls:

- a planet may have no incoming link at all, or only links from
  unreachable planets; such a planet must stay unreachable instead of
  passing on a generous link from it;
- the `*` lines are only separators and can be skipped when reading
  numbers;
- the total stays below `30 · 32768` in absolute value, so 32-bit integers
  are enough.

The answers were compared with a separately written solution on 300
random maps, half of them with unreachable planets.

## Optimized solutions

The optimized C++ solution parses the signed numbers by hand from a 4 KB
buffer refilled with `fread`, skipping the `*` separators along with the
other characters that are not part of a number, instead of reading every
token into a `std::string` and converting it with `std::stoi`; it prints
with `printf`, so `iostream` is not used at all. Its sentinel for an
unreachable planet is 1 000 000, which exceeds any route cost, since a
route has fewer than 30 links of at most 32 768 in absolute value:
{1210_dp_optimized.cpp}.

The optimized Java solution reads the input in 4 KB blocks and parses
the signed numbers by hand, skipping the `*` separators, instead of
splitting lines with `StringTokenizer` into strings, and finds the
minimum with a plain loop instead of `Arrays.stream`. Its sentinel for
an unreachable planet is 1 000 000, which exceeds any route cost, since
a route has fewer than 30 links of at most 32 768 in absolute value:
{1210_dp_optimized.java}.

The optimized Python solution reads the input in 4 KB chunks and splits
each chunk into tokens, carrying only an unfinished token over to the
next chunk, instead of reading and splitting the whole input at once,
so the input is never held in memory as a whole; the `*` tokens are
dropped as they come: {1210_dp_optimized.py}.

The optimized Rust solution parses the signed numbers by hand from a
4 KB buffer that is refilled from the standard input, skipping the `*`
separators, instead of reading the whole input into a `String`, so apart
from the costs of two levels only this buffer is held. Its sentinel for
an unreachable planet is 1 000 000, which exceeds any route cost, since
a route has fewer than 30 links of at most 32 768 in absolute value:
{1210_dp_optimized.rs}.

### Measured gains

These are historical differences between the paired Accepted measurements in the tables, not a separate admission rule or a guarantee across runs. The simple sources are retained. Negative reduction means increased cost. C++ uses the raw 0.031 s to 0.001 s pair for its percentage; the comparison-time floor from the ranking policy does not rewrite recorded measurements.

- `1210_dp_optimized.cpp`: time reduction +96.77%; memory reduction
  +65.62%; base: `1210_dp.cpp`.

- `1210_dp_optimized.java`: time reduction +22.14%; memory reduction
  +92.73%; base: `1210_dp.java`.

- `1210_dp_optimized.py`: time reduction +25.60%; memory reduction
  +83.15%; base: `1210_dp.py`.

- `1210_dp_optimized.rs`: time reduction +0.00%; memory reduction
  +74.86%; base: `1210_dp.rs`.

## Language notes

The cached exact-source audit and shared [rating criteria](../../RATING_CRITERIA.md) qualify optimized C++/Java/Python, simple Go and both Rust implementations. Simple C++/Java/Python remain unstarred teaching sources. Go at 1220 KB needs time and memory under its exact-compiler reference comparison. The qualifying optimized versions and both Rust versions are below 1024 KB and use time only; Rust falls back to the same-language cohort because it has no exact-compiler rivals. No separate first-place or 30%-improvement admission applies.

Simple C++/Go/Java and both Python readers explicitly discard literal `*` tokens. Simple Rust filters those tokens before lazy integer parsing of its retained String. Optimized C++/Java/Rust instead scan signed numbers from bytes and skip nonnumeric separators, including `*`; optimized Rust does not filter a token stream.

## Checking

`tests/tests.json` uses `tokens`: the single integer result is compared ignoring whitespace and line breaks; additional or missing tokens fail. The own example includes an unreachable branch with tempting negative edges. Other fixtures cover signed cost bounds, zero ties, dead ends, unsorted links and the maximum number of levels.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1210_dp.cpp](1210_dp.cpp) | G++ 13.2 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.031 s | 384 KB | 11283629 |
| [1210_dp.go](1210_dp.go) | Go 1.14 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.031 s | 1220 KB | 11283633 |
| [1210_dp.java](1210_dp.java) | Java 1.8 | dp | O(N + P + L) time; see storage analysis | AC | 0.140 s | 5668 KB | 11283635 |
| [1210_dp.py](1210_dp.py) | Python 3.12 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.125 s | 3276 KB | 11283634 |
| [1210_dp.rs](1210_dp.rs) | Rust 1.75 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.046 s | 732 KB | 11283636 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1210_dp_optimized.cpp](1210_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.001 s | 132 KB | 11307238 |
| [1210_dp_optimized.java](1210_dp_optimized.java) | Java 1.8 | dp | O(N + P + L) time; see storage analysis | AC | 0.109 s | 412 KB | 11307239 |
| [1210_dp_optimized.py](1210_dp_optimized.py) | Python 3.12 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.093 s | 552 KB | 11307241 |
| [1210_dp_optimized.rs](1210_dp_optimized.rs) | Rust 1.75 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.046 s | 184 KB | 11307240 |
