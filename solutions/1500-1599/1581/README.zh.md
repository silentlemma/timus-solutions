# 1581. 相同数字段的描述

[Timus 1581](https://acm.timus.ru/problem.aspx?space=1&num=1581) · 难度 41 · implementation

原题作者 Alex Samsonov，出自 2007 年 10 月第十四届斯维尔德洛夫斯克州中学生团体程序设计公开赛（USU Junior Contest）。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一个由 1 ≤ N ≤ 1000 个 1 到 10 之间的数组成的序列按“段”口述：对每一段相等的数，先说有几个，再说是哪个数。输出口述
出来的数。

时间限制：1 秒。内存限制：64 MB。

## 输入

第一行是 N。第二行包含用空格分隔的全部 N 个整数。

## 输出

各段的长度和值，按顺序在一行中输出。

## 评测方式

仓库仅去掉末尾空白后比较完整输出。在一行按序输出各段长度/值，以单空格分隔。前导空白、内部间隔变化、缺少数对及多余词元仍有意义。

## 样例

### 样例 1

输入:

```
9
10 10 1 1 1 10 2 2 10
```

输出:

```
2 10 3 1 1 10 2 2 1 10
```

## 解法

遍历这些数，把它们切成相等值的极大段；对每一段输出其长度，再输出其值。`O(N)`。

注意事项：

- 一段可能就是整个序列，长达 1000（测试 05）；
- 相同数值之间至少有一个不同数值时，才形成不同的连续段（测试 04）；
- 10 是一个数，所以要按数读入，而不是按字符。

所有教学文件保存O(N)个数。C++直接输出，Go/Java/Python/Rust另收集O(N)答案数据，Python/Rust整段读取另保留O(I)输入。Python一次list(run)物化一段，至多N项。流式Java/Rust有O(1)数值状态；Java仍积累O(N)答案字符及固定1024字节输入缓冲，Rust用固定1024字节BufWriter流式输出。独立Go快速解析版仍保存O(N)数字及输出字符串，8192字节补充输入缓冲不使总内存恒定。各版处理O(N)，另有O(I)输入扫描。

基础流式 Rust 变体解析锁定输入的字节并通过 BufWriter 写出，不保存完整序列。其记录比基础 Rust 使用更少内存、更多时间，因此仍属于基础替代实现。

## 优化解法

优化 Java 通过 1024 字节输入缓冲解析连续段，不保存完整序列，在 StringBuilder 中累计格式化答案。优化 Go 专门处理整数解析和输出，仍保留数字与答案集合。两者记录的时间和内存都低于教学版；这不能证明可移植的加速。

## 各语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)：五个语言族均为前十或前 15%，内存低于 1024 KB 时仅比较时间。同一编译器有 1–10 个合格对手时，以第一/第二/第三参考及 15% 容差替代排名，时间至少允许一个显示刻度。对手低于 0.015 s 的运行在选择样本前排除；候选本身低于 0.015 s 则按 0.015 s 比较。并列共享名次。

简单 C++、Go、Python 和 Rust 已提供合格覆盖；Java 使用独立流式版本。Go 替代版专门处理整数解析和字符串输出，但仍保留通常的数字与输出集合。两份 Rust 均满足适用的时间标准；仅内存差异不能证明计算更快。

表格角色遵循[实现规则](../../IMPLEMENTATION_POLICY.md)。基础表保留易读实现与有用的不同算法；达标基础版已覆盖对应语言。单独优化行先按记录时间、同时间再按更小内存选择。历史调优文件名不改变当前表格角色。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|---|---|---|---|---|---|---|---|
| [1581_implementation.cpp](1581_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 196 KB | 11287897 |
| [1581_implementation.go](1581_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.031 s | 1268 KB | 11287898 |
| [1581_implementation.java](1581_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.125 s | 2404 KB | 11287900 |
| [1581_implementation.py](1581_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 372 KB | 11303372 |
| [1581_implementation.rs](1581_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 308 KB | 11303373 |
| [1581_implementation_parsing.rs](1581_implementation_parsing.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.031 s | 208 KB | 11303625 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|---|---|---|---|---|---|---|---|
| [1581_implementation_optimized.java](1581_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 436 KB | 11303624 |
| [1581_implementation_parsing_optimized.go](1581_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(N) | AC | 0.015 s | 1044 KB | 11328906 |
