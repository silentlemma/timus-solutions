# 1785. Naming armies by monster count

[Timus 1785](https://acm.timus.ru/problem.aspx?space=1&num=1785) · difficulty 16 · implementation

Original problem: folklore, from the Ural Regional Team Programming Contest 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current Accepted receipts.** These revised files now have their own source-matched Accepted: `1785_implementation.cpp` — #11334960, 0.015 s / 364 KB; `1785_implementation.go` — #11334925, 0.031 s / 1088 KB; `1785_implementation.java` — #11334959, 0.125 s / 1576 KB; `1785_implementation.py` — #11334933, 0.093 s / 432 KB; `1785_implementation.rs` — #11334958, 0.031 s / 216 KB; `1785_implementation_optimized.go` — #11334926, 0.031 s / 840 KB. The tables use the time and memory from each single listed submission. Comparisons and rank observations labelled historical below refer to earlier receipts and do not override the current tables. Readable basic versions remain.

**Current rating check (saved cohorts).** Covered language families: cpp, go, java, python, rust. Memory below 1024 KB is ignored; at or above 1024 KB both time and memory are checked. Basic teaching versions are retained regardless of speed when another source covers the language.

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

**Historical measurements.** All five readable teaching sources remain unchanged. The C++ optimized source keeps the same nine-entry table and replaces iostream with scanf/puts: Accepted #11303636 is 0.015 s / 116 KB versus base #11303506 at 0.015 s / 376 KB. Java keeps the same table but parses bytes from System.in instead of Scanner: #11303777 is 0.093 s / 340 KB versus #11303507 at 0.125 s / 1600 KB.

**Historical measurements.** Go uses descending switch conditions rather than parallel threshold/name arrays. It parses one integer through os.Stdin.Read, writes the chosen word and a newline through os.Stdout.Write, and handles partial writes before reusing its fixed output buffer. Both buffers have 4096 bytes. Exact-source Accepted #11328304 is 0.015 s / 820 KB versus base #11289797 at 0.031 s / 1080 KB.

**Historical measurements.** Python uses the same descending conditions, flushes stdout and then calls os._exit(0). This avoids normal interpreter finalization; it changes neither O(1) classification nor the nine word spellings, and gives no portable timing guarantee. The existing single optimized file is unchanged. Its selected CPython 3.12 Accepted #11327034 is 0.078 s / 704 KB versus base #11289798 at 0.093 s / 424 KB: faster, but more memory. Its distinct historical PyPy 3.10 Accepted #11325075 is 0.14 s / 196 KB: slower, but less memory than that base. Keep these time/memory pairs separate; the selected table row is CPython, not the earlier PyPy run.

## Language notes

The current [criteria](../../RATING_CRITERIA.md) use top 10 OR top 15% for every language family, and time alone when our submission uses less than 1024 KB. With 1–10 foreign entries on the exact compiler, use the prescribed sparse reference and the larger of the relative allowance and one displayed time tick. Foreign times below 0.015 s are excluded. There is no separate first-place target, retained-star target or 30% improvement admission rule.

**Historical measurements.** In the saved cohorts, C++ has 502 peers and both sources have time rank 1/503. Go has 20 peers: optimized time rank 1/21 passes; the preserved teaching base fails memory (20/21) and is not required for fast coverage. Java has 1297 peers: optimized time rank 14/1298 passes top 15%; its base fails both metrics. Python has 581 previous-family peers (523 CPython, 58 PyPy); selected CPython time rank 18/582 passes top 15%, while the base rank 248/582 does not. These are family ranks, not a claim of 581 exact CPython peers. The 704 KB optimized Python memory rank 494/582 is ignored by the sub-1024 KB rule; no asterisk is warranted. Historical PyPy ranks 566/582 in time and 2/582 in memory describe that older paired run only.

Rust has four exact-compiler peers. The third reference #11188401 is 0.015 s / 456 KB, giving a 0.031 s effective time limit after the one-tick allowance. The single Rust source, #11334958 at 0.031 s / 216 KB, passes time alone and serves as both readable and fast coverage; it needs no duplicate optimized file. Cohort snapshots are cached observations, not live rankings or changes to the Accepted measurements.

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
