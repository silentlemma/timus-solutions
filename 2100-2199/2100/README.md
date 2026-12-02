# 2100. Count the guests and avoid thirteen

[Timus 2100](https://acm.timus.ru/problem.aspx?space=1&num=2100) · difficulty 29 · implementation

Original problem by Alexey Danilyuk, from the Ural FU Junior Championship 2016.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current Accepted receipts.** These revised files now have their own source-matched Accepted: `2100_implementation_optimized.go` — #11334929, 0.031 s / 900 KB; `2100_parsing_optimized.rs` — #11334940, 0.031 s / 48 KB. The tables use the time and memory from each single listed submission. Comparisons and rank observations labelled historical below refer to earlier receipts and do not override the current tables. Readable basic versions remain.

**Current rating check (saved cohorts).** Covered language families: cpp, go, java, python, rust. Memory below 1024 KB is ignored; at or above 1024 KB both time and memory are checked. Basic teaching versions are retained regardless of speed when another source covers the language.

## Task

A couple invites n friends; a reply `name+one` means the friend comes
with a partner. Everyone sits at one table with the couple, and if
exactly 13 would sit there, a dummy is added. Every seat costs $100.
Output the cost of the dinner. The limits are 1 second and 64 MB.

## Input

The first line contains integer n, 1 ≤ n ≤ 20. The next n lines each contain one reply `name[+one]`: a name of at most 20 Latin letters, optionally followed by the literal lowercase suffix `+one`. The hosts are additional to these n friends; each companion is outside the invited friends. A longest reply has 24 characters.

## Output

The cost in dollars.

## Checking

Local judging is exact: run_tests.same compares the COMPLETE actual and expected strings after rstrip(). Only whole-output trailing whitespace is ignored. Leading whitespace, extra output, internal spaces and a different integer representation remain significant. Print one integer cost; no floating tolerance is used.

## Examples

### Example 1

Input:

```
4
Ada
Boris
Cleo
Drew
```

Output:

```
600
```

### Example 2

Input:

```
8
Eve+one
Faye
Gale+one
Hale
Ira
Juno
Kira+one
Liam
```

Output:

```
1400
```

## Acceptance update

Refreshed files: [2100_parsing_optimized.rs](2100_parsing_optimized.rs). Their new exact-source Accepted results are listed in the solution tables. Earlier comparison measurements and rankings for these files refer to preceding source snapshots and are retained as historical evidence. The cached audit confirms qualifying coverage in every available language. Teaching versions are retained for clarity; a source that also serves as the fast version must meet the performance criterion.

## Solution

Start with the two hosts, add 2 for a reply ending in `+one` and 1
otherwise, turn 13 into 14, and multiply by 100.

The own first example has four unaccompanied friends plus two hosts: 600. The own second has eight friends, three companions and two hosts: 13 people before the dummy, hence 14 paid seats and 1400.

Let I be input bytes and T the longest line/token span. All versions read in O(I) time, also O(n) for bounded reply length, and keep a constant guest count. Simple Rust retains the full read_to_string input, O(I) auxiliary space. Both Python versions read one line at a time, O(T); simple C++ and Go retain one token, O(T). Simple Java Scanner has a conservative O(I) buffer bound, constant on ordinary short input. Optimized C++/Go/Java/Rust use fixed buffers and O(1) auxiliary space. With reply length ≤24 these token/line bounds are constant for canonical input. At most 42 paid seats cost 4200; the dummy replaces 13 by 14, never adds beyond that maximum.

## Optimized solutions

The optimized C++ solution reads the replies with `scanf` into a buffer
of 25 bytes instead of `iostream` and counts those that contain `+`,
since only a reply ending in `+one` has one: 128 KB instead of 396 KB,
with recorded time 0.015 s instead of 0.031 s. These paired measurements are individual runs, not a guaranteed repeatable speedup.

The optimized Java solution reads the input in 1 KB blocks and, like the
C++ one, counts the `+` signs in the replies byte by byte instead of
using `Scanner` and strings: 0.093 s instead of 0.140 s and 364 KB
instead of 1572 KB.

**Historical measurements.** Scan the invitations byte by byte and count a companion whenever the plus sign occurs. Accepted submission 11301849 took 0.031 s and used 924 KB. The simple version took 0.031 s and used 1076 KB.

Read the invitations from buffered bytes and count companions by the suffix of each line. Accepted submission 11324260 took 0.125 s and used 264 KB. The simple version took 0.078 s and used 420 KB. The recorded runtime is higher than for the simple version.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`2100_parsing_optimized.rs`. Read invitations as a bounded byte stream and retain only the four-byte suffix needed to detect +one. No complete input or invitation string is stored; the guest-count rule is unchanged. Convert complete digit runs within the current input block, keeping the cursor local until a token or block boundary. Negative accumulation handles the full signed minimum and removes a sign branch or byte-reader call per digit; EOF and optional signs are preserved.

**Historical measurements.** Historical source snapshot: Accepted #11329207 (Rust 1.75 x 64): **0.015 s / 56 KB**. Archived comparison: `2100_implementation.rs` (Rust 1.75 x 64) — 0.046 s / 236 KB (#11294714). previous exact source: #11330238, 0.031 s / 48 KB, as in the table; do not attribute the older timing to previous bytes.

## Language notes

C++ uses a 25-byte reply array including the final zero and scanf `%24s`; plus-sign counting is valid only because names contain Latin letters and the only optional suffix is +one. Go uses a 256-byte bufio.Reader and scans each of n tokens; Java uses a 1024-byte refill buffer. Python uses buffered readline with a lazy generator of suffix tests, not a list of all replies. Rust uses a 4096-byte native-read buffer, a four-byte circular suffix and a 64-byte output buffer; the guest cost is at most four digits plus newline. EOF completes the final token, and the native write loop advances until all output is written (short-write/error handling verified by inspection, not injected I/O faults). Canonical maximum input is 503 LF bytes or 524 CRLF bytes; the stream readers still support refills.

**Historical measurements.** Shared [rating criteria](../../RATING_CRITERIA.md): ordinary top 10 OR top 15%; 1–10 EXACT-compiler rivals instead use reference 1/2/3, 15% allowance and at least one timer tick. Our memory <1024 KB waives memory; otherwise both metrics matter. Exclude our author and foreign times below 0.015 s BEFORE cohort selection; floor our own faster times. No separate first-place, improvement-percent or ID-cutoff rule. Cached ordinary ranks: optimized C++ time 1/455 passes; Go time 6/13 passes with 924 KB and memory waived (base 1076 KB also needs memory 11/13 and fails). Java optimized time 11/611 passes top 15%, not top 10; base time 393/611 and memory 227/611 fails and remains a teaching file. Python base time 6/549 with 420 KB qualifies the language, whereas optimized PyPy time 506/549 with 264 KB still fails time: its existing star is retained. Rust has four EXACT 1.75 rivals: THIRD#11193289 at 0.015 s/472 KB gives time cap 0.031 s. previous optimized 0.031 s/48 KB passes; base 0.046 s/236 KB fails this replacement sparse criterion despite apparent rank 5/5. No qualitative approval or invented rank is needed.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2100_implementation.cpp](2100_implementation.cpp) | G++ 13.2 x64 | implementation | O(I) time; O(T) space | AC | 0.031 s | 396 KB | 11303533 |
| [2100_implementation.go](2100_implementation.go) | Go 1.14 x64 | implementation | O(I) time; O(T) space | AC | 0.031 s | 1076 KB | 11294707 |
| [2100_implementation.java](2100_implementation.java) | Java 1.8 | implementation | O(I) time; O(I) space | AC | 0.140 s | 1572 KB | 11303534 |
| [2100_implementation.py](2100_implementation.py) | Python 3.12 x64 | implementation | O(I) time; O(T) space | AC | 0.078 s | 420 KB | 11294708 |
| [2100_implementation.rs](2100_implementation.rs) | Rust 1.75 x64 | implementation | O(I) time; O(I) space | AC | 0.046 s | 236 KB | 11294714 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2100_implementation_optimized.cpp](2100_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I) time; O(1) space | AC | 0.015 s | 128 KB | 11303968 |
| [2100_implementation_optimized.java](2100_implementation_optimized.java) | Java 1.8 | implementation | O(I) time; O(1) space | AC | 0.093 s | 364 KB | 11303969 |
| [2100_implementation_optimized.go](2100_implementation_optimized.go) | Go 1.14 x64 | implementation | O(I) time; O(1) space | AC | 0.031 s | 900 KB | 11334929 |
| [2100_implementation_optimized.py](2100_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(I) time; O(T) space | AC | 0.125 s | 264 KB | 11324260 |
| [2100_parsing_optimized.rs](2100_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(I) time; O(1) space | AC | 0.031 s | 48 KB | 11334940 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
