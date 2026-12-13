# 2012. Finishing Twelve Tasks Before the Deadline

[Timus 2012](https://acm.timus.ru/problem.aspx?space=1&num=2012) · difficulty 17 · math

Original problem by Alexander Ipatov, prepared by Olga Soboleva, from the NEERC 2014 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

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

**Python.** Keep the exact constant-time test 60+(12−F)*45<=300. Convert the decimal text read from sys.stdin.buffer into one integer, print the same YES/NO, explicitly flush stdout, then call os._exit(0) to skip interpreter teardown. This changes input/output and shutdown, not the mathematical algorithm, and does not guarantee a portable speedup.

The optimized C++ and Java solutions check the same inequality. C++ reads with `scanf` and prints with `puts` instead of `iostream`. Java parses the number by hand from `System.in` instead of using `Scanner`.

The optimized Rust solution writes the answer as bytes in one call instead of using `println!`.

For the Python pair in the tables, the optimized submission has lower recorded time but higher recorded memory than the basic one. These are observations from two actual runs; they do not establish that the I/O or exit changes caused either difference or guarantee a repeatable speedup.

## Language notes

Go's optimized file uses a 64-byte bufio.Reader and direct decimal-byte parsing instead of fmt.Fscan.

The mathematical work and numeric state are O(1). Parsing still costs O(I) for I input bytes; Python reads the whole byte string and Rust the whole String, so whitespace padding can make retained text O(I). C++/Java/Go formatted or byte readers process the same bounded decimal f.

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
| [2012_math_optimized.cpp](2012_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 104 KB | 11334952 |
| [2012_math_optimized.java](2012_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 432 KB | 11303529 |
| [2012_math_optimized.rs](2012_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 220 KB | 11303792 |
| [2012_math_optimized.go](2012_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 892 KB | 11333014 |
| [2012_math_optimized.py](2012_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 584 KB | 11333472 |
