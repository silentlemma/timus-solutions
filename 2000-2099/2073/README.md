# 2073. A summary table of contest logs

[Timus 2073](https://acm.timus.ru/problem.aspx?space=1&num=2073) · difficulty 242 · implementation

Original problem by Kirill Borozdin, prepared by Kirill Borozdin and Alexey Danilyuk, from the Ural Regional Team Programming Contest 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

1 ≤ n ≤ 100 contest logs are given: a name of 1 to 30 letters, digits and
spaces, a date DD.MM.YY, the number of problems 1 ≤ p ≤ 13 and of submits
0 ≤ s ≤ 100, then s submits, each a problem letter and a verdict. Print a
table drawn with `+`, `-` and `|`: a header row and one row per contest
with the name padded to 30 characters, the date (8 characters) and 13
marks, one per letter A … M. A mark is `o` if the problem was accepted
at least once, `x` if it was submitted but never accepted, `.` if it was
in the contest but not submitted, and a space if the contest had no
such problem. The limits are 1 second and 64 MB.

## Input

Read 1<=n<=100. For each contest read a name line of 1–30 ASCII Latin letters, digits and spaces, with NO leading or trailing space; a VALID calendar date DD.MM.YY, where 00..99 means 2000..2099; then 1<=p<=13 and 0<=s<=100, followed by exactly s submission lines. Each submission is a problem letter, one space and one verdict. Problem letters are among the FIRST p uppercase English letters. The six allowed verdicts are: `Accepted`, `Wrong Answer`, `Runtime Error`, `Time Limit Exceeded`, `Memory Limit Exceeded`, `Compilation Error`.

## Output

Print contests in INPUT order and preserve each date exactly as supplied. Use column widths 30,8,13, right-padding the name with spaces. Header labels are exactly Contest name, Date and ABCDEFGHIJKLM. Put a border before and after the header and after every contest, as in the own example.

## Checking

The local checker normalizes line endings and ignores trailing whitespace. Leading spaces and extra tokens matter.

## Examples

### Example 1

Input:

```
2
Byte Cafe 9
04.03.26
3 5
A Wrong Answer
B Accepted
A Accepted
B Runtime Error
C Compilation Error
Practice Lab
17.08.25
5 3
E Time Limit Exceeded
C Memory Limit Exceeded
E Wrong Answer
```

Output:

```
+------------------------------+--------+-------------+
|Contest name                  |Date    |ABCDEFGHIJKLM|
+------------------------------+--------+-------------+
|Byte Cafe 9                   |04.03.26|oox          |
+------------------------------+--------+-------------+
|Practice Lab                  |17.08.25|..x.x        |
+------------------------------+--------+-------------+
```

## Solution

Every contest starts with p dots followed by 13 − p spaces. A submit
sets its mark to `o` when the verdict is `Accepted`; any other verdict
sets `x` unless the mark is already `o`. The rows are then printed with
the name padded by spaces to 30 characters. The time complexity is
O(input).

Read names as complete lines: internal spaces are significant, and the input guarantee forbids edge spaces. Never trim the 13 generated marks: blanks before the right border are internal table content. In the own example the first row is oox followed by ten blanks; the second is ..x.x followed by eight. A and B stay accepted despite other failed submissions, and each contest gets fresh marks.

Let I and W be input/output byte lengths, L the longest text line. All implementations take O(I+W) time. Simple C++ and Go ALREADY stream contests, using O(L) auxiliary space. Simple Java streams input but keeps the full output: O(W+L). Simple Python and Rust retain full input and output: O(I+W). All four optimized variants use O(L) per-contest storage, constant under the stated field bounds, not storage growing with all logs.

## Optimized solutions

Storage and I/O differ by language. Optimized C++ replaces streaming iostream strings with bounded fgets fields and fixed ASCII row/border arrays; it does not newly eliminate whole-input retention from its base. Java replaces its accumulated StringBuilder with byte parsing and buffered row emission. Python replaces full input-line/output lists with binary readline/write and a 13-byte mark array. Rust replaces full input/output Strings with BufRead lines, owned bounded name/date strings, a 13-byte mark array and formatted writes through BufWriter; it does NOT use the C++/Java ASCII row buffer. For all legal verdicts only Accepted begins with A. Numeric fields are parsed separately from the 64-byte text buffers. A name is at most 30 bytes, date 8 and submission 23; even CRLF plus a C terminator fits 64. Each output line is 55 ASCII characters plus LF, so W=56*(3+2*n)<=11368. Dates, internal spaces and all padding are preserved.

## Language notes

Go streams rows in the basic version. Optimized Python uses the first verdict byte because only Accepted starts with A.

All four optimized runs used less memory than their respective bases. The recorded times match for Java, Python and Rust. The two displayed C++ times differ, but both compare at the archive floor of 0.015 seconds.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2073_implementation.cpp](2073_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+W) time; O(L) space | AC | 0.001 s | 356 KB | 11309231 |
| [2073_implementation.go](2073_implementation.go) | Go 1.14 x64 | implementation | O(I+W) time; O(L) space | AC | 0.015 s | 1832 KB | 11294474 |
| [2073_implementation.java](2073_implementation.java) | Java 1.8 | implementation | O(I+W) time; O(W+L) space | AC | 0.093 s | 2224 KB | 11309232 |
| [2073_implementation.py](2073_implementation.py) | Python 3.12 x64 | implementation | O(I+W) time; O(I+W) space | AC | 0.062 s | 1196 KB | 11309233 |
| [2073_implementation.rs](2073_implementation.rs) | Rust 1.75 x64 | implementation | O(I+W) time; O(I+W) space | AC | 0.015 s | 732 KB | 11309234 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2073_implementation_optimized.cpp](2073_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+W) time; O(L) space | AC | 0.015 s | 112 KB | 11308727 |
| [2073_implementation_optimized.java](2073_implementation_optimized.java) | Java 1.8 | implementation | O(I+W) time; O(L) space | AC | 0.093 s | 440 KB | 11308732 |
| [2073_implementation_optimized.py](2073_implementation_optimized.py) | Python 3.12 x64 | implementation | O(I+W) time; O(L) space | AC | 0.062 s | 496 KB | 11341953 |
| [2073_implementation_optimized.rs](2073_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I+W) time; O(L) space | AC | 0.015 s | 224 KB | 11308736 |
