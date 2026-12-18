# 1157. 增加方砖前后的矩形种数

[Timus 1157](https://acm.timus.ru/problem.aspx?space=1&num=1157) · 难度 200 · number_theory

原题出自 2001 年 4 月在彼尔姆举行的乌拉尔团体程序设计锦标赛英语轮。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

用全部单位正方形拼成一个边长为整数的矩形，旋转后算同一种。求最小的 L ≤ 10000，使得 L 块能拼成 N 种矩形，L−K 块能拼成 M 种，且 L−K > 0。时间限制 1 秒，内存限制 64 MB。

## 输入

M, N, K (1 ≤ M, N ≤ 50, 1 ≤ K ≤ 9999).

## 输出

输出符合要求的最小 L。若范围内无解，则输出 0。

## 评测方式

按词元比较一个整数。测试包括正方形、差值 9999 和不可能的形状数量。

## 样例

### 样例 1

输入：

```
2 4 5
```

输出：

```
30
```

## 解法

用 `x` 块瓷砖能拼出的每种长方形，对应无序约数对 `a × b = x`、`a ≤ b`；
旋转不算新形状。设 `d[x]` 为约数个数，将每个约数与其商配对，得到
`shapes[x] = (d[x] + 1) // 2`；完全平方数的中间约数与自身配对。

简单筛法对每个约数 `1..B` 的所有倍数增加 `d[x]`，其中 `B = 10000`。
每个约数恰好计入一次。按递增顺序枚举 `L = K + 1..B`，检查两种瓷砖数量
是否分别具有要求的形状数。首个匹配最小，无匹配则输出 `0`。
从 `K + 1` 开始保证 `L − K ≥ 1`，由此同时证明计数及答案选择的正确性。
时间 `O(B log B)`，辅助空间 `O(B)`。基础 Python 版本支持跨行读取三个整数。
它另建形状数列表，原生语言基线则按需从约数表计算形状数。

## 优化解法

枚举短边 a ≤ √B，从 a² 开始每次增加 a，直到 B。每次访问恰好对应一对满足 b ≥ a 的边 (a,b)，正方形只计一次。短边最多有 100 种，一个字节足以计数。该筛法需 O(B log B) 时间和 O(B) 空间。

## 各语言说明

C++、Java、Python 和 Rust 使用因子对筛法。Go 保留约数筛，用字节解析和缓冲输出代替格式化输入输出。C++ 和 Python 在相同时间下使用更少内存。Go、Java 和 Rust 两项数据均下降，但仅差一个计时刻度不足以证明稳定加速。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1157_number_theory.cpp](1157_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(B log B) | AC | 0.015 s | 216 KB | 11281313 |
| [1157_number_theory.go](1157_number_theory.go) | Go 1.14 x64 | number_theory | O(B log B) | AC | 0.031 s | 1172 KB | 11281331 |
| [1157_number_theory.java](1157_number_theory.java) | Java 1.8 | number_theory | O(B log B) | AC | 0.125 s | 1620 KB | 11281380 |
| [1157_number_theory.py](1157_number_theory.py) | Python 3.12 x64 | number_theory | O(B log B) | AC | 0.078 s | 700 KB | 11341613 |
| [1157_number_theory.rs](1157_number_theory.rs) | Rust 1.75 x64 | number_theory | O(B log B) | AC | 0.046 s | 300 KB | 11281448 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1157_number_theory_optimized.cpp](1157_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(B log B) | AC | 0.015 s | 120 KB | 11308304 |
| [1157_number_theory_optimized.java](1157_number_theory_optimized.java) | Java 1.8 | number_theory | O(B log B) | AC | 0.078 s | 420 KB | 11308317 |
| [1157_number_theory_optimized.py](1157_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(B log B) | AC | 0.078 s | 428 KB | 11308301 |
| [1157_number_theory_optimized.rs](1157_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(B log B) | AC | 0.015 s | 224 KB | 11308320 |
| [1157_number_theory_optimized.go](1157_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(B log B) | AC | 0.015 s | 1024 KB | 11331013 |
