# 1785. Naming armies by monster count

[Timus 1785](https://acm.timus.ru/problem.aspx?space=1&num=1785) · difficulty 16 · implementation

Original problem: folklore, from the Ural Regional Team Programming Contest 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A game names the size of an army by a word instead of a number: 1–4
is "few", 5–9 "several", 10–19 "pack", 20–49 "lots", 50–99 "horde",
100–249 "throng", 250–499 "swarm", 500–999 "zounds", and 1000 or more
"legion". Print the word for a given number of monsters.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

n (1 ≤ n ≤ 2000).

## Output

The word for n.

## Checking

Output exactly one lowercase word from the nine listed names. Tests compare tokens exactly and ignore surrounding whitespace; spelling and case matter, and missing or extra tokens fail. The answer is unique, with no numerical tolerance.

## Examples

### Example 1

Input:

```
249
```

Output:

```
throng
```

### Example 2

Input:

```
500
```

Output:

```
zounds
```

## Solution

Keep the nine lower bounds in descending order: 1000, 500, 250, 100, 50, 20, 10, 5, 1. Skip every bound greater than n. The first remaining bound belongs to the unique interval containing n, so its associated word is the answer. Since n≥1, the final bound always matches and the array index stays within 0..8.

There are at most eight skipped bounds and one selected word: O(1) time and O(1) algorithmic state for these fixed nine intervals. Python and Rust read the whole physical input, adding O(I) space in input length I; the optimized Python file also reads the whole input. The Go optimized file instead uses two fixed 4096-byte buffers. These are input-handling distinctions, not a new asymptotic classification algorithm.

Our examples use 249, the last throng, and 500, the first zounds. Every lower endpoint belongs to the larger category: 5 is several, 250 is swarm and 1000 is legion. All n from 1000 through 2000 are legion. An independent ascending interval enumeration checks all 2000 legal values against the actual Python teaching function and the unchanged optimized Python branch program under intercepted I/O/exit; native MAIN/parser executions are checked separately. The fixture suite covers both sides of all eight transitions and both domain endpoints.

## Optimized solutions

All five readable teaching sources remain unchanged. The C++ optimized source keeps the same nine-entry table and replaces iostream with scanf/puts. Java keeps the same table but parses bytes from System.in instead of Scanner.

Go uses descending switch conditions rather than parallel threshold/name arrays. It parses one integer through os.Stdin.Read, writes the chosen word and a newline through os.Stdout.Write, and handles partial writes before reusing its fixed output buffer. Both buffers have 4096 bytes.

Python uses the same descending conditions, flushes stdout and then calls os._exit(0). This avoids normal interpreter finalization; it changes neither O(1) classification nor the nine word spellings, and gives no portable timing guarantee. The existing single optimized file is unchanged.

For the Python pair in the tables, the optimized submission has lower recorded time but higher recorded memory than the basic one. These are observations from two actual runs; they do not establish that the I/O or exit changes caused either difference or guarantee a repeatable speedup.

## Language notes

Every implementation classifies the number using the same nine ranges. Rust already uses one readable implementation for both the basic and fast sets; it does not need a duplicate file. The other optimized versions change how the number is read or the fixed word is written.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1785_implementation.cpp](1785_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 364 KB | 11334960 |
| [1785_implementation.go](1785_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1088 KB | 11334925 |
| [1785_implementation.java](1785_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.125 s | 1576 KB | 11334959 |
| [1785_implementation.py](1785_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.093 s | 432 KB | 11334933 |
| [1785_implementation.rs](1785_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.031 s | 216 KB | 11334958 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1785_implementation_optimized.cpp](1785_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 116 KB | 11303636 |
| [1785_implementation_optimized.java](1785_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.093 s | 340 KB | 11303777 |
| [1785_implementation_optimized.go](1785_implementation_optimized.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 840 KB | 11334926 |
| [1785_implementation_optimized.py](1785_implementation_optimized.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 704 KB | 11327034 |
