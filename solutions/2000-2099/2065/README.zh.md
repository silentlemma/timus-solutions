# 2065. 不同区间和尽量少

[Timus 2065](https://acm.timus.ru/problem.aspx?space=1&num=2065) · 难度 318 · constructive

原题作者 Nikita Sivukhin（由 Alexey Danilyuk 和 Nikita Sivukhin 整理），出自 2015 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

构造一个含 n 个整数、至少有 k 个不同值的数组，使其所有连续区间的和中不同值的个数尽可能少。所有数的绝对值不超过 10⁶。时间限制 1 秒，内存限制 64 MB。

## 输入

唯一一行给出两个用空格分隔的整数 n 和 k，1 ≤ k ≤ n ≤ 500。

## 输出

在一行中输出 n 个整数。任何最优数组都被接受。 保证存在所有元素绝对值不超过10⁵的最优数组。这是存在性保证，不是更严格的输出上限；答案仍可使用绝对值至多10⁶的整数。

## 评测方式

检查器核对数值和不同值的个数，并统计不同的区间和，必须恰好为 k 个。

## 样例

### 样例 1

输入：

```
2 1
```

输出：

```
0 0
```

### 样例 2

输入：

```
8 4
```

输出：

```
6 -3 3 0 0 0 0 0
```

## 解法

每个单独的元素都是一个区间，所以有 k 个不同值的数组至少有 k 个不同的区间和。这个下界总能达到：先放 n − k + 1 个零，再接 1, −1, 2, −2, 3, …，直到凑满 n 个数。零和其余 k − 1 个数恰好给出 k 个不同的值。

当 k = 1 时，所有元素均为零，唯一的和为 0。否则令 m = ⌊k/2⌋。前缀和在 [0,m] 内，故区间和（后面的前缀和减去前面的前缀和）在 [−m,m] 内。若 k 为奇数，至多有 2m + 1 = k 种和。若 k 为偶数，只有最后一个前缀和为 m，所以不可能得到 −m，至多有 2m = k 种和。因此在 O(n) 时间内达到下界。

自编例子中两个零只有一种元素及区间和。第二个数组的元素值和非空区间和恰为{-3,0,3,6}，是零前缀构造反转并缩放所得，仍然最优。

## 优化解法

Go 与 Java 的基础版已直接计算各项。Go 用系统调用和手动十进制转换替代 fmt、bufio 和 strconv，避免产生临时数字字符串。Java 用固定字节缓冲区和直接数字转换替代 Scanner 和保存整行的 StringBuilder。

与表中的基础版本相比，本次记录有以下差异。相差一个计时刻度不能证明稳定加速。

- **Go** — 时间相同，内存更少。
- **Java** — 耗时更短，内存更少。

## 各语言说明

Java 的 1024 字节输出缓冲区写满后即刷新。Go 使用能容纳全部 500 项的固定缓冲区，并处理部分写入。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2065_constructive.cpp](2065_constructive.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.015 s | 112 KB | 11325631 |
| [2065_constructive.go](2065_constructive.go) | Go 1.14 x64 | constructive | O(n) | AC | 0.031 s | 1056 KB | 11294350 |
| [2065_constructive.java](2065_constructive.java) | Java 1.8 | constructive | O(n) | AC | 0.109 s | 1648 KB | 11325630 |
| [2065_constructive.py](2065_constructive.py) | Python 3.12 x64 | constructive | O(n) | AC | 0.078 s | 456 KB | 11294354 |
| [2065_constructive.rs](2065_constructive.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.015 s | 260 KB | 11325632 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2065_constructive_optimized.go](2065_constructive_optimized.go) | Go 1.14 x64 | constructive | O(n) | AC | 0.031 s | 316 KB | 11311234 |
| [2065_constructive_optimized.java](2065_constructive_optimized.java) | Java 1.8 | constructive | O(N) time; O(1) auxiliary space | AC | 0.093 s | 364 KB | 11327446 |
