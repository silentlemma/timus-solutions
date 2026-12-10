# 1196. How many dates on a student's list the teacher also has

[Timus 1196](https://acm.timus.ru/problem.aspx?space=1&num=1196) · difficulty 52 · binary_search, hashing

Original problem: folklore, from the Fifth Team Programming Championship for Schoolchildren, March 2, 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A teacher has a sorted list of `1 ≤ N ≤ 15000` years, and a student
writes down `1 ≤ M ≤ 10⁶` years in any order; both lists may repeat
years, each from 1 to `10⁹`. Count the entries of the student's list
that also appear on the teacher's list.

Time limit: 1.5 seconds. Memory limit: 64 MB.

## Input

`N` and the teacher's years, one per line, then `M` and the student's.

## Output

The number of matching entries.

## Checking

The repository tests compare the integer output token exactly; whitespace and line separators between tokens are ignored. They do not require a particular spelling of surrounding whitespace.

## Examples

### Example 1

Input:

```
3
1400
1700
2001
6
1700
1400
1700
1600
2001
1999
```

Output:

```
4
```

## Solution

The teacher's list is already sorted, so each of the student's years is
looked up by binary search; every match counts, including repeats on the
student's side, while repeats on the teacher's side change nothing.
`O(N + M log(N + 1))`. Up to 1,015,002 integer tokens include both counts.
Buffered parsing changes input overhead; whole-program timings do not isolate
reading from lookup costs.

Binary searches cost O(N+M log(N+1)) plus O(I) physical parsing. C++/Go/Java retain O(N) teacher entries and bounded readers. Rust retains the input String and teacher vector, O(I+N). Both Python variants stream student years, using O(U+L) storage for U distinct teacher years and longest line L; expected hash-set work is O(N+M), not a worst-case collision guarantee.

Pitfalls:

- a year the student writes twice counts twice;
- the input has about a million lines, so slow line-by-line reading can
  run out of time in some languages.

The answers were compared with a separately written solution, which uses
a hash set, on every test.

## Optimized solutions

The optimized C++ solution manually parses up to 1,015,002 integer tokens from 64 KB blocks read with `fread`, instead of calling `scanf` for every token. The binary search is unchanged.

The Go variant uses a 4 KB buffered parser and int32 teacher dates with its own binary search. The Python alternative converts one date per input line and counts known dates with map. Rust coverage is supplied by its readable source; it retains the input String and teacher vector.

## Language notes

- Python puts the teacher's years in a set; the other languages binary
  search the sorted array.
- Python reads the student's years one line at a time. Splitting the
  whole input at once keeps a million small strings alive together,
  about 62 MB, and that version exceeded the 64 MB limit on test 8.

The optimized Java solution parses years directly from buffered bytes and searches the sorted primitive array without boxing.

The source revisions discussed above have now received their own Accepted results. The solution tables list the final source-matched submission IDs and paired time/memory measurements; earlier observations describe previous revisions. All meaningful simple implementations remain available.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1196_binary_search.cpp](1196_binary_search.cpp) | G++ 13.2 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.687 s | 256 KB | 11283484 |
| [1196_binary_search.go](1196_binary_search.go) | Go 1.14 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.171 s | 5576 KB | 11283485 |
| [1196_binary_search.java](1196_binary_search.java) | Java 1.8 | binary_search | O(N + M log(N + 1)) | AC | 0.328 s | 592 KB | 11303453 |
| [1196_binary_search.rs](1196_binary_search.rs) | Rust 1.75 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.031 s | 9300 KB | 11283493 |
| [1196_hashing.py](1196_hashing.py) | Python 3.12 x64 | hashing | O(N + M) expected | AC | 0.687 s | 1456 KB | 11283490 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1196_binary_search_optimized.cpp](1196_binary_search_optimized.cpp) | G++ 13.2 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.046 s | 248 KB | 11335527 |
| [1196_binary_search_optimized.go](1196_binary_search_optimized.go) | Go 1.14 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.062 s | 996 KB | 11303718 |
| [1196_hashing_optimized.py](1196_hashing_optimized.py) | Python 3.12 x64 | hashing | O(N + M) expected | AC | 0.343 s | 1324 KB | 11303721 |
| [1196_binary_search_optimized.java](1196_binary_search_optimized.java) | Java 1.8 | binary_search | O(N + M log(N + 1)) | AC | 0.218 s | 456 KB | 11331037 |
