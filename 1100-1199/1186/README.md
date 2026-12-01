# 1186. Do two chemical formulas contain the same atoms?

[Timus 1186](https://acm.timus.ru/problem.aspx?space=1&num=1186) · difficulty 697 · strings

Original problem by Joseph Romanosky and Roman Elizarov, from the ACM ICPC Northeastern European Regional Contest 2001–2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A formula is a `+`-separated list of sequences, each with an optional
leading multiplier. A sequence is a run of elements, each optionally
followed by a multiplier; an element is a chemical symbol (a capital
letter, maybe followed by a small letter) or a sequence in round
brackets. For a left side and 1–10 right sides of at most 100
characters each, say whether every chemical element occurs the same total
number of times on both sides.

Explicit multipliers are integers at least 2; an omitted multiplier is 1.
In each complete formula, the total count of any individual element is at most 10000.

Time limit: 1 second. Memory limit: 64 MB.

## Input

First line: a nonempty left formula of 1..100 characters with no
spaces. Second line: integer N, 1<=N<=10. The next N lines each
contain one nonempty right formula of 1..100 characters, following
the same grammar and multiplier/count bounds.

## Output

For each right side, `left==right` if the totals match and `left!=right`
otherwise, with both formulas copied exactly.

## Checking

Compare output line by line, tokenizing within each line, as in
tests.json (lines). Each line must reproduce the left and corresponding
right formula with the correct == or != sign; order matters. The
required output itself contains no spaces.

## Examples

### Example 1

Input:

```
2Na(OH)2+CO2
6
Na2O6H4C
2NaOH+CO2
2(NaO2H2)+CO2
Na2O6H4Co
Na2O5H4C
C+4H+6O+2Na
```

Output:

```
2Na(OH)2+CO2==Na2O6H4C
2Na(OH)2+CO2!=2NaOH+CO2
2Na(OH)2+CO2==2(NaO2H2)+CO2
2Na(OH)2+CO2!=Na2O6H4Co
2Na(OH)2+CO2!=Na2O5H4C
2Na(OH)2+CO2==C+4H+6O+2Na
```

## Solution

Count the atoms of each formula and compare the counts. Split at `+`
(brackets never contain one), and in each term read the leading number,
1 if absent. Then scan the term with a stack of counters, one per open
bracket:

- `(` pushes an empty counter;
- `)` pops the counter, multiplies it by the number after the bracket and
  adds it to the counter below;
- a symbol adds its multiplier, 1 by default, to the top counter.

The bottom counter, multiplied by the leading coefficient, is the
term contribution. Let L be formula length, A its distinct symbols
and D nesting depth; A<=min(L,702), D<=49. Closing a group transfers
up to A entries, so at most O(LA) map operations occur, including
term accumulation and count comparison. Simple Go/Java/Python take
expected O(LA) with hashing; ordered-map C++/Rust take
O(LA log(A+1)). The old linear scan estimate hid these transfers.
With fixed alphabet 702 one may suppress that factor, but it is
kept explicit here. Live counter entries across the stack are O(L):
each is charged to a parsed symbol occurrence, with only a constant
factor for temporary copies. Result/left counters add O(A), C++/Java/Python/Rust
parsers therefore use O(L+A) live parser storage. Go is an exception:
reslicing its map stack does not clear popped backing-array slots,
which can retain up to D merged maps, giving an O(DA+L+A) live
upper bound for this implementation.
Input retained by Python/Rust adds I bytes, and accumulated Java/
Rust output adds P characters. The whole comparison run also pays
O(I+P) for input and repeated formula output.

Backward Python avoids group-map transfers: one dictionary plus
D parent multipliers gives expected O(L) time and O(A+D+L) storage
including term strings. Backward Java/Rust clear and compare all
U=26·27=702 counters, so time is O(L+U), not just the character
scan. They reserve 702 counters and 50 parent slots even on tiny
formulas; Java keeps two count arrays, and Rust also reserves input/
output for 100-character formulas and 10 right sides. Counts<=10000
fit Java short/Rust u16; all factors are positive, so intermediate
contributions are bounded by complete element totals.

Pitfalls:

- `Co` is one element, while `CO` is carbon and oxygen, so a small letter
  belongs to the capital before it;
- multipliers can contain zeros, like `10`, even though the examples
  avoid the digit `0` as it looks like oxygen;
- a missing multiplier means 1, both before a term and after an element
  or a bracket.

The answers were compared with a separately written solution on 300
random tests with brackets up to three levels deep, 3000 right sides in
all.

## Language notes

- All languages parse the same way and compare their counting maps:
  counters in Python, ordered maps in C++ and Rust, hash maps in Go and
  Java.

Use the shared [rating criteria](../../RATING_CRITERIA.md). The
source-bound cache confirms C++/Go/Python bases and Java/Python
optimized sources. Below 1024 KB only time is compared; Go 1264 KB
requires both metrics. The nonqualifying Java base remains teaching
and unstarred. Rust has no rival in any compiler version, so its
numerical ranking is unknown. Its earlier model-assisted source
review with manual batch-exception adjudication is separate from
rank and does not claim an independent proof of every source.
The completed Input/Checking sections change that statement binding,
which must be renewed in the final audit. All Accepted IDs/metrics
and simple sources are preserved.

## Optimized solutions

Read each term backwards so the group multiplier is known before reaching its elements. Count elements by a numeric symbol code.

Java submission 11317912 took 0.093 s and used 420 KB. The simple version took 0.156 s and used 4148 KB.

Python scans each formula from right to left. It reads a group's multiplier before its elements and adds their counts directly to one dictionary. In the saved ranking it shares third place by time and first by memory. The measured memory exceeds that of the simple version. Python 3.12 x64, submission 11317903. Time 0.078 → 0.078 s, memory 532 → 588 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321888 · Go 1.14 x64 №11321889 · Java 1.8 №11322193 · Python 3.12 x64 №11322194 · Rust 1.75 x64 №11322195.

Rust scans each formula backward so the multiplier of a group is known before its atoms are counted. Rust 1.75 x64, submission 11323410. Time 0.031 → 0.015 s, memory 248 → 52 KB.

## Solutions

The earlier qualitative approval of `1186_strings_optimized.rs` has been individually revalidated against `1186_strings.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1186_strings.cpp](1186_strings.cpp) | G++ 13.2 x64 | strings | O(LA log(A+1)) per formula | AC | 0.001 s | 392 KB | 11321888 |
| [1186_strings.go](1186_strings.go) | Go 1.14 x64 | strings | O(LA) expected per formula | AC | 0.015 s | 1264 KB | 11321889 |
| [1186_strings.java](1186_strings.java) | Java 1.8 | strings | O(LA) expected per formula | AC | 0.156 s | 4148 KB | 11322193 |
| [1186_strings.py](1186_strings.py) | Python 3.12 x64 | strings | O(LA) expected per formula | AC | 0.078 s | 532 KB | 11322194 |
| [1186_strings.rs](1186_strings.rs) | Rust 1.75 x64 | strings | O(LA log(A+1)) per formula | AC | 0.031 s | 248 KB | 11322195 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1186_strings_optimized.java](1186_strings_optimized.java) | Java 1.8 | strings | O(L+U) per formula | AC | 0.093 s | 420 KB | 11317912 |
| [1186_strings_optimized.py](1186_strings_optimized.py) | Python 3.12 x64 | strings | O(L) expected per formula | AC | 0.078 s | 588 KB | 11317903 |
| [1186_strings_optimized.rs](1186_strings_optimized.rs) \* | Rust 1.75 x64 | strings | O(L+U) per formula | AC | 0.015 s | 52 KB | 11323410 |

\* Historical Rust marker retained while the numerical rating is unknown. It does not establish failure; qualitative review and its statement binding are separate.
