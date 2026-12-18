# 1022. 让祖先排在前面的家族排序

[Timus 1022](https://acm.timus.ru/problem.aspx?space=1&num=1022) · 难度 142 · graphs, bfs, dfs

原题出自 2000 年 10 月 7 日斯维尔德洛夫斯克州第二届中学生团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

`N` 个成员（`1 ≤ N ≤ 100`），编号 `1..N`，之间有“父母—孩子”关系：一个成员可以有任意多个父母和孩子，且
没有环。输出所有成员的一个顺序，使每个成员都排在其所有后代之前。任何这样的顺序都可接受。

时间限制：1 秒。内存限制：64 MB。

## 输入

先是 `N`，然后 `N` 行：第 `i` 行以任意顺序列出成员 `i` 的孩子，并以 `0` 结尾（只有 `0` 的一行表示没有孩子）。

## 输出

按所选顺序输出 `N` 个编号，以空格分隔。

## 评测方式

接受任何合法顺序。检查器验证输出是 `1..N` 的一个排列，且每个成员都在其每个孩子之前（由归纳即得在所有后代
之前）。

候选输出使用空白分隔的 ASCII 十进制整数，可带正负号；数字内部不允许下划线。

## 样例

### 样例 1

输入：

```
4
0
1 0
1 4 0
1 0
```

输出：

```
2 3 4 1
```

### 样例 2

输入：

```
1
0
```

输出：

```
1
```

## 题解

成员和关系构成一个有向无环图，所要的顺序就是它的 **拓扑序**。

**Kahn 算法（BFS）。** 统计每个成员的父母数。没有父母的成员可以最先发言，把它们放入队列。依次从队列取出
成员；对它的每个孩子把父母计数减一，计数降为零的孩子入队——它的所有父母都已发言。按入队顺序排列的队列
就是答案。

**深度优先搜索。** 从每个未访问的成员出发做 DFS，当一个成员的 DFS 结束时（即在其所有后代之后）把它加入
列表。把列表反转，每个成员就都在其后代之前。

两种方法都是 `O(N + E)`，`E` 为关系数，这里至多约 5 000。

邻接表占 `O(N + E)` 存储；入度、队列/答案、访问标记以及递归或显式 DFS
栈另需 `O(N)`。教学算法的辅助空间为 `O(N + E)` 个机器字。保存全部
输入的版本另需 `O(I)` 输入字节，`I` 为输入长度。这与下述优化矩阵/位集
表示的空间界分开计算。

注意事项：

- 输入给出的是孩子而不是父母：从列表统计入度；
- 只有 `0` 的一行是空列表，而不是输入结束。

## 优化解法

Java 保留 Kahn 算法，把邻接行压入 `long` 字中；增加入度前忽略重复孩子。用 `numberOfTrailingZeros` 和 `bits ^= 1L << bitIndex` 遍历置位，一个 int 数组兼作队列和答案。独立的 4096 字节流缓冲直接解析、输出数字，无装箱顶点列表或 StringBuilder。计入输入后时间 O(I + N ceil(N/64) + E)，空间 O(N ceil(N/64) + N)，另有固定缓冲。

Python 使用 Kahn 和一个不断增长的列表作为队列、答案。一次分割有界输入，每个顶点和边只处理一次，时间、空间 O(I + N + E)。直接退出前刷新输出。易读的 DFS 方案保留。

C++ Kahn 使用固定 101 × 101 布尔邻接矩阵与固定队列；每输出一个顶点扫描整行，时间 O(I + N²)。即使 N 很小，固定矩阵也占约 10 KB。保留邻接表 Kahn 和 DFS 基础版本。

## 各语言说明

表中成对测量显示 C++ 时间相同、内存更少，Java 时间和内存更少，Python 时间更少但内存更多。不同运行环境的测量代表整个程序，并非独立的算法加速证明。缓存数值审计认可这些优化行；基础 Go、Rust 也达标，不需额外文件。采用[统一标准](../../RATING_CRITERIA.md)，候选内存严格小于 1024 KB 时只比较时间。

## 题解代码

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1022_bfs_graphs.cpp](1022_bfs_graphs.cpp) | G++ 13.2 x64 | bfs, graphs | O(N + E) | AC | 0.015 s | 204 KB | 11278266 |
| [1022_dfs_graphs.cpp](1022_dfs_graphs.cpp) | G++ 13.2 x64 | dfs, graphs | O(N + E) | AC | 0.015 s | 196 KB | 11278269 |
| [1022_bfs_graphs.go](1022_bfs_graphs.go) | Go 1.14 x64 | bfs, graphs | O(N + E) | AC | 0.015 s | 1124 KB | 11278272 |
| [1022_bfs_graphs.java](1022_bfs_graphs.java) | Java 1.8 | bfs, graphs | O(N + E) | AC | 0.125 s | 1828 KB | 11278276 |
| [1022_dfs_graphs.py](1022_dfs_graphs.py) | Python 3.12 x64 | dfs, graphs | O(N + E) | AC | 0.078 s | 512 KB | 11278274 |
| [1022_dfs_graphs.rs](1022_dfs_graphs.rs) | Rust 1.75 x64 | dfs, graphs | O(N + E) | AC | 0.015 s | 236 KB | 11278277 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1022_bfs_graphs_optimized.cpp](1022_bfs_graphs_optimized.cpp) | G++ 13.2 x64 | bfs, graphs | O(N²) | AC | 0.015 s | 112 KB | 11304480 |
| [1022_bfs_graphs_optimized.java](1022_bfs_graphs_optimized.java) | Java 1.8 | bfs, graphs | O(N ceil(N/64) + E) time; O(N ceil(N/64) + N) space | AC | 0.078 s | 372 KB | 11341123 |
| [1022_bfs_graphs_optimized.py](1022_bfs_graphs_optimized.py) | Python 3.12 x64 | bfs, graphs | O(V+E) time; O(V+E) space | AC | 0.062 s | 724 KB | 11327003 |
