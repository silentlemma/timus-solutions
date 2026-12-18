# 1033. 迷宫中可见墙面的面积

[Timus 1033](https://acm.timus.ru/problem.aspx?space=1&num=1033) · 难度 237 · bfs, bitmask, dfs, graphs

原题作者 Vladimir Pinaev，出自 1999 年第三届乌拉尔大学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

迷宫是一个 `N × N`（`3 ≤ N ≤ 33`）的网格，每格 3 × 3 米：`.` 表示空格，`#` 表示实心砖块。迷宫四周有外墙，
左上和右下两个格子除外，它们是两个入口（总是空的）。墙高 3 米。游客在有公共边的空格之间行走；以角相接的
砖块之间没有缝隙。求游客从入口可达的部分能看到的墙面总面积。

时间限制：1 秒。内存限制：64 MB。

## 输入

`N`，然后 `N` 行，每行 `N` 个字符 `.` 或 `#`。

## 输出

可见墙面的面积（平方米）。

## 评测方式

检查器按顺序比较答案词元，忽略空白分隔符的差异。

## 样例

### 样例 1

输入：

```
4
....
.##.
.#..
....
```

输出：

```
180
```

### 样例 2

输入：

```
3
...
...
...
```

输出：

```
72
```

## 解法

可见墙面恰是入口可达空格的一条边，另一侧为石块或外边界。从两个入口同时做
四邻接遍历，入队时标记，避免两个入口共用的分量重复遍历。每个到达格子向 `#`
或棋盘外的边计数，向另一空格的边不计。

这恰好枚举可见面：每面只有一个相邻空格，且该空格必须可达。同一石块的不同面
应分别计数；封闭房间不计。两入口角落的四条外边是开口，需减去四，再乘面宽
3 m、面高 3 m 得到的面积 9。

C++、Go、Java、Rust 基础版用格子队列，Python 用栈；顺序不影响可达集或面数。
每空格最多加入一次、检查四邻居，时间及空间均 `O(N²)`。只能穿过公共边，斜角
接触没有通路；两个入口可能属于不同分量。

## 优化解法

保留的 C++/Java/Python 行掩码把水平单元操作合为有界字操作；旧 Python 保存全部输入词元，仍有平方级存储。原始逐格 BFS/DFS 全部保留作教学版。

Rust 用不分配堆空间的行掩码遍历。从两个入口开始，在改变的行内沿空格做水平闭包，再把新增位传到相邻行。已入队行位集去重；固定环形队列配显式计数，允许 N 行同时在队中。每次调度及水平扩张均可计入一个新格，总共 `O(N²)` 字操作。N≤33，每行可装进 64 位。以位计数统计四向墙面，包含外边界，乘九前减去四个入口面；两个可达分量的并集只计一次。仅存掩码、行号及128字节输入。POSIX read/write 直接处理有界缓冲，不用 stdio 堆缓冲或格式器；输出数字转入固定字节数组。读取、移位、索引均遵守边长上界。

C++、Java 和 Python 为各行保存开放、已发现和待处理掩码，用活动位调度行。取出待处理位，水平左右移位，垂直直接复制。仅保留尚未发现的开放位，立即标记并加入目标行待处理集。每次至少处理一个新格，因此事件至多 N² 次。Rust 先在行内完成水平扩展，再垂直传播。

## 各语言说明

C++ 行掩码版本预留三个 `MAX_SIDE = 33` 项的 64 位数组及
`MAX_SIDE + 1` 字符行缓冲，占 `O(MAX_SIDE)`。Java 保存三个 `N` 项
掩码数组及固定 4096 字节输入块，占 `O(N)` 个字加固定缓冲。由于
`N ≤ 33`，每行只需一个 64 位字。时间仍为 `O(N²)`；Python 保留的
完整输入使其总空间仍为 `O(N²)`。

掩码使 C++、Java 和 Rust 的内存减少，Java 用时也更短。表中 Python 更快，但内存更多。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1033_bfs.cpp](1033_bfs.cpp) | G++ 13.2 x64 | bfs | O(N^2) time and total space | AC | 0.001 s | 416 KB | 11278438 |
| [1033_bfs.go](1033_bfs.go) | Go 1.14 x64 | bfs | O(N^2) time and total space | AC | 0.015 s | 1124 KB | 11278439 |
| [1033_bfs.java](1033_bfs.java) | Java 1.8 | bfs | O(N^2) time and total space | AC | 0.125 s | 1644 KB | 11278443 |
| [1033_dfs.py](1033_dfs.py) | Python 3.12 x64 | dfs | O(N^2) time and total space | AC | 0.078 s | 452 KB | 11278441 |
| [1033_bfs.rs](1033_bfs.rs) | Rust 1.75 x64 | bfs | O(N^2) time and total space | AC | 0.015 s | 228 KB | 11278445 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1033_graphs_bitmask_optimized.cpp](1033_graphs_bitmask_optimized.cpp) | G++ 13.2 x64 | graphs, bitmask | O(N^2) time; O(MAX_SIDE) storage, MAX_SIDE=33 | AC | 0.015 s | 116 KB | 11341974 |
| [1033_graphs_bitmask_optimized.java](1033_graphs_bitmask_optimized.java) | Java 1.8 | graphs, bitmask | O(N^2) time; O(N) masks + fixed input buffer | AC | 0.078 s | 376 KB | 11308630 |
| [1033_graphs_bitmask_optimized.py](1033_graphs_bitmask_optimized.py) | Python 3.12 x64 | graphs, bitmask | O(N^2) time and total space | AC | 0.046 s | 576 KB | 11308634 |
| [1033_graphs_bitmask_optimized.rs](1033_graphs_bitmask_optimized.rs) | Rust 1.75 x64 | graphs, bitmask | O(N^2) time; O(N) masks/buffer | AC | 0.015 s | 140 KB | 11309560 |
