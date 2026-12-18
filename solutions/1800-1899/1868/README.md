# 1868. Scoring medal predictions for twelve ranked names

[Timus 1868](https://acm.timus.ru/problem.aspx?space=1&num=1868) · difficulty 158 · implementation

Original problem by Denis Dublennykh, from the Open Ural FU Championship, 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Twelve team names are listed in rank order: the first four receive gold, the next four silver, and the final four bronze. Each forecaster supplies consistent name/medal claims, possibly naming teams outside this ranking. A claim scores one exactly when both the complete case-sensitive name and medal match. Pay five dollars to every forecaster attaining the maximum score. Find the total payout, including the case where every score is zero.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

Twelve team names from the first place to the twelfth, then n
(1 ≤ n ≤ 100) and n forecasts. A forecast starts with its number of
guesses kᵢ, followed by kᵢ lines "team : medal" with the medal "gold",
"silver" or "bronze". No forecast gives a team two medals or a medal to
more than four teams. Names are 1 to 30 Latin letters, underscores, dots
and commas. Every name, number and guess is on a line of its own.

## Output

One integer: the total payout in dollars.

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

The own example has scores 3, 3, 0. Two forecasters receive five dollars each, so the total is 10. The last forecast contains wrong medals and an outsider. Punctuation-only names are legal, matching is case-sensitive, and medal categories come from rank rather than alphabetical order. Scores are 0..12, winner count 1..100 and payout 5..500, safely within ordinary integers.

## Optimized solutions

The retained compact programs maintain the best score and winner count online: a better score resets winners to one; an equal score increments it. Initial best=0 also correctly counts zero-score forecasts as ties. The readable score-list programs remain.

Java uses a 1024-byte ASCII refill buffer in place of its readable whole-input StringBuilder and single StringTokenizer. It retains a twelve-entry HashMap, compares full strings and creates short token Strings. C++ stores twelve31-byte name arrays plus current-name31 and medal7 buffers; scanf widths30/6 and strcmp perform a direct twelve-name scan. Both have bounded live algorithmic storage at the fixed name limits.

The retained byte-parsing Python reads and splits the complete input, uses byte dictionary keys and aggregates winners online. Storage is O(I+1), not constant. Its standalone entry flushes stdout and stderr before os._exit(0). C++ has tied recorded time and lower memory than its basic; byte Python is faster but uses more memory, with both Python records below1024KB. Java's refill parser reduces retained input; its actual paired metrics are in the table.

Readable Rust already meets the formal target. Its line-reader adapter now has slower source-matched time and is privately archived with the full corrected comment and its own receipt. It adds no distinct scoring algorithm. All readable versions remain.

## Language notes

Readable Go, Python and Rust already provide qualifying family coverage under the shared [rating criteria](../../RATING_CRITERIA.md), without identical optimized copies. Compact C++ and the selected Java parser supply their respective fast paths; Java's readable Accepted remains as teaching material. Memory is excluded only strictly below1024KB; at or above the boundary both metrics are required.

Retained Python records use CPython3.12, not PyPy. The byte parser keeps the complete split input, O(I+1). Readable Rust keeps its full input and score vector, O(I+n). Compact C++/Java retain only bounded names/map, current guess, online scores and fixed buffers; Java still allocates short temporary strings. Its comment now correctly distinguishes each individual guess from the whole forecast. Every listed metric pair belongs to that row's actual exact-source Accepted.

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
| [1868_implementation_optimized.java](1868_implementation_optimized.java) | Java 1.8 | implementation | O(I+n+K) time; O(1) space | AC | 0.093 s | 944 KB | 11341153 |
| [1868_implementation_parsing_optimized.py](1868_implementation_parsing_optimized.py) | Python 3.12 x64 | implementation, parsing | O(I+n+K) time; O(I+1) space | AC | 0.062 s | 912 KB | 11329012 |

