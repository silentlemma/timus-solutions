# 1877. Bicycle Codes

[Timus 1877](https://acm.timus.ru/problem.aspx?space=1&num=1877) · difficulty 19 · implementation

Original problem by Denis Mukhametianov, from the Ural Regional Team Programming Contest 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Den has two four-digit bicycle locks and uses them on alternate nights,
starting with the first lock on the night a thief first comes. The
thief tries code 0000 on that night, 0001 on the next, and so on. Will
the thief ever open the lock?

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The first line is the first lock code, the second line the second code. Each is a string of exactly four digits 0..9, so leading zeros are significant in the representation and numeric conversion must be decimal.

## Output

"yes" if the thief opens a lock some night, "no" otherwise.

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

On night k (counting from 0) the thief tries code k, and the bicycle
is on the first lock when k is even and on the second when k is odd.
So the first lock falls if its code is even, the second if its code is
odd, and otherwise the bicycle is safe. `O(1)`.

In our safe example 3179/8204, each code is attempted on the other lock. In the second example 2468/1357 both codes have a matching night in the attempt schedule; the thief succeeds at the earlier one.

Pitfalls:

- codes with leading zeros must be read as decimal numbers; Go's
  `fmt.Scan` can read "0009" as 0 and 9, so the Go solution reads
  strings;
- only the parity of each code matters, not which one is smaller.

A complete schedule simulation assigns all 10000 four-digit strings to the lock used on their trial night, toggling the lock after every attempt. Testing every possible code in each position with both a safe and an already-opening counterpart independently checks the full conversion domain without enumerating 100 million pairs. Leading zeros and the 8/9 decimal digits are included.

## Optimized solutions

The optimized Java solution parses the numbers byte by byte from
`System.in` instead of using `Scanner`: 336 KB instead of 1572 KB, with
the same time.

`1877_implementation_optimized.go` uses a 64-byte bufio.Reader and explicit decimal digit accumulation for both values, then tests the same parity condition. Accepted submission 11301778 took 0.031 s and used 904 KB. The simple version took 0.031 s and used 1064 KB.

Python splits the raw input into two byte tokens and uses the same parity condition. Accepted submission 11301784 took 0.078 s and used 392 KB. The simple version took 0.093 s and used 404 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1877_implementation_optimized.rs` reads all input into `Vec<u8>`, obtains two whitespace-delimited byte slices and folds each four-digit token into a decimal `u64`. It tests `first%2==0 || second%2==1`, chooses the fixed byte slice `b"yes\n"` or `b"no\n"`, and writes it with `stdout().lock().write_all`. The output is a word, not a number; no recurrence or numeric formatter is used. The readable Rust implementation remains unchanged.

Accepted #11328604 (Rust 1.75 x64): **0.015 s / 216 KB**. Archived comparison: `1877_implementation.rs` (Rust 1.75 x64) — 0.031 s / 232 KB (#11303805).

## Language notes

All nine sources use the same parity proof and constant-size state for the specified two four-digit lines. Basic Go reads strings then calls strconv.Atoi; compact Go accumulates decimal digits, so neither treats leading zeros as an octal base. Java changes Scanner/string conversion to per-byte System.in parsing. Basic Python reads two lines; compact Python reads and splits the complete binary input. Basic Rust reads a String and a numeric vector; compact Rust retains the whole byte vector and returns fixed yes/no bytes. If I counts all bytes read, those whole-input sources use O(I) time/storage, but valid input has at most 12 bytes with CRLF, so all listed implementations have O(1) time and auxiliary space under this problem’s fixed format. These are representation changes, not different mathematical algorithms.

The shared [rating criteria](../../RATING_CRITERIA.md) apply to all families, including time alone strictly below 1024 KB, sparse exact-compiler references with a minimum displayed tick, exclusion of foreign times below 0.015 s, and explicit old-compiler fallback. In the cached cohorts C++ has 690 current rivals: time 1/691 at 116 KB passes. Go has 17: compact time 4/18 at 904 KB passes time alone; base memory 14/18 at 1064 KB fails and stays a teaching source. Java has 1102: compact time 73/1103 at 336 KB passes top 15%, while base memory 284/1103 at 1572 KB fails.

Python has 587 exact CPython rivals within 647 current-family rivals: compact time 10/648 at 392 KB passes, base time 239/648 at 404 KB misses the target and stays for teaching. Rust has five exact rivals after excluding one sub 0.015 s result. The third 11186386 at 0.015 s/456 KB gives a 0.031 s time cap; base 0.031 s/232 KB and compact 0.015 s/216 KB both pass time alone. Basic C++/Rust already cover their families without identical copies. All source-specific Accepted IDs, paired metrics and markers remain unchanged; cached ranks are not claimed to be freshly downloaded.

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
