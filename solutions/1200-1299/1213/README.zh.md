# 1213. 将所有载荷汇集到一个顶点

[Timus 1213](https://acm.timus.ru/problem.aspx?space=1&num=1213) · 难度 170 · graphs

原题作者 Evgeny Krokhalev，出自 2002 年 10 月 USU Open Collegiate Programming Contest（Junior Session）。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一个至多有 30 个顶点的连通无向图中，每个顶点开始时都有货物。一步可将某个顶点的全部货物移至相邻顶点，与那里的货物合并。求把全部货物汇集到指定顶点的最少步数。

时间限制：1 秒。内存限制：64 MB。

## 输入

首行是目标顶点名。之后每行用 `-` 连接两个顶点名来表示一条边。单独一行 `#` 表示结束。名字由至多 20 个拉丁字母和数字组成，区分大小写。

## 输出

输出最少步数。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
Dock
Dock-A1
A1-a1
a1-B2
Dock-B2
#
```

输出：

```
3
```

## 解法

统计不同的名字，包括目标。其余 U−1 个顶点都必须至少送出一次初始货物，每步只有一个发送方。反过来，以目标为根建立生成树，先处理子节点再处理父节点。每个非根顶点只需向父节点发送一次全部货物，因此 U−1 步足够。程序无需建树。无边时只有目标，答案为零。

设 P 为边数，A ≤ 20 为名字长度上限，I 为输入字节数，H 为最大行长，B 为读取缓冲区大小。C++ 有序集合用时 O(I + P A log(U+1))。其余基础版本使用哈希表，期望用时 O(I + P A)。所有版本存储名字需要 O(U A) 空间。Go 和 Java 缓冲读取单词，Python 和 Rust 还保留 O(I) 的输入数据。

## 优化解法

C++ 和 Rust 每次至多扫描 30 个名字，用时 O(I + P U A)。C++ 使用固定的 30 × 21 表和含终止符的 42 字节缓冲区。Rust 逐行读取。Java 保留哈希表，用缓冲读取和查找连字符代替 Scanner 与 split。Rust 和 Java 使用 O(U A + H + B) 空间。实测 C++ 时间相同而内存更少，Java 和 Rust 两项均有改善。

## 各语言说明

Go 和 Python 的基础版本已达标。名字按字符串保存，以保留大小写和前导零。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1213_graphs.cpp](1213_graphs.cpp) | G++ 13.2 x64 | graphs | O(I + P A log(U+1)) time; O(U A) space | AC | 0.015 s | 392 KB | 11283651 |
| [1213_graphs.go](1213_graphs.go) | Go 1.14 x64 | graphs | O(I + P A) expected time; O(U A + B) space | AC | 0.015 s | 1064 KB | 11283652 |
| [1213_graphs.java](1213_graphs.java) | Java 1.8 | graphs | O(I + P A) expected time; O(U A + B) space | AC | 0.109 s | 1876 KB | 11283654 |
| [1213_graphs.py](1213_graphs.py) | Python 3.12 x64 | graphs | O(I + P A) expected time; O(I + U A) space | AC | 0.078 s | 384 KB | 11283653 |
| [1213_graphs.rs](1213_graphs.rs) | Rust 1.75 x64 | graphs | O(I + P A) expected time; O(I + U A) space | AC | 0.062 s | 416 KB | 11283655 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1213_graphs_optimized.cpp](1213_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(I + P U A) time; fixed name table | AC | 0.015 s | 100 KB | 11307251 |
| [1213_graphs_optimized.java](1213_graphs_optimized.java) | Java 1.8 | graphs | O(I + P A) expected time; O(U A + H + B) space | AC | 0.078 s | 524 KB | 11307254 |
| [1213_graphs_optimized.rs](1213_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(I + P U A) time; O(U A + H + B) space | AC | 0.031 s | 204 KB | 11307256 |
