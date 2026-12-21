# 1346. 单调区间

[Timus 1346](https://acm.timus.ru/problem.aspx?space=1&num=1346) · 难度 297 · greedy

原题作者 Alexander Klepinin，出自 USU Championship 2004。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

函数 F 定义在整数网格 A, A + 1, …, B 上，0 ≤ A < B ≤ 100 000，整数函数值在 −100 000 到 100 000 之间。把网格分成
尽可能少的区间，使 F 在每个区间上不减或不增，输出区间个数。

时间限制：1 秒。内存限制：64 MB。

## 输入

A 和 B，然后是整数 F(A), …, F(B)，以空格或换行分隔。

## 输出

最少的区间数。

## 评测方式

记号比较（`judging: tokens`）：一个整数，表示将网格点划分为不相交
单调区间的最少数量。不要求边界或具体划分，空白不影响结果。

## 样例

### 样例 1

输入：

```
2 10
-2 0 4 4 1 -3 0 2 5
```

输出：

```
3
```

## 解法

区间划分的是网格上的点，所以一个区间的最后一点与下一个区间的第一点之间的那一步不受约束。单调区间的任何一部分
仍然单调。因此把第一个区间尽量延长永远没有坏处，之后的每个区间也一样：贪心计数就是最小值。

区间在保持单调时不断延长。它的方向由第一个非平的步决定，平的步适合任何方向。第一个与该方向相反的步结束这个
区间，下一个区间从下一个点开始。`O(B − A)`。

注意事项：

- 两个区间之间的那一步不受约束：1 3 2 4 只需 2 个区间，1 3 和 2 4（测试 02）；
- 平的步无论区间朝哪个方向都属于它，常函数就是一个区间（测试 03、05 和 06）；
- 函数值可能分在好几行。

在 500 个最多 12 个点的随机函数上，与对所有划分做动态规划的结果比较过。

## 优化解法

只保存前一个值、方向和区间数。相等的值不改变方向。方向反转时新开区间并清空方向，因为跨界的那一步不属于任何区间。时间 O(B−A+1)，状态空间为常量。

与表中的基础版本相比，本次记录有以下差异。相差一个计时刻度不能证明稳定加速。

- **C++** — 耗时更短，内存更少。
- **Go** — 时间相同，内存更少。
- **Python** — 耗时更短，内存更少。
- **Rust** — 时间相同，内存更少。

## 各语言说明

C++ 和 Rust 通过固定缓冲区读取整数。Go 按词扫描。Python 将未读完的标记带到下一块，并在快速退出前刷新输出。这些版本无需保留整个序列。Java 保留基础实现。

Python 优化版在调用 `os._exit(0)` 前显式刷新输出流，该调用会跳过解释器的常规清理和退出处理程序。测得的时间反映了所有改动的综合效果。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1346_greedy.cpp](1346_greedy.cpp) | G++ 13.2 x64 | greedy | O(B - A) | AC | 0.062 s | 588 KB | 11285122 |
| [1346_greedy.go](1346_greedy.go) | Go 1.14 x64 | greedy | O(B - A) | AC | 0.031 s | 2512 KB | 11285125 |
| [1346_greedy.java](1346_greedy.java) | Java 1.8 | greedy | O(B - A) | AC | 0.109 s | 900 KB | 11285127 |
| [1346_greedy.py](1346_greedy.py) | Python 3.12 x64 | greedy | O(B - A) | AC | 0.14 s | 11140 KB | 11285126 |
| [1346_greedy.rs](1346_greedy.rs) | Rust 1.75 x64 | greedy | O(B - A) | AC | 0.015 s | 2632 KB | 11285128 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1346_greedy_optimized.cpp](1346_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(B-A+1) time; O(1) auxiliary storage | AC | 0.015 s | 92 KB | 11343993 |
| [1346_greedy_optimized.go](1346_greedy_optimized.go) | Go 1.14 x64 | greedy | O(B - A + 1) | AC | 0.031 s | 1588 KB | 11310367 |
| [1346_greedy_optimized.py](1346_greedy_optimized.py) | Python 3.12 x64 | greedy | O(B-A+1) time; O(1) state + bounded input buffer | AC | 0.093 s | 792 KB | 11331069 |
| [1346_implementation_parsing_optimized.rs](1346_implementation_parsing_optimized.rs) | Rust 1.75 x64 | implementation, parsing | O(B-A+1) time; O(1) state + bounded input buffer | AC | 0.015 s | 56 KB | 11343976 |
