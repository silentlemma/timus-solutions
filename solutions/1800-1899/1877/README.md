# 1877. Alternating Code Checks

[Timus 1877](https://acm.timus.ru/problem.aspx?space=1&num=1877) · difficulty 19 · implementation

Original problem by Denis Mukhametianov, from the Ural Regional Team Programming Contest 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A device alternates between two four-digit access codes on successive checks,
starting with the first code. Candidates are tried in increasing order from
0000 through 9999, one per check. Determine whether any candidate equals the
code active on its check.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The first line is the first lock code, the second line the second code. Each is a string of exactly four digits 0..9, so leading zeros are significant in the representation and numeric conversion must be decimal.

## Output

"yes" if a candidate matches its active code, otherwise "no".

## Checking

The manifest selects tokens. The runner compares whitespace-separated token sequences literally: one lowercase yes or no, with surrounding whitespace allowed. YES, a different word or an extra token is rejected. Independent verification simulates the complete increasing 0000..9999 attempt schedule while alternating the lock, then compares the actual code strings against the codes attempted on each lock. This separates schedule verification from the implementations’ numeric parity test.

## Examples

### Example 1

Input:

```
3179
8204
```

Output:

```
no
```

### Example 2

Input:

```
2468
1357
```

Output:

```
yes
```

## Solution

At check k (counting from 0), candidate k is compared with the first code
when k is even and the second when k is odd. A match exists exactly when
the first code is even or the second is odd. `O(1)`.

In our safe example 3179/8204, each code is attempted on the other lock. In the second example 2468/1357 both codes have a matching check in the schedule; the first success is the earlier one.

Pitfalls:

- codes with leading zeros must be read as decimal numbers; Go's
  `fmt.Scan` can read "0009" as 0 and 9, so the Go solution reads
  strings;
- only the parity of each code matters, not which one is smaller.

A complete schedule simulation assigns all 10000 four-digit strings to the lock used on their check, toggling the lock after every attempt. Testing every possible code in each position with both a safe and an already-opening counterpart independently checks the full conversion domain without enumerating 100 million pairs. Leading zeros and the 8/9 decimal digits are included.

## Optimized solutions

The optimized Java solution parses the numbers byte by byte from `System.in` instead of using `Scanner`.

The optimized Go version uses a 64-byte bufio.Reader and explicit decimal digit accumulation for both values, then tests the same parity condition.

Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule.

The optimized Rust version reads all input into `Vec<u8>`, obtains two whitespace-delimited byte slices and folds each four-digit token into a decimal `u64`. It tests `first%2==0 || second%2==1`, chooses the fixed byte slice `b"yes\n"` or `b"no\n"`, and writes it with `stdout().lock().write_all`. The output is a word, not a number; no recurrence or numeric formatter is used. The readable Rust implementation remains unchanged.

The optimized Python version splits the raw input into two byte tokens and applies the same parity condition.

## Language notes

All nine sources use the same parity proof and constant-size state for the specified two four-digit lines. Basic Go reads strings then calls strconv.Atoi; compact Go accumulates decimal digits, so neither treats leading zeros as an octal base. Java changes Scanner/string conversion to per-byte System.in parsing. Basic Python reads two lines; compact Python reads and splits the complete binary input. Basic Rust reads a String and a numeric vector; compact Rust retains the whole byte vector and returns fixed yes/no bytes. If I counts all bytes read, those whole-input sources use O(I) time/storage, but valid input has at most 12 bytes with CRLF, so all listed implementations have O(1) time and auxiliary space under this problem’s fixed format. These are representation changes, not different mathematical algorithms.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1877_implementation.cpp](1877_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 116 KB | 11303804 |
| [1877_implementation.go](1877_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1064 KB | 11291005 |
| [1877_implementation.java](1877_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 1572 KB | 11291007 |
| [1877_implementation.py](1877_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.093 s | 404 KB | 11291006 |
| [1877_implementation.rs](1877_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.031 s | 232 KB | 11303805 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1877_implementation_optimized.java](1877_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 336 KB | 11303782 |
| [1877_implementation_optimized.go](1877_implementation_optimized.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 904 KB | 11301778 |
| [1877_implementation_optimized.py](1877_implementation_optimized.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 392 KB | 11301784 |
| [1877_implementation_optimized.rs](1877_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.015 s | 216 KB | 11328604 |
