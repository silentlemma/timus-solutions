# 1553. 洞穴与隧道

[Timus 1553](https://acm.timus.ru/problem.aspx?space=1&num=1553) · 难度 282 · trees

原题出自 2007 年 9 月彼得罗扎沃茨克集训的 Novosibirsk SU Contest。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

N ≤ 100000 个洞穴构成一棵树。每个洞穴有一个辐射值，初始为 0。回答 Q ≤ 100000 个询问："I U V"
把洞穴 U 的辐射值增加 V ≤ 10000，"G U V" 询问从 U 到 V 的路径上的最大辐射值。

时间限制：3 秒。内存限制：64 MB。

## 输入

首行1 ≤ N ≤ 100000，随后N−1行隧道端点a,b均在1…N，构成树。然后是不超过100000的查询数Q及Q行查询。I U V为顶点1 ≤ U ≤ N增加0 ≤ V ≤ 10000。G U V查询顶点1 ≤ U,V ≤ N间含端点路径的最大值。初值全零，顺序执行。无G查询时输出为空。

## 输出

每个 G 询问的答案，每行一个。

## 评测方式

仓库测试统一换行符并去掉末尾空白后比较完整输出。按顺序输出所需整数答案，每个单独一行。前导空白、内部间隔变化及多余词元仍有意义。

## 样例

### 样例 1

输入:

```
5
1 2
1 3
3 4
3 5
9
G 2 4
I 3 9
G 2 4
I 2 12
G 4 5
G 2 5
I 3 0
G 3 3
G 1 1
```

输出:

```
0
9
9
12
9
0
```

## 解法

重链剖分：以洞穴 1 为根，每个洞穴的链延伸到子树最大的那个孩子。从任一洞穴到根的路径至多经过
⌊log₂ N⌋ + 1 条链，因为沿轻边向下时子树大小至少减半。把各条链依次排开，使每条链占据连续的位置，并在
这些位置上维护一棵求最大值的线段树。

增加操作修改一个叶子及其上方的最大值。路径询问从链头更深的那一端往上爬，取该链相应区段的最大
值，直到两端在同一条链上，最后再取两者之间的区段。树的构建不用递归，而按广度优先顺序进行，因
为 100000 个洞穴组成的路径会让递归搜索溢出。`O((N + Q) log² N)`。

注意事项：

- 从一个洞穴到它自己的询问就是该洞穴的值（测试 01、02、03）；
- 允许增加 0（测试 04）；
- 值至多10⁹（10⁵次各加10⁴），在有符号32位内；编译语言教学版保留64位值，紧凑版用32位存储，教学Python用Python整数；
- 当洞穴 1 位于路径内部时，路径可能分成两条链：gen2 的两条链分别有 52487 和 47513 个洞穴，
  而非一条包含 100000 个洞穴的链。

## 优化解法

保留重链剖分和迭代线段树。用扁平邻接数组避免为每个顶点单独分配内存。点值只增不减，区间最大值不变时可以停止向上更新。下标和等级均在 32 位有符号整数范围内。预处理时间和空间均为 O(N)，更新 O(log N)，路径查询 O(log² N)。

与表中的基础版本相比，本次记录有以下差异。相差一个计时刻度不能证明稳定加速。

- **C++** — 耗时更短，内存更少。
- **Java** — 耗时更短，内存更少。
- **Python** — 耗时更短，内存更少。
- **Go** — 耗时更短，内存更少。

## 各语言说明

C++、Java 和 Python 优化版在遇到第一个最大值不变的节点时停止向上传播。Go 优化版更新祖先直至根节点。Python 分批输出。Go 用 int32 保存链接和等级。Java 在给链编号时复用遍历数组。Rust 保留基础版。

O(N) 空间只计树结构。设 B 为输入字节数，R 为路径查询次数。Python 基础版保存输入记号和答案，Rust 保存整个输入字符串和输出，因此计入输入输出后两者的空间均为 O(N + B + R)。Java 基础版缓存全部答案，空间为 O(N + R)。Java 和 Python 优化版按大小受限的批次输出。Python 逐行读取，若最长行长度为 L，空间为 O(N + L)。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1553_trees.cpp](1553_trees.cpp) | G++ 13.2 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.390 s | 9584 KB | 11287607 |
| [1553_trees.go](1553_trees.go) | Go 1.14 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.203 s | 19108 KB | 11287610 |
| [1553_trees.java](1553_trees.java) | Java 1.8 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.203 s | 10684 KB | 11287615 |
| [1553_trees.py](1553_trees.py) | Python 3.12 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 2.140 s | 60768 KB | 11287612 |
| [1553_trees.rs](1553_trees.rs) | Rust 1.75 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.140 s | 19664 KB | 11287616 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1553_trees_optimized.cpp](1553_trees_optimized.cpp) | G++ 13.2 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.046 s | 5200 KB | 11309316 |
| [1553_trees_optimized.java](1553_trees_optimized.java) | Java 1.8 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.187 s | 6968 KB | 11309559 |
| [1553_trees_optimized.py](1553_trees_optimized.py) | Python 3.12 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 1.703 s | 5432 KB | 11309314 |
| [1553_trees_optimized.go](1553_trees_optimized.go) | Go 1.14 x64 | trees | O(N) prep; O(log N) update; O(log² N) query | AC | 0.062 s | 6132 KB | 11328277 |
