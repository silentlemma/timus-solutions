# 1229. A second layer of bricks that never repeats the first

[Timus 1229](https://acm.timus.ru/problem.aspx?space=1&num=1229) · difficulty 386 · constructive

Original problem from the Central Russia regional quarterfinal of the ACM ICPC 2002–2003, Rybinsk, October 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

An `N × M` field, both sides even and at most 100, is covered by a layer
of 1 × 2 bricks, each marked by its number in its two cells. Lay a second
layer of such bricks over the whole field so that no brick of the second
layer lies exactly on a brick of the first, or print `-1` if that is
impossible.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Even integers `2 ≤ N,M ≤ 100`, then N rows of M integers describing a valid first layer. Each brick has a distinct label in `1..N*M/2`, written in both of its edge-adjacent cells. Numbers are separated by one or more spaces.

## Output

Print N rows of M integer labels in `1..N*M/2` for a second layer, each label occupying exactly two edge-adjacent cells. No pair may coincide with a first-layer brick. Print `-1` if no layer exists; the construction below proves one always exists for this input domain.

## Checking

Output integers use ASCII decimal digits with an optional sign. The checker rejects underscores and non-ASCII digits before conversion; `python tests/test_checker.py` exercises these cases and accepts the stored valid answer.

`tests/tests.json` uses `checker`, not comparison with one stored arrangement. The checker parses exactly N*M integer tokens, checks the label range `1..N*M/2`, two edge-adjacent cells per label and absence of first-layer pairs. It ignores whitespace layout, so row formatting is not enforced locally; solutions still print N rows. `-1` fails because a layer always exists. The former 2×2 test with labels 7 and 3 was outside the input domain and now uses the valid labels 2 and 1.

## Examples

### Example 1

Input:

```
4 2
1 2
1 2
3 3
4 4
```

Output:

```
1 1
2 2
3 4
3 4
```

## Solution

Cut the field into 2 × 2 blocks and cover each with two bricks, either
both lying (one on the top row, one on the bottom row) or both standing
(one in each column). A lying brick can only repeat the first layer if a
first-layer brick fills that row of the block exactly. But then that
brick holds one cell of each column of the block, so no first-layer
brick can fill a column of the block, and standing bricks are safe. So:
lay the bricks flat unless the first layer has a brick on the block's top
or bottom row, and stand them up otherwise. A second layer therefore
always exists, and `-1` is never needed. `O(NM)`.

Pitfalls:

- the first-layer bricks may cross the borders of the 2 × 2 blocks; only
  bricks lying wholly inside a block can be repeated, which is what the
  test looks at;
- the numbering of the second layer is free; numbering block by block is
  enough.

The current test suite covers horizontal, vertical, staggered and cross-block first layers. Output geometry is checked independently as well as by the repository checker; stored expected arrangements are only examples of valid answers.

All simple implementations store both N×M grids, O(NM) entries. Basic Python keeps references to input strings in the first grid and compares those labels textually; the second grid contains integers. The other basic implementations store integer labels. C++/Go add bounded I/O buffers. Python also retains the split input tokens and builds the joined output; Rust retains the whole input and formatted rows; Java accumulates the whole output in a StringBuilder. Counting I input bytes and R output characters gives O(NM+I+R) storage for Python/Rust and O(NM+R+B) for Java with I/O buffer B. Labels are bounded by 5000, so their width is bounded and these simplify to O(NM) for the stated domain. Time is O(NM), including bounded-width input/output, and writing the answer alone requires Ω(NM).

## Optimized solutions

Go and Rust consume two rows at a time, retain one orientation flag per aligned 2×2 block and generate the two output rows directly. If either input row contains a horizontal brick inside the block, both output bricks stand; otherwise both lie flat. This is an O(M+B) streaming design with I/O buffer space B, but the actual implementations reserve a fixed 50-flag array even for smaller M. Go also reserves fixed 1024-byte input/output arrays and four decimal digits; Rust uses locked buffered standard input and BufWriter. Neither fast version stores a whole grid or whole output.

The source-bound cached audit qualifies all seven versions under the shared [rating criteria](../../../docs/RATING_CRITERIA.md). Simple C++ 296 KB and Java 960 KB require time only and satisfy the ordinary ranking rule. Simple Python 1384 KB requires both metrics and uses the third reference among three exact-compiler peers. Both Go versions use their sole exact-compiler reference: simple Go 1304 KB requires both metrics, fast Go 800 KB only time. Both Rust versions require time only against their sole exact-compiler reference; raw 0.001 s is preserved, with comparison time floored to 0.015 s. Thus the C++/Java/Python bases already cover their fast sets without duplicate files. Apply the shared [rating criteria](../../../docs/RATING_CRITERIA.md). Memory strictly below 1024 KB is exempt; otherwise both metrics apply. Exact-compiler small cohorts use their designated reference and tick-aware time limit. A qualifying basic implementation closes its language family without a duplicate.

## Language notes

These notes describe the simple implementations.

- All languages scan the 2 × 2 blocks in the same order and number the
  bricks the same way.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1229_constructive.cpp](1229_constructive.cpp) | G++ 13.2 x64 | constructive | O(NM) | AC | 0.015 s | 296 KB | 11283741 |
| [1229_constructive.go](1229_constructive.go) | Go 1.14 x64 | constructive | O(NM) | AC | 0.031 s | 1304 KB | 11283742 |
| [1229_constructive.java](1229_constructive.java) | Java 1.8 | constructive | O(NM) | AC | 0.093 s | 960 KB | 11283747 |
| [1229_constructive.py](1229_constructive.py) | Python 3.12 x64 | constructive | O(NM) | AC | 0.062 s | 1384 KB | 11283744 |
| [1229_constructive.rs](1229_constructive.rs) | Rust 1.75 x64 | constructive | O(NM) | AC | 0.015 s | 432 KB | 11283748 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1229_constructive_optimized.go](1229_constructive_optimized.go) | Go 1.14 x64 | constructive | O(NM) | AC | 0.031 s | 800 KB | 11328269 |
| [1229_constructive_optimized.rs](1229_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(NM) | AC | 0.001 s | 188 KB | 11310586 |
