# 1082. 让快速排序恰好计数给定步数的输入

[Timus 1082](https://acm.timus.ru/problem.aspx?space=1&num=1082) · 难度 127 · constructive

原题作者 Nikita Shamgunov，出自 2001 年 3 月 4 日斯维尔德洛夫斯克州第三届中学生团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定程序读取 `N` 个整数（`1 ≤ N ≤ 1000`），按下面的规则执行计数快速排序。`i` 或 `j` 每移动一次都加一，包括每轮扫描的首次移动。空区间或单元素区间贡献零。基准是区间首元素；只在 `i < j` 时交换，否则以 `j` 为界递归。输出 `N` 个绝对值不超过 `10^9` 的整数，使总计数恰为 `(N² + 3N − 4)/2`。

```text
Q(l, r):
    if l >= r: return 0
    x = A[l]; i = l - 1; j = r + 1; c = 0
    repeat:
        repeat: j -= 1; c += 1
        until A[j] <= x
        repeat: i += 1; c += 1
        until A[i] >= x
        if i >= j: break
        swap(A[i], A[j])
    return c + Q(l, j) + Q(j + 1, r)
```

时间限制：1 秒。内存限制：64 MB。

## 输入

`N`。

## 输出

用空格分隔的 `N` 个整数。

## 评测方式

接受任何满足要求的序列。检查器要求恰好 N 个整数位于同一物理行，允许末尾换行。它对候选数组执行同样的划分，并把移动次数与 `(N² + 3N − 4)/2` 比较。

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

C++流式输出递增序列，辅助空间O(1)。Go、Rust和Python基础版保存拼接答案，Java保存StringBuilder，计D字节输出时空间O(N+D)。剩余Go/Rust替代版仍保留这些结构，Java使用有界输出缓冲。N<=1000使每数至多四位：有界宽度下时间O(N)，按输出字节计为O(D)。

注意事项：

- 其他顺序会得到其他计数：对 `3 2 1`，程序计数 8 次移动而不是 7 次，因为交换改变了区间的划分方式；
- `N = 1` 时程序什么也不计数，目标值也是 0。

检查程序用显式栈模拟划分并比较计数。

## 优化解法

Java 优化版. 保留通过极度不平衡划分得到所需精确计数的递增 1..N 构造。用复用数位数组和 4096 字节输出缓冲逐数输出，不建立完整 StringBuilder。工作量与输出数位数成正比，O(N log N)；辅助输出空间固定。保留构造证明和教学源代码。

精确源代码 Java 1.8 Accepted ：0.078 s / 336 KB。2026-11-20 保存的编译器组比较：时间 1/165、内存 1/165。低于 1024 KB 时严格收录只看时间：前十或前 15%，相同指标共享名次，百分比名额向上取整。当前仅按时间的条件已满足；不另设语言目标，表行保持无星号。此前记录的优化运行  为 0.109 s / 364 KB，是独立历史指标对，并非本源代码的当前测量。保留教学版不变。

- Java 优化版: 0.078 s / 336 KB; 保留教学基础版 Java 基础版: 0.093 s / 1592 KB.

### 实测改进

以下是相对保留基础版的测量变化， 当前采用统一[排名标准](../../RATING_CRITERIA.md)：低于 1 MiB 只看时间，不另设语言第一名目标。旧运行的配对测量和收益仍是 历史证据；教学源码保留。

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

Rust 优化版. 保留原有算法及整数类型，直接转换十进制词元，避免通用字符串解析。负数直接按负值累积，避免构造最小有符号整数无法表示的正绝对值。输入存储和算法复杂度不变。

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

Go 仍逐数用 strconv.Itoa，并用 strings.Join 连接整个 parts 切片。
专用 fastPrint 接收这一个字符串，再加入复用缓冲；它不直接把
输出整数转为数字，也不逐个流式输出。输入转换另行专用化。所有
版本构造相同的递增序列。

Rust 成对记录显示时间少一个刻度而内存更高。差异仅是解析唯一的正整数输入，最多四位；保留输入、输出向量及拼接输出均未改变。这些成对观察不能证明普遍或渐近加速。

## 各语言说明

在 2026-10-31 的排名快照中，下列基础实现已达到时间和内存目标。保留现有基础解法文件；这些语言无需额外实现即可满足排名目标。

- C++ 基础版.

- 各语言都输出用空格连接的 `1 … N`。

表格角色遵循[实现规则](../../IMPLEMENTATION_POLICY.md)。基础表保留易读实现与有用的不同算法；达标基础版已覆盖对应语言。单独优化行先按记录时间、同时间再按更小内存选择。历史调优文件名不改变当前表格角色。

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
| [1082_constructive_optimized.rs](1082_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.031 s | 288 KB | 11328494 |
| [1082_constructive_parsing_optimized.go](1082_constructive_parsing_optimized.go) | Go 1.14 x64 | constructive, parsing | O(N) | AC | 0.015 s | 924 KB | 11328879 |
