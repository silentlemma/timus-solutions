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

The local exact comparator removes trailing whitespace from the complete actual and expected outputs with rstrip(), then compares them exactly. Leading and internal whitespace remain significant; it does not parse integers or normalize leading zeros.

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

- `2073_implementation_optimized.cpp`: 0.015 s / 112 KB; base `2073_implementation.cpp`: 0.001 s / 356 KB; relative change: time +1400.0%, memory -68.5%.
- `2073_implementation_optimized.java`: 0.093 s / 440 KB; base `2073_implementation.java`: 0.093 s / 2224 KB; relative change: time -0.0%, memory -80.2%.
- `2073_implementation_optimized.py`: 0.078 s / 464 KB; base `2073_implementation.py`: 0.062 s / 1196 KB; relative change: time +25.8%, memory -61.2%.
- `2073_implementation_optimized.rs`: 0.015 s / 224 KB; base `2073_implementation.rs`: 0.015 s / 732 KB; relative change: time -0.0%, memory -69.4%.

Raw displayed C++ time change is +1400.0% for 0.001→0.015 s; after the comparison floor max(time,0.015), both are 0.015 s and the comparison-time change is 0.0%. These sub-tick displays do not establish an algorithmic speed difference. Keep both actual receipt pairs and the measured memory change.

## Language notes

Current admission and markers use the shared [rating criteria](../../RATING_CRITERIA.md): top ten OR top 15% for every required metric and every family. Below 1024 KB compare time alone; otherwise compare both. With 1–10 exact-compiler rivals, ranks are replaced by reference min(3,count), allowing 15% regression and at least one displayed tick for time; take the larger time cap, not their sum. Exclude FOREIGN submissions below 0.015 s before counting/selecting compiler cohorts and comparing memory; floor only OUR time at 0.015 s. Prefer current compilers and record same-language historical fallback if there are no rivals. Separate first-place and 30%-improvement admission routes are obsolete.

The 1–2 November 2026 rank bullets below are HISTORICAL; slashes separate time/memory ranks or rival counts, not rank denominators. Historical empty cohorts and old Java coverage do not establish current admission.

- C++: preferred teaching base `2073_implementation.cpp`; covering source `2073_implementation_optimized.cpp`; time/memory places 1/1, other-author entries 32/32.

- Go: preferred teaching base `2073_implementation.go`; covering source `2073_implementation.go`; time/memory places 1/1, other-author entries 0/0.

- Java: preferred teaching base `2073_implementation.java`; covering source `2073_implementation.java`; time/memory places 1/1, other-author entries 2/2.

- Python/PyPy: preferred teaching base `2073_implementation.py`; covering source `2073_implementation_optimized.py`; time/memory places 1/2, other-author entries 9/9.

- Rust: preferred teaching base `2073_implementation.rs`; covering source `2073_implementation.rs`; time/memory places 1/1, other-author entries 0/0.

Current C++ base 356 KB and optimized 112 KB both pass TIME ONLY 1/33; OUR raw 0.001 s is floored to 0.015 for comparison, while 148 FOREIGN rows below 0.015 s were excluded before cohort selection. ONE exact Go 1.14 rival #10220556 (0.015 s /2424 KB) gives limits 0.031 s /2787.60 KB: base 0.015 s /1832 KB requires and passes BOTH metrics. Java base 2224 KB has time 8/76 but memory 16/76 and fails both shared routes; optimized 440 KB passes TIME ONLY 8/76. SIX exact CPython 3.12 rivals select THIRD #11232041 (0.093 s /456 KB), limits 0.109 s /524.40 KB. Base 0.062 s /1196 KB fails MEMORY even though the reference uses less than 1 MiB: the exception depends on OUR memory. Optimized 0.078 s /464 KB passes TIME ONLY, cap 0.109 s. Rust has ZERO eligible exact 1.75 rivals after excluding two sub 0.015 foreign rows and ONE historical 1.58 rival: explicit same-language fallback, ordinary ranks 1/2. Both base 732 KB and optimized 224 KB pass TIME ONLY. No exact-compiler sparse override is applied to another version. Suitable bases cover their family without copies; all teaching and distinct alternatives remain.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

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
| [2073_implementation_optimized.py](2073_implementation_optimized.py) | Python 3.12 x64 | implementation | O(I+W) time; O(L) space | AC | 0.078 s | 464 KB | 11308735 |
| [2073_implementation_optimized.rs](2073_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I+W) time; O(L) space | AC | 0.015 s | 224 KB | 11308736 |
