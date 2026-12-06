# 1180. Who wins when stones are taken in powers of two

[Timus 1180](https://acm.timus.ru/problem.aspx?space=1&num=1180) · difficulty 89 · games

Original problem by Dmitry Filimonenkov, from the Third USU Personal Programming Contest, Ekaterinburg, February 16, 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `1 ≤ N ≤ 10²⁵⁰` stones. Two players take turns removing a power of
two (1, 2, 4, 8, …) stones; whoever takes the last stone wins. Say who
wins with best play, and if it is the first player, the smallest number
of stones the first move can take and still win.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`, a positive decimal integer, 1<=N<=10²⁵⁰, on one line. Its
representation has at most 251 digits; the numerical upper bound
still applies, so arbitrary 251-digit values are not permitted.

## Output

Print the winner (`1` or `2`) on the first line. Only when the first player
wins, print the smallest winning first move on the second line.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
25
```

Output:

```
1
1
```

## Solution

No power of two is divisible by 3, so from a multiple of 3 every move
leaves a pile that is not a multiple of 3. From any other pile, taking 1
or 2 stones, the remainder modulo 3, leaves a multiple of 3. Zero is a
multiple of 3, so the player who always leaves a multiple of 3 takes the
last stone. The second player wins exactly when `N` is divisible by 3;
otherwise the first player wins, and the smallest winning move is
`N mod 3`, because no move of 1 or 2 other than that one leaves a
multiple of 3. `N mod 3` is the digit sum modulo 3. `O(digits)`.

Let D be the number of decimal digits. All simple versions keep
the digit string, hence O(D) input storage and O(1) running state;
Java also makes a character-array copy, still O(D). C++/Java and
Rust streaming variants keep O(1) state with bounded runtime I/O
buffers. The Python byte-sum variant still retains its input bytes:
O(D) on the stated single-number line, or O(I) if extra whitespace
in I input bytes is counted. All variants take O(D) digit work;
reading additional input whitespace costs O(I). No full big-integer
conversion is needed. The largest full digit sum is at most
9·251=2259, so the native accumulators cannot overflow.

Pitfalls:

- `N` has up to 251 digits, so a 64-bit integer is insufficient;
- the winning move must be the smallest one, and both 1 and 2 are powers
  of two, so the remainder itself is it.

The answers were checked against a direct game search for every `N` up to
399.

## Optimized solutions

The C++/Java streaming variants sum digits as they read them with getchar/System.in.read and emit the short answer without storing the number string. They retain bounded I/O buffers and O(1) algorithmic state. The readable string-based versions remain available.

Python sums the digit byte codes directly: ASCII zero is 48, divisible by three, so the remainder is unchanged. The byte string is still stored: O(D) time and O(D) input storage. It flushes stdout before os._exit(0), skipping normal interpreter finalization; any runtime benefit depends on the interpreter and judge.

Rust updates the remainder for each incoming digit through C runtime I/O without retaining an input String or building an output String. It takes O(D) time and O(1) auxiliary state.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md) and source-bound evidence in the tables. The Python alternatives use different interpreters, so their measurements do not isolate interpreter-exit costs. Streaming changes storage, not the modulo-three game classification. Each language needs one qualifying implementation; a distinct optional alternative can remain starred. Simple versions remain available.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1180_games.cpp](1180_games.cpp) | G++ 13.2 x64 | games | O(digits) | AC | 0.015 s | 384 KB | 11283296 |
| [1180_games.go](1180_games.go) | Go 1.14 x64 | games | O(digits) | AC | 0.015 s | 1104 KB | 11283304 |
| [1180_games.java](1180_games.java) | Java 1.8 | games | O(digits) | AC | 0.125 s | 1568 KB | 11283311 |
| [1180_games.py](1180_games.py) | Python 3.12 x64 | games | O(digits) | AC | 0.078 s | 400 KB | 11283308 |
| [1180_games.rs](1180_games.rs) | Rust 1.75 x64 | games | O(digits) | AC | 0.015 s | 212 KB | 11283312 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1180_games_optimized.cpp](1180_games_optimized.cpp) \* | G++ 13.2 x64 | games | O(digits) | AC | 0.031 s | 88 KB | 11303574 |
| [1180_games_optimized.java](1180_games_optimized.java) | Java 1.8 | games | O(digits) | AC | 0.093 s | 328 KB | 11303452 |
| [1180_games_optimized.py](1180_games_optimized.py) \* | PyPy 3.10 x64 | games | O(D) | AC | 0.125 s | 236 KB | 11324925 |
| [1180_games_optimized.rs](1180_games_optimized.rs) | Rust 1.75 x64 | games | O(D) | AC | 0.031 s | 56 KB | 11325088 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
