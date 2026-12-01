# 1800. Murphy's Law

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

"butter" or "bread".

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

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

The own examples use20cm toast at200cm:10rpm contacts in quarter0 (butter),30rpm in quarter1 (bread). Tests include a long low toast, near-upright neighbours, exact horizontal contact and an odd-quarter interior touch with a positive endpoint. With integer centimetres, first contact is upright exactly when (2h−l)r²=981·15²·n² for a positive odd integer n. At that vertical instant all earlier gaps are positive because the endpoint displacement is at most a; therefore the equality really identifies first contact. Generators reject it exactly; for example19,500,15 is excluded, while heights499 and501 are valid opposite-side neighbours.

Independent tests subdivide each quarter using separate centre-height and endpoint-displacement bounds, without solving f′ or f″. Positive lower bounds eliminate intervals; negative samples establish a touch, and exact rational integer checks handle quarter endpoints, including a valid horizontal equality. Conservative numerical margins are used. This is a targeted independent check, not an exhaustive proof over all1000³ inputs.

## Optimized solutions

All ten sources are preserved byte for byte. The C++ compact source changes only input/output to scanf/puts; its100-step floating computation matches the teaching scan. Compact Rust retains the full scan but uses60 steps for both bisections, C getchar/putchar and a C entry point, without an input String/vector. Positive odd-quarter intervals have endpoint ratio at most two, so60 halvings reach double resolution. Both versions keep the interior-minimum test and absolute-quarter face rule.

Python compact starts at max(0,floor(t₀/q)−1), t₀=sqrt(2max(0,H−a)/g). Earlier contact is impossible because displacement from the centre is at most a. The preceding quarter protects rounding, and contact occurs by the next vertical endpoint at or after t₀, so at most four nearby quarters remain. It retains BOTH curvature and slope bisections at60 steps. The physical stdin bytes are still read whole, O(I), despite constant geometric state; print, stdout.flush and os._exit preserve the complete output before interpreter teardown. It is one source selected on CPython, not duplicated for PyPy.

Java compact has TWO distinct paths. If A=aw²≤g, odd-quarter slope≤(−gπ/2+A)/w<0 and even-quarter slope is negative, so gap decreases everywhere. Square roots estimate the first nonpositive vertical and horizontal endpoint indices, and height evaluations correct them. Select j=min(vertical,horizontal), then k=j−1 as the containing quarter. This chooses the earlier endpoint; it does not choose a quarter before the one containing first contact. This path has constant work apart from bounded index corrections.

If A>g, Java starts near t₀ using the same preceding-quarter safeguard. It computes peakOffset=asin(g/A)/w once; the odd-quarter slope maximum is b−peakOffset. Only the remaining zero-of-slope search uses60 bisections; it does NOT retain the base curvature bisection or full scan from zero. Interior minima and quarter endpoints remain necessary. Input refills64 bytes; the answer is fully written and flushed before Runtime.halt(0). Go compact instead keeps scanning from quarter0, computes the same analytic peak offset once and retains100 slope bisections. Its256-byte refilling reader and token-specific conversion avoid fmt overhead; all three tokens have at most four digits.

Keep measured pairs separate. Current Java #11327885 is0.093s/512KB versus teaching #11304238 at0.109s/1576KB; earlier optimized #11307242 at0.125s/376KB is a different historical pair. Current CPython #11327037 is0.078s/1008KB versus teaching #11289938 at0.093s/592KB: about16.13% less displayed time but70.27% MORE memory, so the blanket30% gain claim is false. Earlier PyPy #11325886 at0.125s/412KB is a separate interpreter/run and must not supply the CPython row's memory. C++ compact #11307243 is0.015s/100KB versus base0.015s/372KB, Rust #11325533 is0.031s/60KB versus0.046s/236KB, Go #11329344 is0.015s/836KB versus0.031s/1084KB. These are observations, not a separate improvement admission rule or proof that one timer tick is repeatable. No source or Accepted measurement changes are made.

## Language notes

Apply shared [criteria](../../RATING_CRITERIA.md): top10 OR top15% for every family, time alone below1024KB;1–10 exact-compiler peers use the prescribed reference and max(relative,one-tick) time allowance. Foreign times below0.015s are excluded, not rounded up into the rival cohort. There is no separate first-place or30% improvement criterion. The following are cached comparisons.

C++ has49 current peers; both versions time1/50 pass. Go has ONE exact peer #9074586,0.015s/1020KB: cap0.031s/1173.00KB admits base0.031s/1084KB in BOTH metrics, while compact0.015s/836KB compares time alone and passes. Java has31 peers: base time11/32 and memory21/32 fail, compact time5/32 passes alone at512KB.

Python has254 current-family peers (239CPython,15PyPy), ordinary ranks apply: teaching time96/255 fails, selected CPython compact time2/255 passes. Its memory1008KB is below1024KB, so memory rank252/255 is ignored; it has no outstanding star or separate first-place target. Rust has no current peer but ONE Rust1.58 fallback; both time2/2 pass ordinary top10 alone below1024KB, not a qualitative/improvement-only admission or sparse exact comparison. All compact rows remain unstarred, consistent with the current policy. Simple versions and their own Accepted pairs remain intact.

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
| [1800_math_optimized.java](1800_math_optimized.java) | Java 1.8 | math | O(Q·60) fallback; O(1) state | AC | 0.093 s | 512 KB | 11327885 |
| [1800_math_optimized.rs](1800_math_optimized.rs) | Rust 1.75 x64 | math | O(Q·60) time; O(1) space | AC | 0.031 s | 60 KB | 11325533 |
| [1800_math_optimized.py](1800_math_optimized.py) | Python 3.12 x64 | math | O(Q·60) time; O(1) auxiliary state | AC | 0.078 s | 1008 KB | 11327037 |
| [1800_math_parsing_optimized.go](1800_math_parsing_optimized.go) | Go 1.14 x64 | math, parsing | O(omega) | AC | 0.015 s | 836 KB | 11329344 |
