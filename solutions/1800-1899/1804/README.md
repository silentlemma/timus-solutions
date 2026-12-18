# 1804. The Machinegunners in a Playoff

[Timus 1804](https://acm.timus.ru/problem.aspx?space=1&num=1804) · difficulty 411 · implementation

Original problem by Alex Samsonov, from the NEERC 2010 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Two teams play a home game and an away game. More goals in total wins;
on equal totals, more goals scored at the other team's stadium wins;
if that is equal too, a coin decides. No team scores more than 30 in a
game. Given the first game, find the fewest goals the Machinegunners
must score in the second game to have any chance to advance, and the
most goals they can score that still leaves the opponents a chance.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

t (1 ≤ t ≤ 200), then t lines of the form "The Machinegunners played
where game, scored x goals, and conceded y goals.", where is home or
away, 0 ≤ x, y ≤ 30.

## Output

For each line, the two numbers.

## Checking

The local runner compares whitespace-separated tokens literally. It expects exactly two answer tokens for each input game, in input order, without a case-count header. Line wrapping and whitespace may differ; signs or leading zeroes are not numerically normalized. A full tie on total and away goals allows BOTH outcomes because a coin decides.

## Examples

### Example 1

Input:

```
2
The Machinegunners played away game, scored 4 goals, and conceded 7 goals.
The Machinegunners played home game, scored 4 goals, and conceded 7 goals.
```

Output:

```
3 30
4 30
```

## Solution

The five teaching versions enumerate every second-game score (g,o) in0..30. Compare totals x+g and y+o first. Only if equal, compare away goals: g versus y if the first leg was home, otherwise x versus o. Winning either comparison admits only our advancement; losing admits only our elimination; a full tie admits both. Thus the smallest g with any advancing outcome and largest g with any eliminating outcome are exactly the requested answers. The code uses equivalent lexicographic pairs, with equality in both comparisons.

The own example holds the first score4:7 fixed and changes venue. After an away first leg, scoring3 against0 gives aggregate7:7 and our four away goals beat zero, so the minimum is3. After a home first leg, the same aggregate loses on away goals3:7, requiring4 instead. In both cases scoring30 can still lose against30 because the first-leg deficit remains. Answers are3 30 and4 30.

For a general cap G the brute-force arithmetic costs O(t(G+1)²), with O(1) working state per case. G=30 is fixed, giving the O(t) rows. Input scanning adds O(I) for I bytes; every legal fixed sentence is at most77 bytes including newline, so full input is at most15404 bytes at t=200. Existence of both bounds follows by considering our30 versus opposing0 for advancement and our0 versus opposing30 for possible elimination; equality still allows the coin. No -1 sentinel survives to output, all bounds lie in0..30 and totals in0..60.

Space depends on I/O. Teaching C++/Go process one bounded line and stream answers, O(1) relative to t. Both Java versions accumulate O(t) StringBuilder output while reading one line at a time. Teaching Python retains whole input/line strings plus O(t) output: O(I+t); compact Python reads per line but still holds O(t) output strings and their join. Teaching Rust retains input String and output String, O(I+t). Compact C++ has a256-byte line buffer; compact Go/Rust use fixed256-byte input and2048-byte output arrays, with constant arithmetic state. Each answer is at most six bytes, so200 answers occupy at most1200<2048; this includes both separators. Fixed arrays do not grow with input.

Independent tests use closed-form threshold conditions and cross-check them against a separate staged total/away/coin decision for ALL1922 first-leg states and ALL961 possible second games per state. Ten legal input batches cover the full first-leg domain on every stored standalone program, with a maximal-output/EOF case as well.

## Optimized solutions

For fixed g, increasing the opponent's goals o cannot improve our outcome: aggregate gets worse first, and at an aggregate tie away goals cannot rescue it. Therefore some advancing o exists exactly when o=0 works; some eliminating o exists exactly when o=30 works. Each compact source scans our31 goal counts and makes two comparisons,62 per case, instead of31×31 score pairs. Coin equality remains included. Time is O(t(G+1)) for a variable cap and O(t) at G=30; working arithmetic remains constant.

C++ compact uses fgets/sscanf on a256-byte line and the fixed sentence pattern. Java/Python compact read each sentence, using fixed word positions3,6,10 for venue/scored/conceded; the base parsers instead collect the numeric words. Both input venues have four letters. Go compact tokenizes fixed words/numbers through native standard handles and a256-byte refill array; Rust compact uses bounded CRT/POSIX read/write and a C entry point. Both output buffers hold the full answer safely; partial writes are completed by their loops. Their code and substantive comments remain unchanged.

Correct the Rust comparison to its selected current pairs: teaching #11328308 is0.031s/268KB and compact #11314666 is0.031s/44KB. Displayed times are EQUAL, not0.015s versus0.031s; the compact uses less memory. Other table pairs remain attached to their own unchanged Accepted bytes. Fewer arithmetic comparisons alone are not a claim of a reproducible judge-time reduction.

## Language notes

Use shared [criteria](../../RATING_CRITERIA.md): top10 OR top15%, time alone below1024KB, prescribed reference/max(relative,one-tick) allowance for1–10 exact-compiler peers; exclude foreign times below0.015s. These are cached observations.

C++ has24 current peers, both time1/25 pass alone below1024KB. Go has no current peer but one same-family Go1.3 fallback: teaching time1/2,memory2/2 and compact1/2,1/2 pass ordinary ranks; the sparse EXACT-compiler override does not apply to that old fallback. Java has17 peers: teaching time10/18 but memory14/18 fails; compact time2/18,memory9/18 pass BOTH.

CPython has NINE exact peers among17current-family entries(8PyPy). Third#11125340,0.078s/936KB gives time cap max(0.08970,0.093)=0.093s. Teaching0.14s/552KB fails time, compact0.078s/420KB passes time alone. Retain teaching files for clarity.

Rust has no eligible foreign entry even after same-language fallback, so its numeric rank remains UNKNOWN. The unchanged compact Rust and compact C++ reference have exact Accepted bindings; an individually recorded review checks algorithm equivalence, all bounded inputs, buffers and output, separately closing qualitative coverage. That is not first place or a measured numerical pass. The existing historical star is retained with an explicit explanation, following the rule against automatically changing markers from unknown ranks or qualitative approvals.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1804_implementation.cpp](1804_implementation.cpp) | G++ 13.2 x64 | implementation | O(t) | AC | 0.015 s | 364 KB | 11328305 |
| [1804_implementation.go](1804_implementation.go) | Go 1.14 x64 | implementation | O(t) | AC | 0.015 s | 1216 KB | 11289992 |
| [1804_implementation.java](1804_implementation.java) | Java 1.8 | implementation | O(t) | AC | 0.14 s | 2548 KB | 11328306 |
| [1804_implementation.py](1804_implementation.py) | Python 3.12 x64 | implementation | O(t) | AC | 0.14 s | 552 KB | 11328307 |
| [1804_implementation.rs](1804_implementation.rs) | Rust 1.75 x64 | implementation | O(t) | AC | 0.031 s | 268 KB | 11328308 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1804_implementation_optimized.cpp](1804_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(t) | AC | 0.015 s | 116 KB | 11314652 |
| [1804_implementation_optimized.go](1804_implementation_optimized.go) | Go 1.14 x64 | implementation | O(t) | AC | 0.015 s | 336 KB | 11314653 |
| [1804_implementation_optimized.java](1804_implementation_optimized.java) | Java 1.8 | implementation | O(t) | AC | 0.093 s | 1088 KB | 11314657 |
| [1804_implementation_optimized.py](1804_implementation_optimized.py) | Python 3.12 x64 | implementation | O(t) | AC | 0.078 s | 420 KB | 11314659 |
| [1804_implementation_optimized.rs](1804_implementation_optimized.rs) \* | Rust 1.75 x64 | implementation | O(t) | AC | 0.031 s | 44 KB | 11314666 |

\* Accepted; retained historical marker: no eligible Rust rivals establish a numerical rank. A separate individual algorithm review closes qualitative coverage.
