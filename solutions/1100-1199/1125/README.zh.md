# 1125. 撤销网格上整数距离处的颜色翻转

[Timus 1125](https://acm.timus.ru/problem.aspx?space=1&num=1125) · 难度 236 · bitmask

原题作者 Dmitry Filimonenkov，出自 2001 年 10 月 21 日第六届乌拉尔国立大学大学生程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

`M × N` 个单位格子（`0 ≤ M, N ≤ 50`）被涂成黑（`B`）或白（`W`）。每当一个格子被访问，所有中心与它的中心相距整数距离的格子都会变色，包括被访问的格子本身（距离为
0）。给定最终颜色以及每个格子被访问的次数（至多 `2·10^9`），输出初始颜色。

时间限制：0.25 秒。内存限制：64 MB。

## 输入

`M N`，然后是 `M` 行最终颜色，再是 `M` 行、每行 `N` 个访问次数。

## 输出

`M` 行初始颜色。

## 评测方式

本地检查器去掉每行首尾的空白后比较 M 行。M > 0 且 N = 0 时，统一换行符后必须恰有 M 个空行。M = 0 时允许空输出或仅有空白字符。

## 样例

### 样例 1

输入：

```
4 5
BWWBW
WBBWB
BBWWW
WBWBW
1999999999 2 0 8 2000000000
0 4 6 0 2
2 0 0 4 0
0 0 2 8 0
```

输出：

```
WBBWB
BBBWB
WBWWW
BBWBB
```

## 解法

首选教学算法直接模拟翻色。一次翻色是与一异或，两次抵消，顺序无关，
所以每个访问次数只保留奇偶。枚举场地范围内的全部有符号偏移 `(dr,dc)`，
要求平方长度是完全平方数，并包括 `(0,0)`。对每个奇数次访问的源格，
按这些偏移翻转所有未越界的目标格。

每个符合整数距离的源格–目标格恰好对应一个偏移，故贡献恰好一次。
翻色是自身的逆运算，对最终颜色应用同一组操作即可恢复初始颜色。
边长至多 50 时 `K≤405`。生成偏移需 `O((M+N)²)` 次基本检查，
模拟时间 `O(MNK)`，空间 `O(1+M+MN+K)`。五个新实现使用普通格子与坐标循环，
不使用行掩码移位，各自有自己的 Accepted。

## 优化解法

翻色就是与一异或，两次翻色抵消，因此访问顺序无关，只需保存次数的奇偶。
令 `R[r]` 为第 `r` 行被访问奇数次的位掩码。对满足 `dr²+dc²` 为完全平方数
的所有偏移 `(dr,dc)`，把对应源行移位后异或，最后只保留低 `N` 位。
每个源格与目标格的组合恰好计入一次；翻色的逆操作仍是翻色，故把此奇偶
掩码作用于最终颜色即可恢复初始颜色。

对 K 个带符号偏移整行移位，需 O(1+M+N+MN+MK) 次掩码操作。C++ 和 Python 优化版合并坐标轴贡献。若行奇偶性为奇，就给列奇偶掩码异或全掩码，再异或原行使原点只计一次。每个正偏移对先异或两个源行，再左右移位，越界行视为零。P 对需 O(1+M+N+MN+MP) 次操作和 O(MN+M+N+P) 空间，另有固定表。Python 移位可能跨多个机器字。

复杂度包含初始化和换行符的开销。当 N = 0 时，即使棋盘为空也要输出 M 个换行符。当 M = 0 时没有行需要输出。

## 各语言说明

每种语言都有模拟和基础掩码解法，后者空间为 O(MN+M+K)。Rust 优化版枚举行对并查平方表判断水平偏移。固定边长容量 S = 50，时间 O(M²N+S²)，空间 O(S²)。多检查距离以省去偏移表，每行可存入一个 u64。实测 Rust 比两种基础版都省内存。C++ 和 Python 合并符号组合也比基础掩码省内存，两个 Python 掩码版本用时相同。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1125_simulation.cpp](1125_simulation.cpp) | G++ 13.2 x64 | simulation | O(MNK+(M+N)²), K ≤ 405 | AC | 0.001 s | 136 KB | 11308651 |
| [1125_simulation.go](1125_simulation.go) | Go 1.14 x64 | simulation | O(MNK+(M+N)²), K ≤ 405 | AC | 0.015 s | 1144 KB | 11308665 |
| [1125_simulation.java](1125_simulation.java) | Java 1.8 | simulation | O(MNK+(M+N)²), K ≤ 405 | AC | 0.093 s | 536 KB | 11308659 |
| [1125_simulation.py](1125_simulation.py) | Python 3.12 x64 | simulation | O(MNK+(M+N)²), K ≤ 405 | AC | 0.093 s | 564 KB | 11308679 |
| [1125_simulation.rs](1125_simulation.rs) | Rust 1.75 x64 | simulation | O(MNK+(M+N)²), K ≤ 405 | AC | 0.015 s | 200 KB | 11308669 |
| [1125_bitmask.cpp](1125_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(1+M+N+MN+MK), K ≤ 405 | AC | 0.001 s | 456 KB | 11279311 |
| [1125_bitmask.go](1125_bitmask.go) | Go 1.14 x64 | bitmask | O(1+M+N+MN+MK), K ≤ 405 | AC | 0.031 s | 1092 KB | 11279315 |
| [1125_bitmask.java](1125_bitmask.java) | Java 1.8 | bitmask | O(1+M+N+MN+MK), K ≤ 405 | AC | 0.078 s | 968 KB | 11279320 |
| [1125_bitmask.rs](1125_bitmask.rs) | Rust 1.75 x64 | bitmask | O(1+M+N+MN+MK), K ≤ 405 | AC | 0.015 s | 240 KB | 11279322 |
| [1125_bitmask.py](1125_bitmask.py) | Python 3.12 x64 | bitmask | O(1+M+N+MN+MK), K ≤ 405 | AC | 0.046 s | 900 KB | 11279316 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1125_bitmask_optimized.py](1125_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(1+M+N+MN+MP), P ≤ 52 | AC | 0.046 s | 580 KB | 11308647 |
| [1125_bitmask_optimized.cpp](1125_bitmask_optimized.cpp) | G++ 13.2 x64 | bitmask | O(1+M+N+MN+MP), P ≤ 52 | AC | 0.001 s | 132 KB | 11308644 |
| [1125_bitmask_optimized.rs](1125_bitmask_optimized.rs) | Rust 1.75 x64 | bitmask | O(M²N+S²) time; O(S²) space | AC | 0.001 s | 52 KB | 11325540 |
