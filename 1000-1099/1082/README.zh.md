# 1082. 让快速排序恰好计数给定步数的输入

[Timus 1082](https://acm.timus.ru/problem.aspx?space=1&num=1082) · 难度 127 · constructive

原题作者 Nikita Shamgunov，出自 2001 年 3 月 4 日斯维尔德洛夫斯克州第三届中学生团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定的程序读入 `N` 个整数（`1 ≤ N ≤ 1000`）并用快速排序排序：以区间的第一个元素为基准，两个下标相向移动，
`j` 从右边在元素大于基准时移动，`i` 从左边在元素小于基准时移动，下标未交错时交换（Hoare 划分）。程序统计所有
调用中 `i` 和 `j` 的每一次移动，若总数恰好为 `(N² + 3N − 4)/2` 则获胜。输出 `N` 个绝对值不超过 `10^9` 的整数，
使它获胜。

时间限制：1 秒。内存限制：64 MB。

## 输入

`N`。

## 输出

用空格分隔的 `N` 个整数。

## 评测方式

接受任何满足要求的数。检查程序对输出执行同样的划分，并把计数与 `(N² + 3N − 4)/2` 比较。

## 样例

### 样例 1

输入：

```
3
```

输出：

```
1 2 3
```

## 题解

输出有序的数 `1, 2, …, N`。在长度为 `k`、基准位于左端的有序区间上，`j` 从右端一直走到基准，移动 `k` 次，`i`
移动一次到达基准；两者立即相遇，于是区间分成单独的基准和其余 `k − 1` 个仍然有序的元素。对从 `N` 到 2 的每个 `k`，
计数都是 `k + 1`：

`(N + 1) + N + … + 3 = (N² + 3N − 4)/2`，

正好是目标值。`O(N)`。

设 D 为输出字节数，生成 1..N 用 O(D) 时间。若十进制宽度无界，
D=Theta(N log(N+1))；本题 N<=1000，每数至多四位，故表中 O(N)
使用有界宽度约定。C++ 流式输出只需 O(1) 辅助状态。Go/Rust/Python
基础版存完整连接答案（Go/Rust 还存各部分），Java 存 StringBuilder，
空间 O(N+D)。优化 Go/Rust 保留这些构造。优化 Java 缓冲在此范围
固定，分批 Python 每次至多保留 128 个数的文本。完整输入字节另计。

注意事项：

- 其他顺序会得到其他计数：对 `3 2 1`，程序计数 8 次移动而不是 7 次，因为交换改变了区间的划分方式；
- `N = 1` 时程序什么也不计数，目标值也是 0。

检查程序用显式栈模拟划分并比较计数。

## 优化解法

`1082_constructive_optimized.java`. 保留使快速排序达到所需最坏情形的递增 1..N 构造。用复用数位数组和 4096 字节输出缓冲逐数输出，不建立完整 StringBuilder。工作量与输出数位数成正比，O(N log N)；辅助输出空间固定。保留构造证明和教学源代码。

精确源代码 Java 1.8 Accepted #11327337：0.078 s / 336 KB。2026-11-20 保存的编译器组比较：时间 1/165、内存 1/165。低于 1024 KB 时严格收录只看时间：前十或前 15%，相同指标共享名次，百分比名额向上取整。当前仅按时间的条件已满足；不另设语言目标，表行保持无星号。此前记录的优化运行 #11304423 为 0.109 s / 364 KB，是独立历史指标对，并非本源代码的当前测量。保留教学版不变。

- `1082_constructive_optimized.java`: 0.078 s / 336 KB; 保留教学基础版 `1082_constructive.java`: 0.093 s / 1592 KB.

Python 优化版输出同一有序序列，每批最多 128 个数，从而限制临时字符串的大小。

### 实测改进

以下是相对保留基础版的测量变化，不是改善 30% 的独立准入规则。
当前采用统一[排名标准](../../RATING_CRITERIA.md)：低于 1 MiB
只看时间，不另设语言第一名目标。旧运行的配对测量和收益仍是
历史证据；教学源码保留。

- Python 历史快照 2026-11-16：优化 440 KB / 0.078 s，对比基础
  452 KB / 0.062 s；保存的时间/内存名次为 4/45、12/45，基础内存
  第 15/45。原前 30% 解释已过时。当前缓存确认两个 Python 源码
  低于 1 MiB，仅按时间名次合格；这里不刷新历史名次。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1082_constructive_optimized.rs`. 保留原有算法及整数类型，直接转换十进制词元，避免通用字符串解析。负数按负值累积，因此最小有符号整数也不会在取绝对值时溢出。输入存储和算法复杂度不变。

Accepted #11328494 (Rust 1.75 x64): **0.031 s / 288 KB**. 历史对照: `1082_constructive.rs` (Rust 1.75 x64) — 0.046 s / 252 KB (#11279020).

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

Go 仍逐数用 strconv.Itoa，并用 strings.Join 连接整个 parts 切片。
专用 fastPrint 接收这一个字符串，再加入复用缓冲；它不直接把
输出整数转为数字，也不逐个流式输出。输入转换另行专用化。所有
版本构造相同的递增序列。

Accepted #11328879 (Go 1.14 x64): **0.015 s / 924 KB**. 历史对照: `1082_constructive.go` (Go 1.14 x64) — 0.031 s / 1116 KB (#11279017).

## 各语言说明

在 2026-10-31 的排名快照中，下列基础实现已达到时间和内存目标。保留现有基础解法文件；这些语言无需额外实现即可满足排名目标。

- [1082_constructive.cpp](1082_constructive.cpp).

- 各语言都输出用空格连接的 `1 … N`。

## 题解代码

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1082_constructive.cpp](1082_constructive.cpp) | G++ 13.2 x64 | constructive | O(N) | AC | 0.015 s | 128 KB | 11279016 |
| [1082_constructive.go](1082_constructive.go) | Go 1.14 x64 | constructive | O(N) | AC | 0.031 s | 1116 KB | 11279017 |
| [1082_constructive.java](1082_constructive.java) | Java 1.8 | constructive | O(N) | AC | 0.093 s | 1592 KB | 11279019 |
| [1082_constructive.py](1082_constructive.py) | Python 3.12 x64 | constructive | O(N) | AC | 0.062 s | 452 KB | 11279018 |
| [1082_constructive.rs](1082_constructive.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.046 s | 252 KB | 11279020 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1082_constructive_optimized.java](1082_constructive_optimized.java) | Java 1.8 | constructive | O(N log N) time; O(1) auxiliary space | AC | 0.078 s | 336 KB | 11327337 |
| [1082_constructive_optimized.py](1082_constructive_optimized.py) | Python 3.12 x64 | constructive | O(N) | AC | 0.078 s | 440 KB | 11307455 |
| [1082_constructive_optimized.rs](1082_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.031 s | 288 KB | 11328494 |
| [1082_constructive_parsing_optimized.go](1082_constructive_parsing_optimized.go) | Go 1.14 x64 | constructive, parsing | O(N) | AC | 0.015 s | 924 KB | 11328879 |
