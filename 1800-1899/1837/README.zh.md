# 1837. 通过共同队伍计算距离

[Timus 1837](https://acm.timus.ru/problem.aspx?space=1&num=1837) · 难度 60 · bfs

原题为民间流传的题目，出自 2011 年 4 月第十五届乌拉尔竞技编程公开锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

伊森巴耶夫数对 姓氏为 `Isenbaev` 的选手为 0，对 Isenbaev 的队友为 1，对队友的队友中没和 Isenbaev 同队过的人为 2，依此类推。
给出各支队伍，输出每名选手的数；若没有通往 Isenbaev 的队伍链，则输出 "undefined"。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

第一行仅含 n（1 ≤ n ≤ 100），接下来 n 行各包含一支队伍的三个非空姓氏，均由英文字母组成（一个大写字母后接小写字母，至多 20 个字母）。Isenbaev 的姓氏是 "Isenbaev"。

## 输出

每名选手及其数，按姓氏排序。

## 评测方式

仓库按顺序精确比较空白分隔记号。姓氏、距离、小写 undefined 必须匹配；多余、缺少或乱序记号失败。局部评测允许换行不同；要求输出格式仍为每行姓氏和结果，并按姓氏字典序排列。

## 样例

### 样例 1

输入：

```
4
Isenbaev Alder Birch
Birch Cedar Dogwood
Cedar Elm Fir
Maple Oak Pine
```

输出：

```
Alder 1
Birch 1
Cedar 2
Dogwood 2
Elm 3
Fir 3
Isenbaev 0
Maple undefined
Oak undefined
Pine undefined
```

## 解法

同队成员两两连边，一条边就是一次队友关系。自 Isenbaev 做 BFS 得最短距离；入 FIFO 队列前就赋距离，按层归纳可证首次发现最短。不可达者为 undefined。源名字缺失时不额外输出 Isenbaev，所有输入名字均 undefined。有序映射或最后排序保证字典序。

设 V≤3n，M 为保存的邻接条目数，含存在的重复及自环。简单列表每队至多九条，紧凑无自环列表六条，故重复队伍也有 M=O(n)。集合会去重。整数下标 BFS 自身 O(V+M)；入队标记只防重复入队，不免去重复邻接条目的扫描。测试 11 的一队重复百次只入队三人，但紧凑列表扫描 600 条，而单队为六条。

姓长至多 20，有序映射 O(n log(n+1))；用哈希映射/集合的版本加排序或有序图访问，期望 O(n log(n+1))，保守碰撞最坏 O(n²)。后者包括简单 Go/Java/Python/Rust 及紧凑 Go/Python；C++、紧凑 Java/Rust 使用有序容器。图、映射、距离、队列、累计输出空间 O(V+M)=O(n)。简单 Python 和两个 Rust 另保留输入 O(I)。紧凑 Python 流式按行读，最大当前行占 O(B)，标准每行三姓格式有界。读取 O(I)，标准有界记号使 I=O(n)。

自编样例 Birch 距离 1、Cedar 2、Elm 3；Maple、Oak、Pine 为另一分量。重复队伍或无害自环不会缩短正确距离。ASCII 首字母大写的姓按字节和字符串排序一致。

## 优化解法

C++、Java、Rust 用整数 ID 替代邻接和队列中的名字，有序名字映射保留输出顺序。C++ 用 21 字节姓名缓冲；Java 用 1024 字节 BufferedInputStream、20 字符 token 和原始 head/neighbor/nextEdge 链表；Rust 保留输入 String 并用 BufWriter。Java 的每个边数组有 6n 个槽，队列则恰有 V 个槽，对应 V 个不同姓氏，其中 V ≤ 3n。重复边保留且扫描，发现顶点只入队一次。

Go 用 1024 字节按词扫描器替换 fmt.Fscan，哈希 ID、整数邻接和距离，输出前排序姓名。合法姓名最多 20 字节，适合 token 缓冲。Python 保留 bytes 姓名、按行读取记号、集合去重、增长发现列表作队列；教学版用字符串及 deque。两者仍是相同最短距离。

记录对比：C++：时间相同、内存更少; Go：时间相同、内存更少; Java：时间和内存均更低; Rust：时间和内存均更低; Python：时间和内存均更低. 这些来自评测的成对测量，不保证跨平台加速。

## 各语言说明

统一[排名标准](../../RATING_CRITERIA.md)：前十或前 15%，小于 1024 KB 仅查时间；适用时以精确编译器规定参考及至少一个显示刻度余量替代排名。选样本前排除快于 0.015 s 的外部提交；自己的更短时间按下限处理。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1837_bfs.cpp](1837_bfs.cpp) | G++ 13.2 x64 | bfs | O(n log(n+1)) time; O(n) space | AC | 0.015 s | 552 KB | 11303519 |
| [1837_bfs.go](1837_bfs.go) | Go 1.14 x64 | bfs | Expected O(n log(n+1)) time; O(n) space | AC | 0.031 s | 1420 KB | 11290519 |
| [1837_bfs.java](1837_bfs.java) | Java 1.8 | bfs | Expected O(n log(n+1)) time; O(n) space | AC | 0.171 s | 4192 KB | 11290524 |
| [1837_bfs.py](1837_bfs.py) | Python 3.12 x64 | bfs | Expected O(n log(n+1)) time; O(n+I) space | AC | 0.093 s | 604 KB | 11303521 |
| [1837_bfs.rs](1837_bfs.rs) | Rust 1.75 x64 | bfs | Expected O(n log(n+1)) time; O(n+I) space | AC | 0.046 s | 468 KB | 11290528 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1837_bfs_optimized.cpp](1837_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O(n log(n+1)) time; O(n) space | AC | 0.015 s | 240 KB | 11333976 |
| [1837_bfs_optimized.go](1837_bfs_optimized.go) | Go 1.14 x64 | bfs | Expected O(n log(n+1)) time; O(n) space | AC | 0.031 s | 964 KB | 11303796 |
| [1837_bfs_optimized.java](1837_bfs_optimized.java) | Java 1.8 | bfs | O(n log(n+1)) time; O(n) space | AC | 0.109 s | 656 KB | 11303642 |
| [1837_bfs_optimized.rs](1837_bfs_optimized.rs) | Rust 1.75 x64 | bfs | O(n log(n+1)) time; O(n+I) space | AC | 0.031 s | 264 KB | 11303643 |
| [1837_bfs_optimized.py](1837_bfs_optimized.py) | Python 3.12 x64 | bfs | Expected O(n log(n+1)) time; O(n) space | AC | 0.078 s | 560 KB | 11335671 |
