# 1837. 通过共同队伍计算距离

[Timus 1837](https://acm.timus.ru/problem.aspx?space=1&num=1837) · 难度 60 · bfs

原题为民间流传的题目，出自 2011 年 4 月第十五届乌拉尔竞技编程公开锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前注释修订的 Accepted。** `1837_bfs_optimized.py` — #11335671, 0.078 s / 560 KB. 可执行算法未改变。每组时间与内存来自对应精确源码的同一次提交；下方此前的比较仅作历史记录。

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

伊森巴耶夫数对 Vladislav Isenbaev 本人为 0，对 Isenbaev 的队友为 1，对队友的队友中没和 Isenbaev 同队过的人为 2，依此类推。
给出各支队伍，输出每名选手的数；若没有通往 Isenbaev 的队伍链，则输出 "undefined"。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

n（1 ≤ n ≤ 100），然后是 n 支队伍，每支三个姓氏（一个大写字母后接小写字母，至多 20 个字母）。Isenbaev 的姓氏是 "Isenbaev"。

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

**仅修改注释并重新提交之前的历史测量。** 所选对：C++ 0.015 s/552 KB→0.031 s/252 KB；Go 0.031 s/1420 KB→0.031 s/964 KB；Java 0.171 s/4192 KB→0.109 s/656 KB；Rust 0.046 s/468 KB→0.031 s/264 KB；Python 0.093 s/604 KB→0.078 s/648 KB。C++ 此处内存少但更慢，Rust 显示时间不同，Go 持平。一两个刻度本身不能证明可复现加速。保留简单版本。

## 各语言说明

统一[排名标准](../../RATING_CRITERIA.md)：前十或前 15%，小于 1024 KB 仅查时间；适用时以精确编译器规定参考及至少一个显示刻度余量替代排名。选样本前排除快于 0.015 s 的外部提交；自己的更短时间按下限处理。没有独立第一名或 30% 改进规则。

保存的 C++ 样本有 330 个合格当前对手，教学时间 1/331、552 KB，通过。紧凑记录时间 275/331、252 KB，不在前十或前 15%（界限 50），保留星号。Accepted 11303641 后修正了注释，所以表格是历史测量对，不是新字节的 Accepted 证明；仍需精确重交。未变教学 C++ 已覆盖该族。

**仅修改注释并重新提交之前的历史测量。** Go 有九个精确对手，第三参考 10192161 的 0.031 s/1076 KB 给时间限 0.046 s，需查内存时限 1237.40 KB。教学 0.031 s/1420 KB 内存失败，紧凑 0.031 s/964 KB 只查时间并通过。Java 有 192 个当前对手，紧凑时间 23/193、656 KB 在前 15%（界限 29），教学 0.171 s/4192 KB 为易懂而保留。Python 有 105 个当前族对手，紧凑时间 5/106、648 KB 通过，教学 32/106、604 KB 未达快速目标。两次所用均 CPython 3.12。

Rust 有两个精确 Rust 1.75 对手。规定第二参考 10676532 为 0.031 s/484 KB，时间限 max(0.03565,0.046)=0.046 s。教学 0.046 s/468 KB、紧凑 0.031 s/264 KB 均只查时间通过。保留简单版不标为优化目标。表中 Accepted ID、编译器及时间/内存对均保留，旧指标不转给修改后的 C++ 字节。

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
