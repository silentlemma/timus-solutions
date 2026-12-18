# 1650. 统计各城市独自领先的天数

[Timus 1650](https://acm.timus.ru/problem.aspx?space=1&num=1650) · 难度 174 · segment_tree

原题作者 Pavel Atnashev，出自 NEERC 2008 东部分区四分之一决赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

每人有固定的正权值并居住在一个城市。城市的权值为所有居民权值之和。共 m 天，每天只有权值严格高于所有其他城市的城市才能得一分。第 d 天的迁移从第 d + 1 天早上生效。请按名称顺序列出所有得分的城市。

时间限制：3秒。内存限制：64MB。

## 输入

n（1 ≤ n ≤ 10000），然后 n 行“姓名 城市 财富”（财富在 1 到 10¹¹ 之间）。然后是 m
和 k（1 ≤ m ≤ 50000，0 ≤ k ≤ 50000），以及按天非递减排列的 k 行“天 姓名 目的城市”
（1 ≤ 天 ≤ m − 1），每人每天最多旅行一次。姓名和城市至多 20 个拉丁字母，区分大小
写。

## 输出

每个至少领先一天的城市输出“城市 天数”，按普通字符顺序（ABC…Zabc…z）排列。

## 评测方式

测试按顺序比较各项，区分大小写和数字写法，允许不同的空白分隔符。并列第一时无人得分，答案可以为空。独立测试对固定用例每天重新计算财富总和，并对小型生成用例与 Python 线段树的结果进行比对。当日计分后才处理当晚的所有迁移。样例中首尾两天并列，Alpha 在第 2 天获胜，Beta 在第 3、4 天获胜。

## 样例

### 样例 1

输入：

```
3
Ada Alpha 10
Ben Beta 10
Cyd Gamma 5
5 3
1 Cyd Alpha
2 Ada Beta
4 Ben Gamma
```

输出：

```
Alpha 1
Beta 2
```

## 解法

给每个出现过的城市编号，并在城市总财富上维护一棵线段树。每个节点保存其下的最大总和、达到它的叶子数
以及其中一个叶子，于是根节点立刻告诉我们是否有唯一领先的城市以及是哪一个。一次旅行就是两次单点修改：
财富离开一个城市并加入另一个。

设 p 为上一个有迁移的日期，初始为 0。在第 d 天第一次迁移前，若有唯一领先者，给它计入第 p+1 天到第 d 天的分数，含首尾两天。令 p = d，当天其余迁移不再计分。最后同样处理第 p+1 天到第 m 天。总和可达 10¹⁵，能用 64 位有符号整数表示。

易错点：

- 最高处平局意味着那天无人领先（测试 03），所以输出可能完全为空；
- 第 d 天的行程仍把第 d 天留给原来的城市；
- 顺序按字符编码，所以大写开头的名称排在所有小写名称之前（测试 05）。

设C为实际出现的不同城市数，C0为初始数，I为输入字节数。教学版先收集所有行程，再按C建树；含名称排序，期望时间O(I+(n+k)log(C+1))，空间O(n+k+C)条记录加保留输入/名称/输出。总财富为正，未用的零值叶不可能胜出。财富和≤10^15，城市编号<60000，天数≤50000。

流式树预留S片叶，S是≥C0+k的最小二次幂。S≤65536，但反复在少量城市间移动时C仍可很小。自底向上建树O(S)，每次移动至多两次O(log(S+1))更新，提前停止不改最坏上界。含排序，期望时间O(I+n+S+k·log(S+1)+C·log(C+1))，空间O(n+C+S)记录加名称/输出。仅写log C会隐藏预留树的构建和真实高度。哈希表界为期望而非确定最坏情况。

## 优化解法

C++、Go 和 Java 逐条处理行程，树有 S 个叶子。每个节点保存最大值和唯一领先城市的编号，并列时记 −1。两个子节点最大值相等就并列，否则沿用较大一侧的结果，包括该侧内部的并列。两个字段都没变就能停止向上更新。

Python 使用惰性堆。键为 −总额 · 2¹⁶ + 城市编号，最小键对应最大总额。弹出过期堆顶直到总额与当前值相符。总财富为正，所以空城不会领先。只排序有领先天数的城市。每座总额为正的城市都有当前条目，往返产生相同键也没关系，因为频次表统计城市数。堆大小超过 3C + 1024 时重建，此前至少有 2C 次额外插入，足以分摊线性重建成本。每个过期条目至多弹出一次。含排序的期望均摊时间为 O(I + (n+k) log(C+1) + C log(C+1))，空间为 O(n+C+1024) 条记录加名称和输出。

## 各语言说明

Rust 保留离线树并借用输入中的名称。流式 C++ 和 Java 分块读取 ASCII，C++ 在哈希冲突时比较完整名称。Go 按词读取，领先者和天数用 32 位数组。Python 按行读取，键的绝对值可能需要 66 位，因此使用任意精度整数，退出前完成所有直接写入。城市编号只需 16 位。五种语言的 ASCII 顺序一致。

四种替代方案的耗时和内存都比对应的离线版本更低。Rust 的基础树已经达标。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1650_segment_tree.cpp](1650_segment_tree.cpp) | G++ 13.2 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.125 s | 20700 KB | 11304018 |
| [1650_segment_tree.go](1650_segment_tree.go) | Go 1.14 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.171 s | 18416 KB | 11288517 |
| [1650_segment_tree.java](1650_segment_tree.java) | Java 1.8 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.203 s | 27324 KB | 11288519 |
| [1650_segment_tree.py](1650_segment_tree.py) | Python 3.12 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 1.062 s | 27776 KB | 11288518 |
| [1650_segment_tree.rs](1650_segment_tree.rs) | Rust 1.75 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.046 s | 13036 KB | 11304019 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1650_segment_tree_optimized.cpp](1650_segment_tree_optimized.cpp) | G++ 13.2 x64 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.031 s | 8976 KB | 11341416 |
| [1650_segment_tree_optimized.java](1650_segment_tree_optimized.java) | Java 1.8 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.187 s | 14476 KB | 11341419 |
| [1650_greedy_optimized.py](1650_greedy_optimized.py) | Python 3.12 x64 | greedy | Expected/amortized O(I+(n+k)log(C+1)+C log(C+1)); O(n+C+1024) records plus names/output | AC | 0.312 s | 12324 KB | 11341371 |
| [1650_segment_tree_parsing_optimized.go](1650_segment_tree_parsing_optimized.go) | Go 1.14 x64 | segment_tree, parsing | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.093 s | 15588 KB | 11328883 |
