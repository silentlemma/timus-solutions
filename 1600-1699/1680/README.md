# 1680. The First Nonqualifying

[Timus 1680](https://acm.timus.ru/problem.aspx?space=1&num=1680) · difficulty 224 · strings

Original problem by Dmitry Ivankov, prepared by Alexander Ipatov, from the Tenth Ural State University Open Personal Contest, February 28, 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A semifinal sends q teams to the finals, at most one per university:
every team that finished below another team of its own university is
struck out of the standings. Print the team that ends up in place
q + 1 after the strike-outs.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The year, n (n ≤ 201) and q (3 ≤ q ≤ 12), then the n teams in the
order of their places. A team is written as the university name, a
space, '#' and its number from 1 to 8; a university with a single team
may be written without the number. Names consist of Latin letters,
spaces, '.', '-' and '&', at most 36 characters, and two universities
never differ only in letter case. The answer exists.

The year is an integer from 1996 to 2008 inclusive; it does not affect the selection rule. Each of the n team records occupies its own line. The answer-exists guarantee implies at least q+1 distinct universities.

## Output

The name of that team, as written in the standings.

## Checking

The repository uses `judging: exact`, implemented as `output.rstrip() == expected.rstrip()`. It removes all whitespace at the end of the complete output, so a final newline, trailing spaces/tabs and extra final blank lines are insignificant. All remaining characters must match: leading whitespace, internal spaces (including doubled spaces), internal line breaks, letter case, punctuation and the team number are significant. It does not split output into words or normalize the university spelling. The example uses our own standings; the former published sample remains as test 09.

## Examples

### Example 1

Input:

```
2008 8 3
North Inst. #8
North  Inst. #1
NORTH INST. #2
Arts&Tech #4
north  inst. #7
Harbor-State #8
Harbor-State #1
Unused U
```

Output:

```
Harbor-State #8
```

## Solution

Walk down the standings, keeping the set of universities that already
have a team in the list. The university of a team is the text before
its last '#', with the trailing space dropped, or the whole line when
there is no '#'. Since two universities never differ only in case,
names are compared in lower case. A team of an already present
university is skipped; otherwise, if the set already holds q
universities, this team is the answer, and if not, its university joins
the set. `O(n · L)` for names of length L.

Auxiliary storage: every variant retains at most q normalized university keys before finding the answer, O(qL) characters plus container overhead, and O(L) for the current team/key. The teaching C++, Go and Java sources read records incrementally; C++ uses an ordered std::set, while Go/Java use hash containers. Teaching Python and Rust additionally retain the complete input text (I characters); Python also creates a list of line strings and a slice of its first n record references. Their total storage is O(I+qL+L), versus O(qL+L) plus I/O buffers for the streaming variants. Lowercasing may allocate another temporary O(L) string. Answer-exists permits stopping at the first unseen university after the q saved keys.

The C++ set has O(nL log(q+1)) worst-case comparison work; hash variants have expected O(nL) processing, with the usual hash-collision qualification. Since q≤12 is fixed by the input, the O(nL) table bounds use that small fixed limit. The linear-scan alternatives have O(nqL) worst-case work and do not require hashing.

Pitfalls:

- the same university can appear in different letter cases ("Ural SU"
  and "URAL SU", test 02), so compare names without case;
- compare whole names: "Ural SU" and "Ural SU State" are different
  universities (test 03);
- print the team exactly as given, number included.

The answers match an independent accepted implementation.

## Optimized solutions

`1680_strings_optimized.rs`. Read one team line at a time and keep only the first q distinct normalized university names. With q≤12, a short vector membership scan replaces HashSet allocation and hashing; preserve ASCII case folding, trailing-space removal before #, and the original answer line. For maximum line length L, O(nqL) worst-case time and O(qL+L) storage. The simpler hash-set version remains available.

Compared with `1680_strings.rs`: time 0.015 s → 0.015 s; memory 432 KB → 72 KB.

Implementation details: C++ `1680_strings_optimized.cpp` always allocates seen[12][37], a 64-byte team-line buffer and a 37-byte current-key buffer, plus scalar/stdio state. A 36-character university plus " #8", CRLF and terminator fits in 64 bytes. It scans at most q saved strings. Rust `1680_strings_optimized.rs` uses C getchar/putchar through explicit FFI and a C main entry, not Rust BufRead; it stores a short vector of byte-vector keys, reads one team at a time, folds ASCII case and removes whitespace before #. Its SAFETY comments remain. Python `1680_strings_optimized.py` uses input() and a set of lowercased text keys, preserving Unicode-capable text operations without retaining all lines. The specified names use Latin letters and punctuation; no fixed Unicode-to-byte substitution was introduced.

The paired measurements below remain unchanged. CPython and PyPy use different interpreters, so the 0.078 s versus 0.125 s observations do not establish a controlled algorithm speed comparison.

- `1680_strings_optimized.cpp`: 0.001 s / 100 KB; base `1680_strings.cpp`: 0.001 s / 400 KB; relative change: time -0.0%, memory -75.0%.
- `1680_strings_optimized.py`: 0.125 s / 244 KB; base `1680_strings.py`: 0.078 s / 364 KB; relative change: time +60.3%, memory -33.0%.

## Language notes

Current coverage uses the shared [rating criteria](../../RATING_CRITERIA.md), not separate first-place or 30% improvement admission. Strictly below 1024 KB compare time only; otherwise compare both metrics. Rival times below 0.015 s are excluded before cohort selection, while our raw 0.001 s C++ Accepted values remain in the table and are floored to 0.015 s for comparison. The old snapshot below is historical and does not identify current covering files.

Current covering sources: the teaching C++, Go, Java, CPython and Rust files; the distinct C++/Rust alternatives also qualify. No duplicate files are required when a teaching source meets the goal. CPython #11308839 at 0.078 s / 364 KB has seven exact-version rivals and selects third #11125661 at 0.078 s / 712 KB, time limit 0.093 s: it passes. The preserved PyPy alternative #11309387 at 0.125 s / 244 KB has ten exact-version rivals, third #10895047 at 0.093 s / 3164 KB, time limit 0.109 s: it fails and keeps its asterisk. It does not provide Python coverage.

Go #11288810 uses 1088 KB and therefore compares both metrics. Its one exact Go 1.14 rival #10224321 at 0.031 s / 1040 KB gives limits 0.046 s / 1196.00 KB; it passes, without an empty-sample argument. Rust has no eligible current-version rival, but one older Rust 1.9 rival after same-language fallback; ordinary ranks apply and both versions qualify. C++ has time place 1/48 and Java 1/46; their memory is below 1024 KB, so memory place need not pass. All eight source files, substantive comments and paired Accepted/compiler/time/memory fields are unchanged.

### Historical snapshot: 1–2 November 2026

The following bullets preserve the original report and its then-named covering sources. That report required first place outside C++, compared both metrics throughout and described empty samples as formal coverage. Those old rules and labels are obsolete; use the current mapping above.

- C++: preferred teaching base `1680_strings.cpp`; covering source `1680_strings_optimized.cpp`; time/memory places 1/1, other-author entries 47/47.

- Go: preferred teaching base `1680_strings.go`; covering source `1680_strings.go`; time/memory places 1/1, other-author entries 0/0.

- Java: preferred teaching base `1680_strings.java`; covering source `1680_strings.java`; time/memory places 1/1, other-author entries 3/3.

- Python/PyPy: preferred teaching base `1680_strings.py`; covering source `1680_strings_optimized.py`; time/memory places 11/1, other-author entries 12/12.

- Rust: preferred teaching base `1680_strings.rs`; covering source `1680_strings.rs`; time/memory places 1/1, other-author entries 0/0.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1680_strings.cpp](1680_strings.cpp) | G++ 13.2 x64 | strings | O(n · L) | AC | 0.001 s | 400 KB | 11308838 |
| [1680_strings.go](1680_strings.go) | Go 1.14 x64 | strings | O(n · L) | AC | 0.015 s | 1088 KB | 11288810 |
| [1680_strings.java](1680_strings.java) | Java 1.8 | strings | O(n · L) | AC | 0.078 s | 472 KB | 11288813 |
| [1680_strings.py](1680_strings.py) | Python 3.12 x64 | strings | O(n · L) | AC | 0.078 s | 364 KB | 11308839 |
| [1680_strings.rs](1680_strings.rs) | Rust 1.75 x64 | strings | O(n · L) | AC | 0.015 s | 432 KB | 11288816 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1680_strings_optimized.cpp](1680_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(input size) | AC | 0.001 s | 100 KB | 11308250 |
| [1680_strings_optimized.py](1680_strings_optimized.py) \* | PyPy 3.10 x64 | strings | O(input size) | AC | 0.125 s | 244 KB | 11309387 |
| [1680_strings_optimized.rs](1680_strings_optimized.rs) | Rust 1.75 x64 | strings | O(nqL) time; O(qL+L) space | AC | 0.015 s | 72 KB | 11325550 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
