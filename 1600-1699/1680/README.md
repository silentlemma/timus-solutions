# 1680. The first team below the cutoff after filtering by university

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

The first line gives the three integers in that order.

Only the single space immediately before # is part of the separator. Keep any other spaces, including at the edges of a university name. Thus the names in `A #1` and `A  #1` differ by one space.

## Output

The name of that team, as written in the standings.

## Checking

The local checker normalizes line endings and ignores trailing whitespace. Leading spaces and extra tokens matter.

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

Only q earlier universities matter. C++ saves their names in a fixed array and Rust keeps a short vector. Both scan one team line at a time and compare the normalized university against every saved key. A linear search costs O(nqL) time for names of length at most L. With q ≤ 12 this is O(nL). Space is O(qL + L).

## Language notes

Both alternatives used less memory. C++ ran faster and Rust matched its basic counterpart on time. Keep the original team line for output and use the case-folded key only for comparison.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1680_strings.cpp](1680_strings.cpp) | G++ 13.2 x64 | strings | O(n · L) | AC | 0.031 s | 404 KB | 11341811 |
| [1680_strings.go](1680_strings.go) | Go 1.14 x64 | strings | O(n · L) | AC | 0.015 s | 1092 KB | 11341812 |
| [1680_strings.java](1680_strings.java) | Java 1.8 | strings | O(n · L) | AC | 0.093 s | 456 KB | 11341815 |
| [1680_strings.py](1680_strings.py) | Python 3.12 x64 | strings | O(n · L) | AC | 0.078 s | 404 KB | 11341817 |
| [1680_strings.rs](1680_strings.rs) | Rust 1.75 x64 | strings | O(n · L) | AC | 0.031 s | 428 KB | 11341823 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1680_strings_optimized.cpp](1680_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(input size) | AC | 0.015 s | 120 KB | 11341826 |
| [1680_strings_optimized.rs](1680_strings_optimized.rs) | Rust 1.75 x64 | strings | O(nqL) time; O(qL+L) space | AC | 0.031 s | 72 KB | 11341829 |
