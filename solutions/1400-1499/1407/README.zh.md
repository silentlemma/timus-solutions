# 1407. 一二，一二

[Timus 1407](https://acm.timus.ru/problem.aspx?space=1&num=1407) · 难度 388 · constructive

原题作者 Sergey Pupyrev，出自 2005 年 10 月 15 日第十二届斯维尔德洛夫斯克州中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

对 1 ≤ N ≤ 100，输出一个至多 10 000 位、只由数字 1 和 2 组成且能被 2ᴺ 整除的数，
若不存在则输出 "No solution"。

时间限制：1 秒。内存限制：64 MB。

## 输入

数 N。

## 输出

这样一个数；任何一个都被接受。

## 评测方式

检查器接受任意长度为 1 到 10000 位、仅由数字 1 和 2 组成且能被 `2^N` 整除的数，并拒绝多余输出。

## 样例

### 样例 1

输入:

```
6
```

输出:

```
122112
```

## 解法

总存在恰好 N 位的这样的数，从右往左构造。设 aₖ 由 k 位 1 和 2 组成且能被 2ᵏ
整除；在前面添上数字 d：d·10ᵏ + aₖ = 2ᵏ·(d·5ᵏ + aₖ / 2ᵏ)。由于 5ᵏ 是奇数，
d = 1 和 d = 2 中恰有一个使括号内为偶数，于是 aₖ₊₁ 能被 2ᵏ⁺¹ 整除。从空数开
始重复 N 次。Go/Java 为 `O(N²)`，Python 为 `O(N³)`。

选择只取决于最低的 N + 1 位，所以 C++ 和 Rust 用 128 位保存这个数并允许求和
溢出回绕；Go 和 Java 用大整数并查看最低的置位。

注意事项：

- 答案永远不会是 "No solution"；
- 2¹⁰⁰ 远超 64 位（测试 07 到 09）。

历史上曾对所有 N=1..100 检查 N 位构造及其整除性。当前测试使用「评测方式」部分的语义检查器，接受任意长 1..10000、仅含 1/2 且能被 2^N 整除的答案，包括 N=4 时更短的 112；不要求等于唯一的 N 位构造。

## 优化解法

优化 Java 和 Rust 仍从右向左构造，按模 2¹²⁸ 保存当前值及下一次十的幂。完成 k 位后最低 k 位为零，因此第 k 位决定下一数字。由于 N ≤ 100，所有查询位均被保留。Java 使用两个 64 位字并显式处理进位和乘法，Rust 使用 u128 的 wrapping 运算。数字直接写入答案缓冲区。在此有界范围内，时间 O(N)、答案空间 O(N)、算术状态 O(1)；这不意味着无界 N 也能使用固定宽度算术。可读的 C++、Go、Python 基础实现已达标，直接覆盖相应语言，无需重复优化文件。

## 各语言说明

当前与精确源码匹配的表格遵循统一[排名标准](../../../docs/RATING_CRITERIA.md)。基础 Go 使用任意精度整数，基础 Python 通过任意精度取余测试两个候选数字。这些教学算法均保留。模运算 Java 和 Rust 在有界指数范围内提供更快的替代实现。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1407_constructive.cpp](1407_constructive.cpp) | G++ 13.2 x64 | constructive | O(N) | AC | 0.015 s | 188 KB | 11286054 |
| [1407_constructive.go](1407_constructive.go) | Go 1.14 x64 | constructive | O(N^2) | AC | 0.015 s | 1140 KB | 11286055 |
| [1407_constructive.java](1407_constructive.java) | Java 1.8 | constructive | O(N^2) | AC | 0.109 s | 1668 KB | 11286057 |
| [1407_constructive.py](1407_constructive.py) | Python 3.12 x64 | constructive | O(N^3) | AC | 0.078 s | 416 KB | 11286056 |
| [1407_constructive.rs](1407_constructive.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.046 s | 216 KB | 11286058 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1407_constructive_optimized.rs](1407_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.015 s | 188 KB | 11310807 |
| [1407_constructive_optimized.java](1407_constructive_optimized.java) | Java 1.8 | constructive | O(N) time; O(N) answer space | AC | 0.078 s | 324 KB | 11331218 |
