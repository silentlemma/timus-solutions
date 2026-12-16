# 1789. 用两次扫描捕获移动目标

[Timus 1789](https://acm.timus.ru/problem.aspx?space=1&num=1789) · 难度 220 · constructive

原题作者 Mikhail Rubinchik，出自 2010 年乌拉尔地区程序设计团体赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一排 n 个底座中，有一个上面放着神器，其余放着复制品。每轮触摸一个底座。若神器在那里就找到了；否则神器会移到相邻的底座，向左或向右由它决定。
输出一个不超过 1000 次触摸的序列，无论神器从哪里出发、如何移动都能找到它。

时间限制：1.0 秒。内存限制：64 MB。

## 输入

n（2 ≤ n ≤ 100）。

## 输出

首行输出非负整数 m≤1000，第二行按顺序输出恰好 m 个1..n底座编号。对任意初始位置、每次失败后的任意合法移动都必须保证发现。任意满足保证的序列都允许，不要求最短。

## 评测方式

实际构造检查器读取仅由数字组成的非负词元，要求一个次数及恰好 m 个编号，检查 m≤1000 和1..n范围。初始所有位置可能，每次触摸删除该位置，再让所有存活位置沿一条边向左/右移动且不出界；最终集合必须为空。允许空白及前导零，拒绝显式符号、分数、数量错误或越界编号。期望输出文件被忽略，因此不同合法序列及冗余触摸可以通过，无需词元一致。

## 样例

### 样例 1

输入：

```
5
```

输出：

```
7
1 4 3 2 2 3 4
```

## 解法

每次失败后必沿一条边移动，位置奇偶性翻转。n>2 时依次触摸2,3,…,n−1。初始偶数位置目标与当前触摸奇偶相同，开始不在左侧；失败后同侧距离至少二，移动一格不能越到下次触摸左边。到 n−1 时，同奇偶与边界使右侧不再有未捕获位置。

初始奇数位置若存活 n−2 次失败，现与 n−1 同奇偶。从右触摸 n−1,n−2,…,2，目标开始不在右侧，对称不变量使其最迟在2被捕获。重复转折底座改变目标与扫描的奇偶关系，第二次同向扫描通常不能替代反向。n=2 特判1,1。因此 n>2 时 m=2(n−2)≤196，否则 m=2，均小于1000；构造时间 O(n)。

自编 n=5 样例先触摸端点1，再镜像扫描4,3,2,2,3,4。七次合法，尽管源码只输出六次；首步之后存活目标仍被完整扫描捕获。独立测试对全部 99 个合法的 n 值跟踪 Python 程序输出的每次触摸之后的可能位置。可能位置掩码 BFS 只对 n=2..12 核对最小长度。有限最优性检查不是检查器要求，也不证明所有较大 n 的最短性。

## 优化解法

两次扫描的长度已知，因此先输出次数，再直接生成位置。C++ 使用 stdio，Go 将十进制编号写入定长缓冲区，Java 缓冲字节，Rust 依次输出正向和逆向区间。n = 2 时仍触碰位置 1 两次。

## 各语言说明

编号有界时构造耗时 O(n)。基础版保存 O(n) 个编号或字符串。Python 和基础 Rust 读入全部 I 字节，另需 O(I) 空间。流式版本只需 O(1) 状态和有界缓冲区，均减少了内存。Rust 用时持平，其他流式版本更快。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1789_constructive.cpp](1789_constructive.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.031 s | 380 KB | 11308929 |
| [1789_constructive.go](1789_constructive.go) | Go 1.14 x64 | constructive | O(n) | AC | 0.031 s | 1108 KB | 11289832 |
| [1789_constructive.java](1789_constructive.java) | Java 1.8 | constructive | O(n) | AC | 0.125 s | 1604 KB | 11308930 |
| [1789_constructive.py](1789_constructive.py) | Python 3.12 x64 | constructive | O(n) | AC | 0.062 s | 396 KB | 11289833 |
| [1789_constructive.rs](1789_constructive.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.046 s | 204 KB | 11289836 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1789_constructive_optimized.cpp](1789_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.015 s | 108 KB | 11308552 |
| [1789_constructive_optimized.java](1789_constructive_optimized.java) | Java 1.8 | constructive | O(n) time; O(1) auxiliary storage | AC | 0.093 s | 336 KB | 11341876 |
| [1789_constructive_optimized.rs](1789_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.046 s | 52 KB | 11325112 |
| [1789_parsing_optimized.go](1789_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(1) state + bounded I/O buffers | AC | 0.015 s | 812 KB | 11329343 |
