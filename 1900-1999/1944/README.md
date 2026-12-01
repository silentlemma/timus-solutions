# 1944. An ASCII Map with Point Priority

[Timus 1944](https://acm.timus.ru/problem.aspx?space=1&num=1944) · difficulty 238 · implementation

Original problem from Open Ural FU Personal Contest 2012 | by Andrey Demidov.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Draw distinct integer points on a Cartesian grid, with x increasing right
and y increasing upwards. Each cell represents one coordinate pair.
Use * for an input point, + for the origin, - for the x-axis, | for
the y-axis and . elsewhere. A point overrides either axis and the origin;
axes may therefore be completely hidden. Draw the smallest rectangle
containing every point and the origin. Limits: 1 second, 64 MB.

## Input

n with 1≤n≤250, followed by n distinct integer pairs (x,y), where
−100≤x,y≤100. No two records describe the same point.

## Output

Rows go from U=max(0,max y) down to D=min(0,min y), inclusive. Columns
go from L=min(0,min x) through R=max(0,max x). Thus every row has
W=R−L+1 symbols, and there are H=U−D+1 rows. Print only the grid.

## Checking

Use the repository exact mode on decoded output text: ignore whitespace only at the very end of the complete output, then compare every remaining character, including internal spaces and newlines. This is not token comparison.

Historical validation: Both published new programs passed all 26
repository inputs and 69 independent extra inputs in their target Docker
compilers. Each actual extra output and exit code was re-read against an
independent per-coordinate oracle: occupied points first, then origin,
axes and background. Cases cover the origin, one row or column, hidden
axes, all quadrants, ±100, 250 points, explicit plus signs, CRLF and EOF.
The separate Python candidate also passed these 69 target runs and 2048
host executions including every nonempty subset of the 3×3 grid; those
2048 executions are not claimed as C++ or Java tests. All three candidates
have their own exact-source Accepted, but admission is checked separately.

## Examples

```
8
-10 5
-7 3
-4 2
-9 4
0 1
6 -1
3 0
8 -3
```

```
*.........|........
.*........|........
...*......|........
......*...|........
..........*........
----------+--*-----
..........|.....*..
..........|........
..........|.......*
```

## Solution

Initialize all four bounds to zero and expand them over the points.
For coordinate (x,y), row=U−y and column=x−L. This maps the rectangle
bijectively to indices 0..H−1 and 0..W−1, in the required orientation.

Fill an H×W grid with dots. At column −L of every row, place |.
Fill row U with -, then set its column −L to +. Finally overwrite
each input point's mapped cell with *. Emit rows from first to last.

The initial dots handle background cells. The vertical and horizontal
passes mark exactly x=0 and y=0. Their intersection is replaced by +,
and the last pass gives every point priority over those symbols.
Distinct points map to distinct cells. The zero-initialized bounds include
the origin even if all data lie in one quadrant, and no smaller bounds
could include all required coordinates. Therefore shape, symbols and
orientation are all correct, including a one-row or one-column drawing.

O(n+WH) time and space, including points and output. W,H≤201, and the
largest output is H(W+1)≤40602 ASCII bytes with newlines, below 64 KiB.
Bounds and indices fit ordinary signed integers.

Include zero in both coordinate ranges. Increasing screen row means
decreasing y; do not swap row and column offsets. The origin is + only
when no point occupies it. A point on an axis remains *. Do not print
numeric labels, spaces, extra borders or margins.

## Optimized solutions

`1944_implementation_bitmask.java`. Use a fixed bitmask grid instead of sorting packed points. Each of 201 rows has four long words; set each point directly, render the bounding box including the origin, then paint set bits over the axes so stars take precedence. The masks occupy 6432 bytes; retain the complete output of at most 40602 bytes for one write. With K marked cells, W/H output dimensions and 64-bit words, work is O(N+WH+4H+K), storage O(201*4+WH). Duplicate points are idempotent. This implementation_bitmask approach trades a fixed grid/full output for the retained sparse sorted-point implementation with reusable rows; both and the teaching source remain.

Exact-source Java 1.8 Accepted #11327417: 0.109 s / 440 KB. Saved 2026-11-20 compiler-cohort ranks, time then memory: 8/48; 1/48. Strict admission uses time only below 1024 KB: top ten or top 15%, ties share rank and percentage cutoff rounds up. Rank 8 passes the shared time-only criteria; there is no separate first-place target, and the bitmask Java row is correctly unstarred. The preserved previous variant has its own paired receipt #11308715 (Java 1.8): 0.125 s / 476 KB; do not mix measurements or runtimes. All teaching sources remain unchanged.

- `1944_implementation_bitmask.java`: 0.109 s / 440 KB; retained teaching base `1944_implementation.java` (Java 1.8): 0.125 s / 844 KB.

`1944_implementation_sorting.rs`. Replace the allocated W×H drawing and complete output buffer by sorting the distinct points by decreasing y, then increasing x. Walk output coordinates once alongside a point cursor, emitting a star for a point before considering origin or axes. Store points as two i16 coordinates, safe for the promised [-100,100] range, and retain bounds that include the origin. Time O(n log n+WH), space O(n), trading sorting for removal of the grid/output allocations. This different sorting implementation has a separate filename; preserve the simple grid source.

Compared with `1944_implementation.rs`: time 0.031 s → 0.015 s; memory 348 KB → 68 KB.

Render one row at a time rather than allocate the complete drawing. Sort packed point coordinates so points of a row are consecutive. Initialize the row with background and the visible axis, construct the horizontal axis and origin when needed, then overlay points last. This preserves the exact symbol priority and descending vertical order. Reuse a row buffer and stream it; storage depends on the points and row width, not the drawing area. Sorting does not remove the time needed to print every cell.

- `1944_implementation_optimized.cpp`: 0.015 s / 116 KB; base `1944_implementation.cpp`: 0.015 s / 472 KB; relative change: time -0.0%, memory -75.4%.
- `1944_implementation_optimized.java`: 0.125 s / 476 KB; base `1944_implementation.java`: 0.125 s / 844 KB; relative change: time -0.0%, memory -43.6%.
- `1944_implementation_optimized.py`: 0.140 s / 332 KB; base `1944_implementation.py`: 0.093 s / 636 KB; relative change: time +50.5%, memory -47.8%.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1944_implementation_parsing_optimized.py`. The standalone program flushes both output streams before os._exit(0), avoiding interpreter teardown after the complete answer has been written. This changes process shutdown, not the mathematical algorithm; the simple version remains available.

Accepted #11328765 (Python 3.12 x64): **0.078 s / 904 KB**. Archived comparison: `1944_implementation.py` (Python 3.12 x64) — 0.093 s / 636 KB (#11291907).

## Language notes

The 18 November 2026 snapshot belongs to the historical comparisons above. Current admission uses the [shared rating criteria](../../RATING_CRITERIA.md) and the saved audit, without a submission-ID or date cutoff. Exclude other authors' times below 0.015 s before selecting cohorts; keep exactly 0.015 s and floor only our own time. Compare current compiler versions of the same language family, falling back to older versions only when the current cohort has no rivals. Historical time/memory pairs remain unchanged.

`1944_implementation_sorting.rs`: the saved audit has no rival Rust 1.75 submissions, so it uses two older Rust results (1.25 and 1.45 x64). Our shared time rank is 1/3 and our memory is 68 KB, so time alone passes the ordinary top-ten rule. The exact-compiler small-cohort override does not apply: there are zero rivals on our exact compiler. The measured improvement over the simple source remains historical evidence, not an admission rule.

All language families use the same policy. Ordinary admission requires either shared ranks at most ten or ranks within the top 15% for every required metric. Our memory below 1024 KB makes time the only required metric; at 1024 KB or more, both time and memory count. When there are 1–10 rivals on the exact compiler, replace rank admission with reference position min(3, rival count), sorted by time then memory: allow 15% regression, with at least one displayed timer tick for time. A 30% improvement over our own base and a separate first-place target are not admission rules. A missing comparator is unknown and needs source-bound qualitative evidence rather than an invented rank. Existing asterisks and Accepted measurement pairs are preserved.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1944_implementation.cpp](1944_implementation.cpp) | G++ 13.2 x64 | implementation | O(n+WH) | AC | 0.015 s | 472 KB | 11291904 |
| [1944_implementation.go](1944_implementation.go) | Go 1.14 x64 | implementation | O(n+WH) | AC | 0.031 s | 1420 KB | 11291906 |
| [1944_implementation.java](1944_implementation.java) | Java 1.8 | implementation | O(n+WH) | AC | 0.125 s | 844 KB | 11291912 |
| [1944_implementation.py](1944_implementation.py) | Python 3.12 x64 | implementation | O(n+WH) | AC | 0.093 s | 636 KB | 11291907 |
| [1944_implementation.rs](1944_implementation.rs) | Rust 1.75 x64 | implementation | O(n+WH) | AC | 0.031 s | 348 KB | 11291920 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1944_implementation_optimized.cpp](1944_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N log N+WH) | AC | 0.015 s | 116 KB | 11308709 |
| [1944_implementation_optimized.java](1944_implementation_optimized.java) \* | Java 1.8 | implementation | O(N log N+WH) | AC | 0.125 s | 476 KB | 11308715 |
| [1944_implementation_bitmask.java](1944_implementation_bitmask.java) | Java 1.8 | implementation, bitmask | O(N+WH+4H+K) time; fixed grid + O(WH) output | AC | 0.109 s | 440 KB | 11327417 |
| [1944_implementation_optimized.py](1944_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(N log N+WH) | AC | 0.140 s | 332 KB | 11309399 |
| [1944_implementation_sorting.rs](1944_implementation_sorting.rs) | Rust 1.75 x64 | implementation, sorting | O(n log n+WH) time; O(n) space | AC | 0.015 s | 68 KB | 11325552 |
| [1944_implementation_parsing_optimized.py](1944_implementation_parsing_optimized.py) | Python 3.12 x64 | implementation, parsing | O(n+WH) | AC | 0.078 s | 904 KB | 11328765 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
