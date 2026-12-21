# 2098. Pay cash or pay more for insurance

[Timus 2098](https://acm.timus.ru/problem.aspx?space=1&num=2098) · difficulty 325 · math

Original problem by Denis Dublennykh, from the Open Ural FU Personal Contest 2014.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

After a minor accident a driver can pay b roubles in cash, or register
it and let the insurance pay. The insurance costs c now and grows by d
every year, so the next k years cost c + d, c + 2d, …, c + kd; after a
registered accident those k payments are p percent higher. Say which
option is cheaper (Insurance on a tie) and by how much. The limits are
1 second and 64 MB.

## Input

All five values are integers. Line 1 contains b,1≤b≤100000. Line 2 contains c d,1≤c,d≤10000. Line 3 contains k p,1≤k,p≤100. The first higher payment is NEXT year, c+d, not the current c.

## Output

Print `Cash` on the first line only when paying directly is strictly cheaper; otherwise print `Insurance`, including ties. On the second line print the nonnegative saving in roubles. The original judge allows absolute OR relative error≤10^-6. All repository programs instead produce the exact amount with two decimal digits.

## Checking

Local tests use exact: run_tests.same compares COMPLETE actual/expected strings after rstrip(), not floating-point tolerance or integer tokenization. Thus only whole-output trailing whitespace is ignored; label case, label/amount newline, leading whitespace, punctuation and two canonical decimal digits remain significant. This local format is stricter than the original numerical tolerance; integer hundredths represent every possible saving exactly.

## Examples

### Example 1

Input:

```
160
275 25
3 17
```

Output:

```
Cash
5.75
```

### Example 2

Input:

```
800
420 30
4 35
```

Output:

```
Insurance
107.00
```

## Solution

Both options pay the usual insurance S = k·c + d·k(k + 1)/2 for the next
k years. Cash adds b, registration adds S·p/100. Comparing 100·b with
S·p keeps everything in integers (at most about 5·10⁹), and their
absolute difference divided by 100 is the saving, printed exactly with two
decimals.

In own example 1 the three annual payments are 300,325,350, total 975. Registration adds 165.75, cash adds 160: Cash saves 5.75. In own example 2 the four payments 450,480,510,540 total 1980; registration adds 693 and cash 800, so Insurance saves 107.00. The common ordinary premiums cancel, not the extra payments.

Let I be input bytes and T the longest input line/token span. The arithmetic uses a fixed five integers, O(1) time/state under these bounds; actual reading is O(I). C++/simple Go and the directly used Java FastInput.nextLong and optimized Rust keep bounded buffers/state, O(1) space. Simple Java Scanner has a conservative O(I) buffer bound (constant on ordinary short input); Python reads/splits three lines, O(T) peak. Simple Rust read_to_string and optimized Go ioutil.ReadAll retain the ENTIRE input, O(I), even though their numerical state is constant. Canonical maximum input is 27 bytes with LF or 30 with CRLF. Rust still refills its 64-byte input buffer for extra whitespace; its 32-byte output buffer needs at most 19 bytes on the valid domain. S≤51500000, S*p≤5150000000 and Rust rate*years*(2*cost+increase*(years+1)) BEFORE division≤10300000000, so 64-bit integers are required and sufficient; 100*b≤10000000.

## Optimized solutions

Rust compares 100b with the integer surcharge p·k·(2c+d(k+1))/2. Their absolute difference is already the saving in hundredths, so it is printed as an integer part and two fractional digits. A tie selects Insurance. All calculations use 64-bit integers and require no floating-point formatting. Fixed byte buffers hold the input and complete response. Rust reads and writes through the C runtime.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Rust** — less time, less memory.
- **Java** — less time, less memory.
- **Go** — less time, less memory.

## Language notes

Go reads the input into a byte buffer and converts the numbers directly. Java uses a 1024-byte refill buffer and formats the fractional digits with String.format.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2098_math.cpp](2098_math.cpp) | G++ 13.2 x64 | math | O(I) input + O(1) arithmetic; O(1) space | AC | 0.015 s | 136 KB | 11294670 |
| [2098_math.go](2098_math.go) | Go 1.14 x64 | math | O(I) input + O(1) arithmetic; O(1) space | AC | 0.031 s | 1080 KB | 11294672 |
| [2098_math.java](2098_math.java) | Java 1.8 | math | O(I) input + O(1) arithmetic; O(I) space | AC | 0.125 s | 1716 KB | 11325556 |
| [2098_math.py](2098_math.py) | Python 3.12 x64 | math | O(I) input + O(1) arithmetic; O(T) space | AC | 0.078 s | 424 KB | 11294673 |
| [2098_math.rs](2098_math.rs) | Rust 1.75 x64 | math | O(I) input + O(1) arithmetic; O(I) space | AC | 0.046 s | 228 KB | 11294676 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2098_math_optimized.rs](2098_math_optimized.rs) | Rust 1.75 x64 | math | O(I) input + O(1) arithmetic; O(1) space | AC | 0.015 s | 60 KB | 11311232 |
| [2098_math_optimized.java](2098_math_optimized.java) | Java 1.8 | math | O(I) input + O(1) arithmetic; O(1) space | AC | 0.093 s | 904 KB | 11324795 |
| [2098_math_optimized.go](2098_math_optimized.go) | Go 1.14 x64 | math | O(I) input + O(1) arithmetic; O(I) space | AC | 0.015 s | 968 KB | 11344112 |
