# 1601. AntiCAPS

[Timus 1601](https://acm.timus.ru/problem.aspx?space=1&num=1601) · difficulty 92 · implementation

Original problem by Denis Musin, from the Ninth Ural State University Open Personal Contest, March 1, 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Convert an uppercase message of at most 10000 characters to sentence case. The input alphabet is exactly uppercase Latin letters `A`–`Z`, spaces, line breaks and the punctuation `. , - : ! ?`. A sentence ends at `.`, `!` or `?`. Keep its first letter uppercase and make its remaining letters lowercase; copy every nonletter unchanged. Leading punctuation or whitespace does not consume the pending first letter, and a newline does not start a sentence.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

Read the entire message through end of file, including spaces and line breaks. The total length is at most 10000 characters. Digits, lowercase input and other alphabets are outside the stated input alphabet.

## Output

Print the transformed message with its original punctuation, spaces and line breaks.

## Checking

Repository `exact` mode compares the whole output after stripping trailing whitespace only. Leading and internal whitespace, punctuation and letter case remain significant. The implementations preserve all nonletter bytes; independent validation additionally compares raw output bytes, including trailing whitespace and whether the final newline exists.

## Examples

### Example 1

Input:

```
READY,
SET?  GO-GO: NOW!
```

Output:

```
Ready,
set?  Go-go: now!
```

The line break continues the first sentence. `?` starts a new one; the dash and colon do not. The previous published example remains as test 08.

## Solution

Scan the message with one Boolean: whether a sentence still needs its first letter. Initially it does. On an uppercase letter, retain it when the flag is set, otherwise add the ASCII difference between lowercase and uppercase; then clear the flag. A terminal mark sets the flag, while every other byte leaves it unchanged. Copy or write each byte. By induction over the processed prefix, the flag records exactly whether a letter has appeared since the last terminal mark, proving that precisely the first letter remains uppercase. Consecutive terminal marks need no counter: the pending state simply stays set.

Let n be the number of input bytes; the stated alphabet is ASCII, so byte and character counts coincide. Time is O(n), which is optimal for reading and writing the message. The state machine itself uses O(1) space. C++ streams `getchar`/`putchar` with fixed stdio buffers, so its auxiliary space is O(1). Go and Rust read all bytes and mutate their byte slice/vector, using O(n). Java retains the growing `ByteArrayOutputStream`, its copied final byte array and a fixed 16384-byte chunk, for O(n) space. Python retains a bytearray and transient input/output byte copies, also O(n). No implementation splits into words or stores a separate list of sentences.

Pitfalls: a newline does not reset the flag; commas, dashes and colons do not end a sentence; a terminal mark can be adjacent to a letter; punctuation or blank lines before the first word must remain unchanged. Test 10 reaches the length bound without adding a newline.

## Language notes

All five distinct source files implement this linear state machine and already satisfy the shared [rating criteria](../../RATING_CRITERIA.md); one combined teaching/fast file per language is sufficient. Their own Accepted receipts are shown below, verified against downloaded bytes. All five use less than 1024 KB, so the current numerical assessment uses time only. Byte input avoids Unicode case conversion or whitespace reconstruction. The C++ stream and the four whole-message buffers have the storage differences described above. Meaningful comments and every solution byte are unchanged.

## Solutions

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------| --- |
| [1601_implementation.cpp](1601_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 88 KB | 11288110 |
| [1601_implementation.go](1601_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 936 KB | 11288111 |
| [1601_implementation.java](1601_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 432 KB | 11288114 |
| [1601_implementation.py](1601_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 436 KB | 11288112 |
| [1601_implementation.rs](1601_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 236 KB | 11288115 |
