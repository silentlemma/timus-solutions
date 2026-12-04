# 2100. Count the guests and avoid thirteen

[Timus 2100](https://acm.timus.ru/problem.aspx?space=1&num=2100) · difficulty 29 · implementation

Original problem by Alexey Danilyuk, from the Ural FU Junior Championship 2016.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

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

## Solution

Start with the two hosts, add 2 for a reply ending in `+one` and 1
otherwise, turn 13 into 14, and multiply by 100.

The own first example has four unaccompanied friends plus two hosts: 600. The own second has eight friends, three companions and two hosts: 13 people before the dummy, hence 14 paid seats and 1400.

Let I be input bytes and T the longest line/token span. All versions read in O(I) time, also O(n) for bounded reply length, and keep a constant guest count. Simple Rust retains the full read_to_string input, O(I) auxiliary space. Both Python versions read one line at a time, O(T); simple C++ and Go retain one token, O(T). Simple Java Scanner has a conservative O(I) buffer bound, constant on ordinary short input. Optimized C++/Go/Java/Rust use fixed buffers and O(1) auxiliary space. With reply length ≤24 these token/line bounds are constant for canonical input. At most 42 paid seats cost 4200; the dummy replaces 13 by 14, never adds beyond that maximum.

## Optimized solutions

The optimized C++ solution reads the replies with `scanf` into a buffer of 25 bytes instead of `iostream` and counts those that contain `+`, since only a reply ending in `+one` has one. These paired measurements are individual runs, not a guaranteed repeatable speedup.

The optimized Java solution reads the input in 1 KB blocks and, like the C++ one, counts the `+` signs in the replies byte by byte instead of using `Scanner` and strings.

**Python.** Read invitations line by line from buffered bytes and count companions by each line's suffix, without retaining all replies.

Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule.

**Rust.** Read invitations as a bounded byte stream and retain only the four-byte suffix needed to detect +one. No complete input or invitation string is stored; the guest-count rule is unchanged. Scan digit runs within the current input block, keeping the cursor local until a token or block boundary; this avoids a byte-reader call per digit. Negative accumulation handles the full signed minimum without a per-digit sign branch; EOF and optional signs are preserved.

The optimized Go version scans invitation tokens byte by byte and counts plus signs. This is equivalent to checking +one because the name contains Latin letters and no other suffix is allowed.

## Language notes

C++ uses a 25-byte reply array including the final zero and scanf `%24s`; plus-sign counting is valid only because names contain Latin letters and the only optional suffix is +one. Go uses a 256-byte bufio.Reader and scans each of n tokens; Java uses a 1024-byte refill buffer. Python uses buffered readline with a lazy generator of suffix tests, not a list of all replies. Rust uses a 4096-byte native-read buffer, a four-byte circular suffix and a 64-byte output buffer; the guest cost is at most four digits plus newline. EOF completes the final token, and the native write loop advances until all output is written (short-write/error handling verified by inspection, not injected I/O faults). Canonical maximum input is 503 LF bytes or 524 CRLF bytes; the stream readers still support refills.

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
