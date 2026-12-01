# 2142. Paying red, blue and any mana with dual lands

[Timus 2142](https://acm.timus.ru/problem.aspx?space=1&num=2142) · difficulty 127 · greedy

Original problem by Valentin Zuev, from the Ural Team Programming Contest 2019.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are A red lands, B blue lands and C dual lands; each gives one
mana, and a dual land gives red or blue as chosen. A spell needs X red
mana, Y blue mana and Z more of any color. Decide whether the lands are
enough. The limits are 1 second and 256 MB.

## Input

First line:three INTEGERS A,B,C; second line:three INTEGERS X,Y,Z. Every value is in 0..10⁹ inclusive. Each land supplies at most one mana, and different dual lands may choose different colors.

## Output

"It is a kind of magic" if the spell can be paid, otherwise "There are
no miracles in life".

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
2 1 3
3 2 1
```

Output:

```
It is a kind of magic
```

### Example 2

Input:

```
2 1 2
3 1 2
```

Output:

```
There are no miracles in life
```

## Solution

Red lands should pay for red mana and blue lands for blue mana first,
since any land can pay the any-color part. What they leave unpaid,
max(0, X − A) + max(0, Y − B), has to come from the dual lands. After
that every remaining land of any kind can pay for the Z mana of any
color, so the second condition is A + B + C ≥ X + Y + Z. Both together
are necessary and sufficient. The sums reach 3 · 10⁹, beyond signed 32-bit
integers.

In own example 1, two dual lands cover one red and one blue deficit; the remaining land covers Z=1, exactly six mana in total. In example 2, red can be covered with one dual land, but total lands 5 cannot pay total cost 6. Covering both colors alone is insufficient.

Six values bounded by 10⁹ make the arithmetic O(1) time/words. With I input bytes, complete programs take O(I+1), as in the tables; canonical two-line input is at most 66 bytes. C++/Go/Java stream with bounded buffers under these fixed token widths; optimized Go uses 4096-byte input AND output arrays. Simple Python temporarily holds each input line, O(W) peak for longest line W. Both Rust sources retain the complete String, O(I) bytes; optimized Python reads/splits the complete input, O(I) peak. These bounds become O(1) for canonical legal fields. Sums reach 3·10⁹, beyond SIGNED 32-bit range; native long long/int64/long/i64 and Python exact integers are safe.

## Optimized solutions

All nine Accepted source files remain byte-for-byte unchanged, with five simple implementations preserved. Go optimized uses its actual portable os.Stdin.Read/os.Stdout.Write, two 4096-byte arrays and direct decimal parsing; output retries partial writes before resetting the buffer. Compared with Go basic:0.031 s/1088 KB →0.031 s/840 KB.

The optimized [Java source](2142_greedy_optimized.java) reads six nonnegative values directly from System.in instead of Scanner, and keeps long arithmetic. Its paired measurements are 0.125 s/1560 KB →0.109 s/364 KB (12.80% time and 76.67% memory reduction). They are observations, not a separate resource-improvement admission rule or proof about all runtimes.

Python optimized reads all input, prints, explicitly flushes STDOUT and calls os._exit(0). Its own Accepted#11324931 is PyPy 3.10:0.125 s/208 KB; the basic CPython 3.12 file is 0.078 s/416 KB. This is a cross-interpreter comparison, not evidence that the exit change accelerates the program. The basic is faster in these saved runs and already covers Python. Rust optimized converts decimal tokens directly into i64; the generic signed branch exists but legal input is nonnegative. Both versions retain full input. Rust paired observations:#11304056 at 0.046 s/228 KB →#11328634 at 0.015 s/196 KB. Distinct implementations remain available; the below-target PyPy star is retained.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md):ordinary top 10 OR top 15% for all families, ties sharing ranks and percentages rounded up. With EXACT-compiler 1–10 foreign entries, reference 1/2/3 plus 15% and at least one displayed tick REPLACES ranks. OUR memory<1024 KB waives memory; otherwise BOTH metrics apply. Exclude our author and foreign times below 0.015 s BEFORE selecting a cohort; floor only our faster times. The November 18 snapshot is dated evidence, with no separate first-place,30%-gain or ID/date rule.

Current C++ basic 124 KB passes time 1/160. Go has ELEVEN exact 1.14 rivals, so ordinary ranks apply:optimized 840 KB passes time 5/12; basic 1088 KB has time 5/12 but memory 11/12 and fails BOTH. Java optimized 364 KB passes time 3/69; basic 1560 KB has time 13/69 and memory 15/69 and remains for teaching. Python basic 416 KB passes time 5/79; starred PyPy 208 KB fails time 66/79 even though memory 1/79. Memory alone cannot admit it. Rust has TWO exact 1.75 rivals:SECOND#11187932 at 0.015 s/476 KB gives time cap 0.031 s. Both our memories are below 1024 KB; optimized 0.015 passes, basic 0.046 fails time. Thus C++ andPython basics already cover their fast sets without duplicates; Go/Java/Rust have distinct qualifying optimized sources. No empty-cohort exception or new manual review is needed.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2142_greedy.cpp](2142_greedy.cpp) | G++ 13.2 x64 | greedy | O(I+1) | AC | 0.015 s | 124 KB | 11294928 |
| [2142_greedy.go](2142_greedy.go) | Go 1.14 x64 | greedy | O(I+1) | AC | 0.031 s | 1088 KB | 11294929 |
| [2142_greedy.java](2142_greedy.java) | Java 1.8 | greedy | O(I+1) | AC | 0.125 s | 1560 KB | 11304055 |
| [2142_greedy.py](2142_greedy.py) | Python 3.12 x64 | greedy | O(I+1) | AC | 0.078 s | 416 KB | 11294930 |
| [2142_greedy.rs](2142_greedy.rs) | Rust 1.75 x64 | greedy | O(I+1) | AC | 0.046 s | 228 KB | 11304056 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2142_greedy_optimized.java](2142_greedy_optimized.java) | Java 1.8 | greedy | O(I+1) | AC | 0.109 s | 364 KB | 11304424 |
| [2142_greedy_optimized.go](2142_greedy_optimized.go) | Go 1.14 x64 | greedy | O(I+1) | AC | 0.031 s | 840 KB | 11328343 |
| [2142_greedy_optimized.py](2142_greedy_optimized.py) \* | PyPy 3.10 x64 | greedy | O(I+1) | AC | 0.125 s | 208 KB | 11324931 |
| [2142_greedy_optimized.rs](2142_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(I+1) | AC | 0.015 s | 196 KB | 11328634 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
