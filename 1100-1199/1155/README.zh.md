# 1155. 成对清除立方体各顶点上的粒子

[Timus 1155](https://acm.timus.ru/problem.aspx?space=1&num=1155) · 难度 171 · constructive

原题出自 2001 年 4 月在彼尔姆举行的乌拉尔团体程序设计锦标赛英语轮。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

八个舱室 `A` 到 `H` 位于立方体的顶点上（`A B C D` 围成一个面，`E F G H` 按
同样顺序在它们上方），每个舱室有 0 到 100 个粒子。一次操作在两个相邻舱室中
各产生或各湮灭一个粒子。输出至多 1000 次操作使所有舱室变空，或者输出
`IMPOSSIBLE`。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

一行包含八个 0 到 100 的整数，依次对应 `A` 到 `H`。

## 输出

每行一次操作：两个舱室和 `+` 或 `-`；或者 `IMPOSSIBLE`。

## 评测方式

任何合法的操作序列都被接受。检查程序重放这些操作：每次操作必须连接相邻
舱室，任何舱室都不能变成负数，操作不超过 1000 次，最后所有舱室为空。当且
仅当下文所说的两侧总数不同时，才应输出 `IMPOSSIBLE`。

## 样例

### 样例 1

输入：

```
2 1 0 0 0 0 1 0
```

输出：

```
AB-
BC+
AB-
CG-
```

### 样例 2

输入：

```
0 0 1 0 0 0 0 0
```

输出：

```
IMPOSSIBLE
```

## 解法

像棋盘一样给顶点染色：`A C F H` 在一侧，`B D E G` 在另一侧。每条棱都连接
两侧，所以每次操作让两侧总数改变同样的量，它们的差永远不变。若差不为零，
答案是 `IMPOSSIBLE`。

否则，先把十二条棱各处理一遍，在每条棱上湮灭两端都允许的最多对数。数量
只减不增，所以之后每条棱都有一端为空。仍有粒子的顶点，它的三个邻居都为空，
而它的对顶点——另一侧唯一与它不相邻的顶点——拥有那一侧的全部粒子。由于
两侧总数相等，剩下的是两个对顶点 `u` 和 `w` 中各 `k` 个粒子。它们相隔三条棱
`u x y w`，三步操作“在 `x y` 产生、在 `u x` 湮灭、在 `y w` 湮灭”可以各去掉
一个。第一遍最多 400 次操作，剩余部分最多 `3·100` 次，所以不会超过 1000。

设 T 为初始粒子总数，R 为操作数，I 为输入字节数。工作量为 O(I + R)。由于只有八个有界数且 R ≤ 3T/2，也可写为 O(T + 1)。立方体状态占常量空间。C++、Java、Python 和基础 Rust 版本累积 O(R + 1) 的输出。Go 与优化 Rust 版本缓冲输出。Rust、Python 和优化 Go 版本还保存 O(I) 的输入。

## 优化解法

Go 从字节缓冲区解析数字，两个 Go 版本都用相同的缓冲方式输出操作。Java 使用定长数组和缓冲字节输入。两种语言的时间和内存均有改善。Rust 使用定长数组并流式输出。Python 重复各条边和四组对角顶点对应的字节块，再拼接输出。后两种语言实测时间不变，内存减少。

## 各语言说明

- 各版使用二分不变量及沿边消除，但操作序列未必相同。令
  B=H=1、其他为零，简单 Python 选 H-G-F-B，优化 Python 选
  H-D-C-B。两个三步策略均合法；检查器重放验证，不比较输出字节。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1155_constructive.cpp](1155_constructive.cpp) | G++ 13.2 x64 | constructive | O(T+1) | AC | 0.015 s | 404 KB | 11281010 |
| [1155_constructive.go](1155_constructive.go) | Go 1.14 x64 | constructive | O(T+1) | AC | 0.031 s | 1116 KB | 11281106 |
| [1155_constructive.java](1155_constructive.java) | Java 1.8 | constructive | O(T+1) | AC | 0.156 s | 3884 KB | 11281181 |
| [1155_constructive.py](1155_constructive.py) | Python 3.12 x64 | constructive | O(T+1) | AC | 0.078 s | 612 KB | 11281128 |
| [1155_constructive.rs](1155_constructive.rs) | Rust 1.75 x64 | constructive | O(T+1) | AC | 0.015 s | 436 KB | 11281207 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1155_constructive_optimized.java](1155_constructive_optimized.java) | Java 1.8 | constructive | O(T+1) | AC | 0.093 s | 456 KB | 11307261 |
| [1155_constructive_optimized.rs](1155_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(T+1) | AC | 0.015 s | 216 KB | 11307262 |
| [1155_constructive_optimized.py](1155_constructive_optimized.py) | Python 3.12 x64 | constructive | O(T+1) | AC | 0.078 s | 580 KB | 11323578 |
| [1155_constructive_optimized.go](1155_constructive_optimized.go) | Go 1.14 x64 | constructive | O(T+1) | AC | 0.015 s | 948 KB | 11331195 |
