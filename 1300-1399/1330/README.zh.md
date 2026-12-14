# 1330. 用前缀和回答区间求和

[Timus 1330](https://acm.timus.ru/problem.aspx?space=1&num=1330) · 难度 95 · prefix_sums

原题作者 Den Raskovalov，出自 2004 年 10 月 16 日第十届斯维尔德洛夫斯克州中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

N ≤ 10 000 个传感器给出 −10 000 到 10 000 之间的整数读数。回答最多 100 000 个问题：第 i 到第 j 个传感器
（i ≤ j）读数之和。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

整数 N，1 ≤ N ≤ 10000；随后 N 行各一个整数读数，范围为
−10000 到 10000（含端点）。接着整数 Q，0 ≤ Q ≤ 100000，再给出
Q 对整数 i、j，满足 1 ≤ i ≤ j ≤ N。

## 输出

每行一个和。

## 评测方式

记号比较（`tests/tests.json` 中 `judging: tokens`）：按查询顺序给出
恰好 Q 个整数和。程序每行输出一个；外围及记号间空白不影响结果。
Q=0 时没有答案记号。

## 样例

### 样例 1

输入：

```
6
7
-2
5
0
9
-4
4
1 6
2 5
4 4
5 6
```

输出：

```
15
12
0
5
```

## 解法

维护 before[i]，即前 i 个读数之和，before[0] = 0。从 i 到 j 的和就是 before[j] − before[i − 1]，每个问题
一次减法。`O(N + Q)`。

注意事项：

- 和在 −10⁸ 到 10⁸ 之间，32 位整数放得下；
- 可能根本没有问题（测试 03）；
- 有 100 000 个问题时，输入输出要大块读写，才能在 0.5 秒内完成。

## 优化解法

优化 Python 使用相同前缀和，以 before[j]-before[i-1] 回答 [i,j]。用 split/map 解析 65536 字节块，跨块保留部分数字，替代基础版本的全量读取和拆分。用列表保存前缀，每批最多输出 4096 个答案，不保存全部查询或输出。时间 O(N+Q)，状态 O(N) 加有界输入输出批次。

优化 Python 的空间界中，B 是固定的 65536 字节输入块，S 是固定的 4096 个答案的输出批次。二者都不随查询数增长。采用共享[标准](../../RATING_CRITERIA.md)，与源码匹配的测量见表。

优化的 C++ 和 Java 解法用 32 位整数保存前缀和，这对 −10⁸ 到 10⁸ 之间的和已经足够。
C++ 通过 4 KB 的缓冲区手工解析数字、手工写出答案，并把前缀和放在静态数组中。

优化的 Java 解法按 4 KB 分块读入并手工解析，而不是使用 `StreamTokenizer`，答案写 进 4 KB 的字节缓冲区，而不是拼接字符串。

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

Rust 优化版. 保留原有算法及整数类型，直接转换十进制词元，避免通用字符串解析。负数直接按负值累积，避免构造其正的绝对值，因此最小有符号整数仍然可表示。输入存储和算法复杂度不变。

## 各语言说明

- 简单的 Java 解法用能处理负数读数的 `StreamTokenizer` 读入，并把答案收集成一个
  字符串。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1330_prefix_sums.cpp](1330_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(N + Q) | AC | 0.125 s | 2784 KB | 11284999 |
| [1330_prefix_sums.go](1330_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(N + Q) | AC | 0.046 s | 2828 KB | 11285000 |
| [1330_prefix_sums.java](1330_prefix_sums.java) | Java 1.8 | prefix_sums | O(N + Q) | AC | 0.156 s | 7324 KB | 11303461 |
| [1330_prefix_sums.py](1330_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(N + Q) | AC | 0.156 s | 27756 KB | 11338255 |
| [1330_prefix_sums.rs](1330_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(N + Q) | AC | 0.046 s | 3736 KB | 11285004 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1330_prefix_sums_optimized.cpp](1330_prefix_sums_optimized.cpp) | G++ 13.2 x64 | prefix_sums | O(N + Q) | AC | 0.015 s | 132 KB | 11303598 |
| [1330_prefix_sums_optimized.java](1330_prefix_sums_optimized.java) | Java 1.8 | prefix_sums | O(N + Q) | AC | 0.125 s | 452 KB | 11303742 |
| [1330_prefix_sums_optimized.py](1330_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(N+Q) time; O(N+B+S) space | AC | 0.156 s | 2648 KB | 11326660 |
| [1330_prefix_sums_optimized.rs](1330_prefix_sums_optimized.rs) | Rust 1.75 x64 | prefix_sums | O(N + Q) | AC | 0.015 s | 3676 KB | 11328541 |
