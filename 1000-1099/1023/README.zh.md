# 1023. 选择让后手获胜的每步上限

[Timus 1023](https://acm.timus.ru/problem.aspx?space=1&num=1023) · 难度 218 · games, number_theory

原题出自 2000 年 10 月 7 日斯维尔德洛夫斯克州第二届中学生团体程序设计竞赛。 原题作者：Leonid Volkov。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

两名玩家轮流从一堆 `K` 颗纽扣中取走 1 到 `L` 颗；取到最后一颗的人获胜。先手已选定 `K`
（`3 ≤ K ≤ 10^8`），现在后手选择 `L`，要求 `2 ≤ L < K`。求最小的 `L`，使后手无论先手怎样走都能获胜；
若不存在则输出 0。

时间限制：2 秒。内存限制：64 MB。

## 输入

唯一一行包含整数 K（3 ≤ K ≤ 10⁸）。

## 输出

最小的必胜 `L`，或 0。

## 评测方式

检查器按顺序比较答案词元，忽略空白分隔符的差异。

## 样例

### 样例 1

输入：

```
8
```

输出：

```
3
```

### 样例 2

输入：

```
35
```

输出：

```
4
```

## 解法

每次可取 `1..L` 枚时，轮到行动者的必败状态恰为 `L + 1` 的倍数，
包括空堆。从正倍数出发，每种合法操作都到达非倍数；从非倍数出发，
取走其除以 `L + 1` 的余数即可留下倍数，此操作合法且不超过当前枚数。
由归纳可证结论。因此后手能保证获胜，当且仅当 `(L + 1)` 整除 `K`。

求最小的约数 `d ≥ 3`，答案为 `L = d − 1`。`d = K` 总合法，所以正确输入
不会得到零。简单版本依次检查整数 `3..sqrt(K)`。如果都不整除，
大于平方根的约数所对应的较小因子只能是 1 或 2；于是只需考虑
整数且不小于 3 的 `K/2`，否则取 `K`。尤其 `K = 4` 应取 `d = 4`，不能取 2。
首个找到的约数最小，故答案正确。时间 `O(sqrt(K))`，辅助空间 `O(1)`。
五份原始 Accepted 基线逐字节保留。

## 优化解法

Java 先检查 3 和 4，再从 5 开始只检查奇数。大于 4 的偶因子要么是 4 的倍数，要么有更小的奇质因子，故可跳过。Rust 逐个试除并比较 d 与 K/d，无需平方。两者时间均为 O(√K)，空间为 O(1)。

## 各语言说明

Java 读取一个词元，测试的平方不超过 10001²，在 int 范围内。Rust 逐字节读写。Java 的两项指标均改善。Rust 用时相同而内存更少。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1023_games_number_theory.cpp](1023_games_number_theory.cpp) | G++ 13.2 x64 | games, number_theory | O(sqrt(K)) | AC | 0.015 s | 128 KB | 11278278 |
| [1023_games_number_theory.go](1023_games_number_theory.go) | Go 1.14 x64 | games, number_theory | O(sqrt(K)) | AC | 0.031 s | 1072 KB | 11278279 |
| [1023_games_number_theory.java](1023_games_number_theory.java) | Java 1.8 | games, number_theory | O(sqrt(K)) | AC | 0.109 s | 1576 KB | 11278281 |
| [1023_games_number_theory.py](1023_games_number_theory.py) | Python 3.12 x64 | games, number_theory | O(sqrt(K)) | AC | 0.078 s | 400 KB | 11278280 |
| [1023_games_number_theory.rs](1023_games_number_theory.rs) | Rust 1.75 x64 | games, number_theory | O(sqrt(K)) | AC | 0.015 s | 220 KB | 11278282 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1023_games_number_theory_optimized.java](1023_games_number_theory_optimized.java) | Java 1.8 | games, number_theory | O(sqrt(K)) time; O(1) space | AC | 0.093 s | 344 KB | 11341751 |
| [1023_games_number_theory_optimized.rs](1023_games_number_theory_optimized.rs) | Rust 1.75 x64 | games, number_theory | O(√K) | AC | 0.015 s | 56 KB | 11325081 |
