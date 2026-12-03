# 1585. Most Frequent Penguin Species

[Timus 1585](https://acm.timus.ru/problem.aspx?space=1&num=1585) · difficulty 38 · implementation

Original problem by Vladimir Yakovlev, from the ACM ICPC 2007–2008 NEERC Eastern Subregional Contest, Yekaterinburg, October 27, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A notebook lists 1 ≤ N ≤ 1000 penguins, each as "Emperor Penguin", "Little
Penguin" or "Macaroni Penguin". Print the kind that occurs most often;
it is unique.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N, then one kind per line.

## Output

The most frequent kind.

## Checking

Repository tests compare the complete output after stripping trailing whitespace only. Print exactly one of Emperor Penguin, Little Penguin or Macaroni Penguin with its capital letters and one internal space. Leading whitespace, altered internal text and extra tokens remain significant; the maximum count is guaranteed unique.

## Examples

### Example 1

Input:

```
8
Emperor Penguin
Little Penguin
Emperor Penguin
Macaroni Penguin
Little Penguin
Emperor Penguin
Little Penguin
Little Penguin
```

Output:

```
Little Penguin
```

## Solution

Count the records by their first word and print the kind with the
largest count, followed by "Penguin". `O(N)`.

Pitfalls:

- every record has a space inside, so it is either read as a whole line
  or as two words;
- a kind may be missing entirely (test 03).

Only three species exist, so counters/maps and stored species names take O(1) auxiliary state. C++/Go/Java teaching files read incrementally with bounded tokens; Python retains O(I) full-input text/tokens and Rust retains O(I) text, where I is input bytes. Optimized C++ streams characters with constant state, optimized Java adds a fixed 256-byte buffer, and optimized Python retains O(I) raw bytes and scans them three times with bytes.count. Since there are three fixed-length names, O(I) work is O(N) on valid input; it does not imply constant input storage in Python/Rust.

## Optimized solutions

The three kinds start with different capital letters, E, L and M, and
the word "Penguin" and the number `N` contain none of them, so it is
enough to count these letters over the whole input and pick the largest
count. The optimized C++ solution reads no words at all and counts the
letters with `getchar`, printing the answer with `puts` instead of
`iostream`: 88 KB instead of 388 KB, with the same time. The optimized
Java solution counts them while reading 256-byte blocks: 0.109 s instead
of 0.171 s and 328 KB instead of 4576 KB.

The distinct Python byte-count source records Accepted #11303762 at 0.078 s / 348 KB versus simple #11287941 at 0.062 s / 512 KB on the same CPython 3.12 runtime. It saves 164 KB but its observed time is one displayed tick higher. Keep the meaningful simple implementation, this distinct historical source and its current rating star; smaller memory does not establish faster computation.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

C++, Go, Python and Rust already have qualifying simple exact-source coverage; Java uses its distinct character-count version. First words/full names/raw capitals are alternative ways to count the same three species. The Python base uses less than 1024 KB, so its 0.062 s time suffices even though its memory rank is not near the front. Its 0.078 s byte-count counterpart also uses less than 1024 KB but misses the current time target. Every table pair remains tied to its own Accepted source.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1585_implementation.cpp](1585_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 388 KB | 11287935 |
| [1585_implementation.go](1585_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1132 KB | 11287937 |
| [1585_implementation.java](1585_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.171 s | 4576 KB | 11287943 |
| [1585_implementation.py](1585_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 512 KB | 11287941 |
| [1585_implementation.rs](1585_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 440 KB | 11287944 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1585_implementation_optimized.cpp](1585_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 88 KB | 11303626 |
| [1585_implementation_optimized.java](1585_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.109 s | 328 KB | 11303761 |
| [1585_implementation_optimized.py](1585_implementation_optimized.py) \* | Python 3.12 x64 | implementation | O(N) | AC | 0.078 s | 348 KB | 11303762 |

\* Not in the top 10 or the top 15% of the solutions in its language on
the current judge; it may be optimized further.
