# 2105. Meetings of two riders going opposite ways

[Timus 2105](https://acm.timus.ru/problem.aspx?space=1&num=2105) · difficulty 206 · math

Original problem by Nikita Sivukhin, from the Ural FU Junior Championship 2016.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Two kids ride around a circular path of length L in opposite directions
with speeds v_A and v_B, starting together, for T seconds; sometimes one
of them stops for a while. A meeting is a moment when they are at the
same point after not being there just before. Count the meetings. The
limits are 1 second and 64 MB.

## Input

The first line contains four integers L,T,v_A,v_B: track length, ride duration, and the two moving speeds. Bounds:1 ≤ L ≤ 10^9,1 ≤ T ≤ 10^6,1 ≤ v_A,v_B ≤ 1000. The second line is integer n,0 ≤ n ≤ 100000. Each of the next n lines is type,start,duration: type 1 is Alice and type 2 Bob,0 ≤ start,duration ≤ T and start+duration ≤ T. Stops are given in nondecreasing start order. For one rider, any two closed stop intervals intersect in at most a point; positive-duration stops may touch but not overlap. Zero-duration stops are allowed, including inside another stop, and the riders may stop simultaneously.

## Output

The number of meetings.

## Checking

Local judging is exact: run_tests.same compares COMPLETE actual and expected strings after rstrip(). Only whole-output trailing whitespace is ignored. Leading whitespace, internal spaces, a plus sign, leading zeroes or extra output remain significant. Output one nonnegative integer, no floating tolerance. A final newline is optional under this local rule. The earlier PyPy validation recorded 13 fixtures; that historical count is not a new execution claim. Every retained source keeps its own exact-source Accepted evidence.

## Examples

### Example 1

Input:

```
8 9 3 1
4
1 1 2
1 3 2
2 4 1
1 9 0
```

Output:

```
2
```

## Solution

Going opposite ways, the two are at the same point exactly when the
distance they have ridden together is a multiple of L. That distance
never decreases and starts at 0, so every multiple kL with k ≥ 1 up to
the final distance is reached once and counts as one meeting, even if
both stand still there for a while; the start itself does not count.
Any two stops of one kid intersect in at most one point, so each kid rides T minus the sum
of their stop durations, and the answer is
⌊(v_A · ride_A + v_B · ride_B) / L⌋, using 64-bit integers (arbitrary precision in Python).

In the own example Alice rests 4 seconds and rides 5; Bob rests 1 and rides 8. Their combined travel is 3*5+1*8=23 on a track of 8, giving two meetings. They occur at 21/4 and 29/4 seconds. The two Alice stops touch; the zero-duration stop atT=9 changes nothing.

Let n be the number of stops, I input text bytes and W the longest input line. All files process the header even for n=0: O(I+n+1) time, O(n+1) for bounded canonical fields. There is no separate undefined K. Numeric working state is O(1). Simple Python reads/splits the entire input and materializes 3*n remaining integers, O(I+n) space. Simple Rust retains the complete String, O(I) space, and parses lazily. C++/simple Go/Java and optimized Go/Rust stream with bounded buffers, O(1) space for canonical tokens. Optimized Python uses readline per stop and O(W) temporary text/list storage, constant for bounded canonical lines. A canonical header is at most 29 bytes LF and a stop line at most 16; a conservative full-input bound is 1600036 bytes LF or 1700038 CRLF, not a claim that every longest line can coexist under nonoverlap. Every rider rests at mostT, combined distance lies in[0,2000000000], and the answer in the same range. Signed 64-bit products/sums are safe; Java StreamTokenizer converts bounded input integers≤10^9 exactly from double before long arithmetic. Python exact integer arithmetic is bounded here. Maximum output is 10 digits plus optional newline.

## Optimized solutions

`2105_math_optimized.go`. Keep the opposite-direction total-distance formula. Stream each participant/start/duration triple and accumulate two resting totals; start times are unnecessary under the promised nonoverlapping intervals. O(n) time and constant auxiliary storage. Use bounded 256-byte input and 64-byte output buffers with Go 1.14 syscall.Read/Write, retrying EINTR and partial writes and handling zero-byte EOF. This removes fmt/bufio/os.File initialization overhead. Linux tests and Windows cross-builds establish functional/build checks; the paired memory figures below come from our own exact Windows judge Accepted. Preserve the readable teaching source.

Compared with `2105_math.go`: time 0.015 s → 0.031 s; memory 1084 KB → 284 KB.

`2105_math_optimized.rs`. Keep the same opposite-direction total-distance formula and two accumulated resting durations. Stream each kid/start/duration triple directly, discarding start as before because the promised intervals do not overlap and only total rest matters. Remove retained input text and Rust formatting, without changing meeting-time arithmetic. O(n) time, O(1) auxiliary storage, with the original readable formula source retained.

Compared with `2105_math.rs`: time 0.015 s → 0.031 s; memory 196 KB → 60 KB.

Relative distance is monotone: add (speedA+speedB)*T, then subtract speed*duration for every stop of that rider. Nonoverlapping stops make these subtractions exact regardless of their start times. Each new multiple of track length creates one meeting; a stationary interval at an already reached multiple does not create more. Therefore the quotient of total relative distance by track length is the answer. The compact implementations keep only the running total and discard stop records after reading. Python uses the existing text streams and exact integer arithmetic. Preserve all five readable versions.

- `2105_math_optimized.py`: 0.125 s / 264 KB; base `2105_math.py`: 0.062 s / 440 KB; relative change: time +101.6%, memory -40.0%.

## Language notes

Shared [rating criteria](../../RATING_CRITERIA.md): ordinary top 10 OR top 15%, ties share a rank and the percent cutoff rounds up. With 1–10 EXACT-compiler rivals, reference 1/2/3 plus 15% and at least one timer tick REPLACES ranks. Our memory<1024 KB waives memory; otherwise both metrics must pass. Exclude our author and foreign times below 0.015 s BEFORE cohort selection; floor only our own faster times. No separate first-place goal,30%-improvement alternative or submission-ID/date cutoff. Historical paired metrics and teaching files are retained, including optimized variants whose recorded time is higher.

Current cached coverage: C++ time 1/63 qualifies with 136 KB, memory waived. Java time 6/38 qualifies with 388 KB, memory waived. Simple CPython time 1/135 qualifies with 440 KB; optimized PyPy time 125/135 with 264 KB FAILS time, so its existing star stays. Both Python interpreter cohorts have more than 10 exact-version rivals and use ordinary current-family ranks. Go has ZERO exact 1.14/current rivals but ONE older Go 1.3 rival: explicit all-version fallback, ordinary ranks rather than a sparse override. Base time 1/2 and memory 2/2 pass BOTH top 10 with 1084 KB; optimized time 2/2 passes TIME ONLY with 284 KB. Rust has ZERO eligible rivals even after fallback: numerical rank is UNKNOWN. The unchanged SIMPLE Rust candidate has individual algorithm approval against the unchanged Accepted C++ reference; admission is not inferred from a 30% reduction. The distinct optimized Rust file retains its existing unknown-ranking marker; this is not a measured ranking failure.

Go fast uses actual syscall.Read/Write with 256-byte input,64-byte output and 20-byte digit scratch. Rust fast calls getchar/putchar through the C ABI, with 20-byte digit scratch; returning from main permits normal C output flushing. Its valid-stdout path is tested; no recovery from arbitrary I/O errors is claimed. Go retries EINTR and advances after partial writes by inspection; no error injection is claimed. Both discard start times but still read every triple. Python fast reads the documented four-field first line, n on the next line and n triples, writes without requiring a final newline. Earlier Linux/Windows checks are historical, while current local checks use the pinned toolchains. Input/Checking changes require renewing the source-bound Rust review; source bytes and all Accepted pairs stay unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2105_math.cpp](2105_math.cpp) | G++ 13.2 x64 | math | O(I+n+1) time; O(1) space | AC | 0.015 s | 136 KB | 11294747 |
| [2105_math.go](2105_math.go) | Go 1.14 x64 | math | O(I+n+1) time; O(1) space | AC | 0.015 s | 1084 KB | 11294750 |
| [2105_math.java](2105_math.java) | Java 1.8 | math | O(I+n+1) time; O(1) space | AC | 0.093 s | 388 KB | 11309241 |
| [2105_math.py](2105_math.py) | Python 3.12 x64 | math | O(I+n+1) time; O(I+n) space | AC | 0.062 s | 440 KB | 11294751 |
| [2105_math.rs](2105_math.rs) | Rust 1.75 x64 | math | O(I+n+1) time; O(I) space | AC | 0.015 s | 196 KB | 11309404 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2105_math_optimized.py](2105_math_optimized.py) \* | PyPy 3.10 x64 | math | O(I+n+1) time; O(W) space | AC | 0.125 s | 264 KB | 11309678 |
| [2105_math_optimized.rs](2105_math_optimized.rs) \* | Rust 1.75 x64 | math | O(I+n+1) time; O(1) space | AC | 0.031 s | 60 KB | 11325618 |
| [2105_math_optimized.go](2105_math_optimized.go) | Go 1.14 x64 | math | O(I+n+1) time; O(1) space | AC | 0.031 s | 284 KB | 11325659 |

\* PyPy fails the measured time target. Optimized Rust has no eligible rivals and its numerical rank is unknown; that existing marker is retained. Separate qualitative approval covers the simple Rust source, not a measured first place.
