# 1800. First contact of a falling rotating segment

[Timus 1800](https://acm.timus.ru/problem.aspx?space=1&num=1800) · difficulty 169 · math

Original problem by Alex Samsonov, from the NEERC 2010 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A toast, a thin segment of length l, is dropped butter side down from
height h, held level. It falls freely (g = 9.81 m/s²) and spins about
its centre at ω revolutions per minute in a vertical plane. Which side
touches the floor first? It is guaranteed not to touch while standing
upright.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

l and h in centimetres and ω in revolutions per minute, whole numbers
from 1 to 1000.

## Output

Print butter if the initially lower buttered face touches first, otherwise bread.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

The helper [tests/test_endpoint_face.py](tests/test_endpoint_face.py) compares vertical-event parity with an independent continuous first-contact scan using ternary search of the concave slope. It also checks the interior-touch case whose representative quarter is later but has the same face.

## Examples

### Example 1

Input:

```
20 200 10
```

Output:

```
butter
```

### Example 2

Input:

```
20 200 30
```

Output:

```
bread
```

## Solution

Use H=h/100 metres, half-length a=l/200 and angular speed w=2πr/60, where r is the input rpm. The centre falls to H−gt²/2, so the lowest endpoint has gap f(t)=H−gt²/2−a|sin(wt)|. It is positive initially. First contact is the first time it becomes nonpositive; the butter faces down when the contact quarter k has k mod4 equal to0 or3, otherwise bread faces down. A horizontal boundary has the same side in both neighbouring quarters; upright first contact is excluded.

Let q=π/(2w)=15/r. Scan intervals [kq,(k+1)q]. In even quarters |sin| increases, making f strictly decreasing, so the endpoint decides whether contact occurs. In an odd quarter, use θ=wt−floor(k/2)π in[π/2,π]. Then f′=−gt−aw cosθ, f″=−g+aw²sinθ, f‴=aw³cosθ≤0. Thus f′ is concave, begins negative, and has at most one interior maximum. The teaching sources bisect f″100 times to locate that maximum. If its slope is positive, another100 bisections locate the first zero of f′, the local minimum of f. Compare that minimum and the quarter endpoint with zero; checking only the endpoint can miss an interior touch. Earlier quarters have been ruled out, so the first passing quarter gives the correct face.

The centre itself reaches the floor by sqrt(20/9.81)<1.428 seconds. At r≤1000 this requires at most96 quarters. Full scans take O(Q·100) arithmetic work, Q≤96, written O(r) in the tables because the iteration count is fixed; their geometric state is O(1). Python and base Rust also retain the physical input, O(I) storage/time for I input bytes, although only three bounded numbers are used. The C++ sources and compact Java/Go/Rust use bounded stream/refill buffers; teaching Java still uses Scanner, whose internal buffering is separate from the constant geometric state. Floating point precision is retained, not replaced by a centre-only fall estimate.

The own examples use20cm toast at200cm:10rpm contacts in quarter 0 (butter),30rpm in quarter1 (bread). Tests include a long low toast, near-upright neighbours, exact horizontal contact and an odd-quarter interior touch with a positive endpoint. With integer centimetres, first contact is upright exactly when (2h−l)r²=981·15²·n² for a positive odd integer n. At that vertical instant all earlier gaps are positive because the endpoint displacement is at most a; therefore the equality really identifies first contact. Generators reject it exactly; for example19,500,15 is excluded, while heights499 and501 are valid opposite-side neighbours.

For an independent numerical check, one can subdivide each quarter using separate centre-height and endpoint-displacement bounds, without solving f′ or f″. Positive lower bounds eliminate intervals; negative samples establish a touch, and exact rational integer checks handle quarter endpoints, including a valid horizontal equality. Such a checker requires conservative numerical margins and would remain targeted verification rather than an exhaustive proof over all permitted triples.

## Optimized solutions

All ten sources are preserved byte for byte. The C++ compact source changes only input/output to scanf/puts; its100-step floating computation matches the teaching scan. Compact Rust retains the full scan but uses60 steps for both bisections, C getchar/putchar and a C entry point, without an input String/vector. Positive odd-quarter intervals have endpoint ratio at most two, so60 halvings reach double resolution. Both versions keep the interior-minimum test and absolute-quarter face rule.

Python compact starts at max(0,floor(t₀/q)−1), t₀=sqrt(2max(0,H−a)/g). Earlier contact is impossible because displacement from the centre is at most a. The preceding quarter protects rounding, and contact occurs by the next vertical endpoint at or after t₀, so at most four nearby quarters remain. It retains BOTH curvature and slope bisections at60 steps. The physical stdin bytes are still read whole, O(I), despite constant geometric state; print, stdout.flush and os._exit preserve the complete output before interpreter teardown. It is one source selected on CPython, not duplicated for PyPy.

Compact Java determines the face without locating the first contact time. Consider the mathematical freefall/rotation curve continued after contact. At contact the centre height is at most the half-length a, so every later vertical position has negative lower-end height. The vertical heights strictly decrease. Let j=2k+1 be the first vertical endpoint with nonpositive height. Its preceding vertical endpoint, if any, is positive and therefore precedes contact; contact has occurred by endpoint j. The face is constant between consecutive verticals, even if an interior touch precedes the representative quarter. For j=1 contact is in the initial butter-down quarter; later half-turn intervals alternate. Thus the answer is butter exactly when k is even. The statement excludes vertical first contact.

At endpoint j the time is 15j/r seconds. Multiplying its lower-end height by positive 200r² gives the exact test (2h−l)r²−220725(2k+1)²≤0, where 220725=981·15² accounts for gravity 9.81 and centimetres. The first qualifying k is in 0..48 because (2h−l)r²≤2·1000³ and 220725·97² exceeds that bound. Monotone integer binary search needs at most six comparisons. Products are evaluated in signed 64-bit arithmetic; no floating point or trigonometry is used. With I physical input bytes, time is O(I+log49) and retained space O(1); input refills 64 bytes and the complete answer is flushed before normal return from main. Compact Go still scans from quarter 0 with an analytic slope-peak offset and 100 slope bisections; its256-byte reader avoids fmt and handles three tokens of at most four digits. Endpoint 97 is a witness on the continued trajectory; it does not assert that physical first contact needs more than 96 quarters.

C++ has equal displayed time and lower recorded memory than its readable base. Java, Go and Rust improve both paired metrics. Compact CPython has lower recorded time but higher memory than its readable counterpart; both Python records are strictly below the memory-exemption boundary. These paired observations do not prove that a timer tick is repeatable. All source-matched compiler and receipt values are confined to the tables.

## Language notes

All five families have source-matched qualifying compact implementations under the shared [rating criteria](../../RATING_CRITERIA.md). Memory is excluded only strictly below 1024 KB; otherwise both metrics apply. Readable Java/Python remain useful teaching versions even when they miss the fast target. Current compiler and receipt pairs are listed in the tables, without borrowing memory from a different historical run or interpreter.

The selected Python records use CPython, not PyPy. The bounded integer domain, exclusion of upright first contact and horizontal-boundary convention are part of the proof above. The full compiler-version suites exercise all stored and generated fixtures, including an odd-quarter interior touch missed by checking only endpoints. No pregenerated answer sequence is embedded.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1800_math.cpp](1800_math.cpp) | G++ 13.2 x64 | math | O(omega) | AC | 0.015 s | 372 KB | 11304236 |
| [1800_math.go](1800_math.go) | Go 1.14 x64 | math | O(omega) | AC | 0.031 s | 1084 KB | 11289935 |
| [1800_math.java](1800_math.java) | Java 1.8 | math | O(omega) | AC | 0.109 s | 1576 KB | 11304238 |
| [1800_math.py](1800_math.py) | Python 3.12 x64 | math | O(omega) | AC | 0.093 s | 592 KB | 11289938 |
| [1800_math.rs](1800_math.rs) | Rust 1.75 x64 | math | O(omega) | AC | 0.046 s | 236 KB | 11304241 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1800_math_optimized.cpp](1800_math_optimized.cpp) | G++ 13.2 x64 | math | O(omega) | AC | 0.015 s | 100 KB | 11307243 |
| [1800_math_optimized.java](1800_math_optimized.java) | Java 1.8 | math | O(I+log49) time; O(1) space | AC | 0.093 s | 336 KB | 11341254 |
| [1800_math_optimized.rs](1800_math_optimized.rs) | Rust 1.75 x64 | math | O(Q·60) time; O(1) space | AC | 0.031 s | 60 KB | 11325533 |
| [1800_math_optimized.py](1800_math_optimized.py) | Python 3.12 x64 | math | O(Q·60) time; O(1) auxiliary state | AC | 0.078 s | 1008 KB | 11327037 |
| [1800_math_parsing_optimized.go](1800_math_parsing_optimized.go) | Go 1.14 x64 | math, parsing | O(omega) | AC | 0.015 s | 836 KB | 11329344 |
