# 1868. Prediction Contest

[Timus 1868](https://acm.timus.ru/problem.aspx?space=1&num=1868) · difficulty 158 · implementation

Original problem by Denis Dublennykh, from the Open Ural FU Championship, 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

At the world finals the first four teams win gold medals, the next four
silver and the next four bronze. Several veterans made forecasts of the
form "team X wins a medal of kind Y", and Vadik pays five dollars to
each veteran with the most right guesses. Given the twelve medallists
in order of their places and all the forecasts, how much does Vadik
pay?

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

Twelve team names from the first place to the twelfth, then n
(1 ≤ n ≤ 100) and n forecasts. A forecast starts with its number of
guesses kᵢ, followed by kᵢ lines "team : medal" with the medal "gold",
"silver" or "bronze". No forecast gives a team two medals or a medal to
more than four teams. Names are 1 to 30 Latin letters, underscores, dots
and commas. Every name, number and guess is on a line of its own.

## Output

The amount Vadik pays, in dollars.

## Checking

Repository tests compare exactly one integer answer token. Surrounding whitespace may vary; a different integer, decimal notation, extra tokens or missing output fails. No floating tolerance or custom checker is used.

## Examples

### Example 1

Input:

```
North_A
North_B
North_C
North_D
East_A
East_B
East_C
East_D
West_A
West_B
West_C
West_D
3
3
North_A : gold
East_A : silver
West_A : bronze
4
North_B : gold
East_C : silver
West_D : bronze
Other : gold
3
North_C : silver
East_B : gold
Other : bronze
```

Output:

```
10
```

## Solution

Map places 1–4 to gold, 5–8 to silver and 9–12 to bronze. A guess counts only if BOTH its full case-sensitive team name and medal match a real medallist. Unknown teams and wrong medal kinds contribute zero. Score each forecast, then pay 5 dollars to every forecast with the maximum score. Even if all scores are zero, all n forecasters win.

Let k_i be forecast i's number of guesses, k=max(k_i), K=sum(k_i), and I the input byte count. Consistency permits at most four guesses per medal and at most one medal per team, so 0≤k_i≤12. There are n forecast headers even when K=0. All versions take O(I+n+K) time: the medallist collection has only twelve entries and names have length at most 30, so ordered-map lookup, bounded hash collision scans and direct twelve-name comparison all have a constant bound here. Saying only O(nk) misses the all-empty case and leaves k undefined.

Simple C++/Go stream tokens but retain n scores: O(n) auxiliary space plus the twelve short names. Simple Java joins all input lines in a StringBuilder, converts the entire text and creates ONE StringTokenizer; it does not create one tokenizer per line. Simple Python splits the whole input; simple Rust keeps one complete String. These three retain O(n+I) peak storage including scores and input/tokens.

For compact C++ and Java, the live algorithmic storage is O(1) under the fixed twelve-name/30-character limits: current guess, best score and winner count, plus fixed buffers/map. Line-reading compact Python/Rust retain twelve names and one current/reused line, O(B+1) storage for maximum line length B; canonical guess lines have at most 40 bytes including newline. The byte-parsing Python alternative still reads and splits ALL input, so its one-pass score aggregation uses O(I+1) total storage, not constant input memory. All compact variants retain no n-element score list.

The existing own example has scores 3, 3, 0, not three equal scores. The first two forecasts win and Vadik pays 10 dollars; the third names wrong medal kinds and an outsider. Names may contain only punctuation, case matters, and medals come from position rather than alphabetical order. Scores are 0..12, winner count 1..100 and payout 5..500, safely within ordinary integers.

## Optimized solutions

Compact Java uses a 1024-byte ASCII refill buffer and direct token conversion instead of the simple version's WHOLE-input StringBuilder and SINGLE StringTokenizer. It retains the twelve-entry HashMap, compares complete strings and updates best/winners online. It still creates individual short token Strings; this is not allocation-free parsing. A better score resets winners to 1, an equal score increments it. This invariant is also used by the other compact ports; the versions starting best=0 correctly count empty forecasts as zero-score ties.

Compact C++ keeps twelve 31-byte char arrays and 31/7-byte guess/medal buffers, with scanf widths 30/6 and strcmp. It scans up to twelve names per guess instead of an ordered string map. Compact Rust reads lines into a reused String, owns twelve team names in a Vec and uses .any() for a direct scan; it is not a fixed stack array. Compact text Python uses readline() and a twelve-entry dictionary. Both avoid whole-input token lists and an n-element score collection. The byte-parsing Python alternative uses byte keys and online scoring but retains the whole split input. Its standalone entry flushes stdout and stderr before os._exit(0); this changes shutdown, not matching or asymptotic work.

Historical pairs: C++ 0.015 s/440 KB → 0.015 s/108 KB; Rust 0.015 s/536 KB → 0.015 s/212 KB; Java 0.093 s/1196 KB → 0.078 s/956 KB. The older line-reading CPython is 0.093 s/400 KB versus base 0.078 s/692 KB: smaller but slower. The distinct byte-parsing CPython is 0.062 s/912 KB: faster in this recorded pair but larger. No universal runtime benefit or separate 30% admission rule is inferred. All simple and distinct compact files remain, every source byte and Accepted metric pair is unchanged.

## Language notes

Use the common [rating criteria](../../RATING_CRITERIA.md): top ten OR top 15%, time alone below 1024 KB. At 1–10 eligible rivals on the exact compiler, the prescribed first/second/third rival with 15% and at least one displayed time tick replaces rank checks. Foreign times below 0.015 s are excluded before cohort selection; historical compiler fallback is explicit. No top 30%, separate first-place or 30% base-improvement rule applies.

Saved C++ current cohort has 74 rivals: both time 1/75 at 440/108 KB pass by time. Go has one exact rival 9217640 at 0.062 s/1300 KB, giving caps 0.078 s/1495 KB; the unchanged base 0.015 s/1220 KB passes BOTH, so no duplicate optimized file is needed. Java has 56 current rivals: simple time 6/57 but memory 23/57 at 1196 KB fails, compact time 2/57 at 956 KB passes by time.

CPython has eight exact rivals. Third 11125178 at 0.062 s/832 KB gives max(0.07130, 0.078)=0.078 s. Base 0.078 s/692 KB and byte-parsing 0.062 s/912 KB pass time; line-reading 0.093 s/400 KB fails and keeps its asterisk. Its ordinary family rank 7/22 alone does not override the exact-compiler small-cohort rule. All three Accepted records use CPython 3.12, not PyPy.

Rust has no current foreign result but two historical rivals, Rust 1.25 and 1.58 x64; both ordinary fallback time ranks 1/3 at 536/212 KB pass. Low memory is ignored for rating, not claimed as zero. Cohort fetch dates differ and old compiler comparisons are disclosed. The older measured percentage reductions describe historical same-run pairs; they do not replace current eligibility or imply that every compact version passes.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1868_implementation.cpp](1868_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+n+K) time; O(n) space | AC | 0.015 s | 440 KB | 11304080 |
| [1868_implementation.go](1868_implementation.go) | Go 1.14 x64 | implementation | O(I+n+K) time; O(n) space | AC | 0.015 s | 1220 KB | 11290927 |
| [1868_implementation.java](1868_implementation.java) | Java 1.8 | implementation | O(I+n+K) time; O(n+I) space | AC | 0.093 s | 1196 KB | 11290930 |
| [1868_implementation.py](1868_implementation.py) | Python 3.12 x64 | implementation | O(I+n+K) time; O(n+I) space | AC | 0.078 s | 692 KB | 11290928 |
| [1868_implementation.rs](1868_implementation.rs) | Rust 1.75 x64 | implementation | O(I+n+K) time; O(n+I) space | AC | 0.015 s | 536 KB | 11290931 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1868_implementation_optimized.cpp](1868_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+n+K) time; O(1) space | AC | 0.015 s | 108 KB | 11305924 |
| [1868_implementation_optimized.py](1868_implementation_optimized.py) \* | Python 3.12 x64 | implementation | O(I+n+K) time; O(B+1) space | AC | 0.093 s | 400 KB | 11305927 |
| [1868_implementation_optimized.rs](1868_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I+n+K) time; O(B+1) space | AC | 0.015 s | 212 KB | 11305928 |
| [1868_implementation_optimized.java](1868_implementation_optimized.java) | Java 1.8 | implementation | O(I+n+K) time; O(1) space | AC | 0.078 s | 956 KB | 11326969 |
| [1868_implementation_parsing_optimized.py](1868_implementation_parsing_optimized.py) | Python 3.12 x64 | implementation, parsing | O(I+n+K) time; O(n+I) space | AC | 0.062 s | 912 KB | 11329012 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
