# 2012. Finishing Twelve Tasks Before the Deadline

[Timus 2012](https://acm.timus.ru/problem.aspx?space=1&num=2012) · difficulty 17 · math

Original problem by Alexander Ipatov, prepared by Olga Soboleva, from the NEERC 2014 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

A five-hour session contains twelve tasks. Exactly `f` tasks are
completed during the first hour. Even if this work ends earlier, the
next task starts only after that whole hour. Each remaining task takes
exactly 45 minutes, and tasks are done sequentially. Decide whether all
twelve finish by the end of the session.

## Input

A single integer `f`, `1 ≤ f ≤ 11`. Time limit 1 second, memory 64 MB.

## Output

Print uppercase `YES` if the plan finishes on time; otherwise print
`NO`. The unique answer is compared token by token.

## Checking

Outputs are compared token by token.

## Examples

```
8
```

```
YES
```

```
6
```

```
NO
```

Our examples use f=8 and f=6. Eight completed tasks leave four, finishing at 60+45+45+45+45=240 minutes, within 300. Six leave six, finishing at minute 330, so the answer is NO. The test suite independently checks each legal f from 1 through 11 exactly once.

## Solution

The first hour takes 60 minutes, and the 12 − f remaining tasks take
45 minutes each, one after another. The plan fits when
60 + 45 · (12 − f) ≤ 300, that is when f ≥ 7. `O(1)`.

Pitfall: the remaining tasks start only after the whole first hour, even
if the first f are done earlier.

## Optimized solutions

`2012_math_optimized.py`. Keep the exact constant-time test 60+(12−F)*45<=300. Convert the decimal text read from sys.stdin.buffer into one integer, print the same YES/NO, explicitly flush, then call os._exit(0) to skip interpreter teardown. The paired Accepted times below are individual observations separated by one displayed tick; they do not establish a repeatable causal speedup. This is an I/O/exit change, not a new mathematical shortcut. The current revision adds only a comment explaining flush-before-exit; the executable code and teaching source remain unchanged.

Historical exact-source CPython 3.12 x64 Accepted #11327060: 0.062 s / 592 KB. The saved 20 November 2026 current Python-family cohort gives time rank 13/812 and memory 707/812; below 1024 KB only time is required, and rank 13 meets the top-15% limit of 122. The comment-only revision now needs a fresh Accepted. This paragraph and table preserve the previous bytes’ measurements; they are not a receipt for the revised file.

- `2012_math_optimized.py`: 0.062 s / 592 KB; retained teaching base `2012_math.py` (Python 3.12 x64): 0.078 s / 348 KB; time change -20.5%; memory change +70.1%.

The optimized C++ and Java solutions check the same inequality. C++
reads with `scanf` and prints with `puts` instead of `iostream`: 116 KB
instead of 380 KB, with the same time. Java parses the number by hand
from `System.in` instead of using `Scanner`: 0.078 s instead of 0.125 s
and 432 KB instead of 1532 KB.

The optimized Rust solution writes the answer as bytes in one call
instead of using `println!`: 0.015 s instead of 0.046 s and 220 KB
instead of 236 KB.

## Language notes

All files check the same inequality. The shared [rating criteria](../../RATING_CRITERIA.md) apply to all families: ordinary top ten or top 15%, with the specified reference/tick override for 1–10 exact-compiler rivals, and time alone when our memory is below 1024 KB. Exclude foreign times below 0.015 s before counting or cohort selection; floor only our own faster times. Retain meaningful correct simple versions.

Go’s optimized file uses a 64-byte bufio.Reader and direct decimal-byte parsing instead of fmt.Fscan. Historical optimized Accepted #11301767 (0.015 s / 904 KB) is paired with simple #11292501 (0.015 s / 1080 KB); these are observed costs, not evidence of a speedup. The current source adds only a comment explaining that parser choice and needs its own Accepted. The old Python and Go table rows remain historical until the final commented bytes receive new receipts.

The mathematical work and numeric state are O(1). Parsing still costs O(I) for I input bytes; Python reads the whole byte string and Rust the whole String, so whitespace padding can make retained text O(I). C++/Java/Go formatted or byte readers process the same bounded decimal f. Do not combine one submission’s time with another submission’s memory.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2012_math.cpp](2012_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 380 KB | 11292500 |
| [2012_math.go](2012_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1080 KB | 11292501 |
| [2012_math.java](2012_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1532 KB | 11303528 |
| [2012_math.py](2012_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 348 KB | 11292502 |
| [2012_math.rs](2012_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 236 KB | 11292505 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2012_math_optimized.cpp](2012_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 116 KB | 11303657 |
| [2012_math_optimized.java](2012_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 432 KB | 11303529 |
| [2012_math_optimized.rs](2012_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 220 KB | 11303792 |
| [2012_math_optimized.go](2012_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 892 KB | 11333014 |
| [2012_math_optimized.py](2012_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 584 KB | 11333472 |
