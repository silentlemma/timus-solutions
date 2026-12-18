# 1788. 选择配对以最小化未匹配者的加权代价

[Timus 1788](https://acm.timus.ru/problem.aspx?space=1&num=1788) · 难度 162 · greedy

原题作者 Sofia Tekhazheva（由 Denis Dublennykh 准备），出自 2010 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

第一组有n个正系数g_i，第二组有m个正系数b_j。可任意选择两组间的一对一部分匹配，设配对数为k。已匹配元素代价为零，未匹配第一组元素代价为g_i，未匹配第二组元素代价为k·b_j。求所有合法选择的最小总代价，包含k=0。

时间限制：1.0秒。内存限制：64MB。

## 输入

首行包含整数 n,m（1≤n,m≤100），第二行恰好 n 个整数 g₁..gₙ，第三行恰好 m 个整数 b₁..bₘ。所有系数都是1到1000的正整数。

## 输出

一个整数：最小总代价。

## 评测方式

恰好一个标准写法的非负整数词元，表示唯一最小总值。忽略空白，错误数值/拼写、分数、多余或缺失词元均失败，无数值容差。

## 样例

### 样例 1

输入：

```
3 5
2 80 1
10 8 12 9 11
```

输出：

```
41
```

## 解法

固定k，0≤k≤min(n,m)。若第一组已选系数小于未选系数，交换不会增加未匹配代价。第二组同样交换可减少k乘系数差。因此各选k个最大系数；k=0时第二组选择为空且代价零。所选两组之间任意双射均合法且代价相同。

两组升序排序。对每个k求最小n−k个g之和，加k乘最小m−k个b之和，再取最小值。易读版及紧凑C++/Java重复扫描前缀：排序加O(min(n,m)·(n+m))求和，上界O((n+m)²)。活跃数组O(n+m)，Python还有临时切片及词元输入，基础Rust保留输入String。重复求和不导致二次同时存活元素。

每个候选至多1000·(100−k)·(k+1)≤2550000，两组均100个系数1000且k=49或50时达到。最优值至多99000：n≤99选k=0；n=100选k=m，第一组至多99个未匹配。最优值最大值在n=100,m=1且全部g=1000时达到。两界均在signed32bits内，更宽C++/Rust计数器安全。

自编未排序样例在k=0,1,2,3时代价83,41,55,51，恰好一对最佳。独立测试枚举实际部分匹配并使用未排序选择动态规划，不预设交换结论。

## 优化解法

C++保留排序与重复前缀求和，仅把iostream改为scanf/printf。Java保留相同求和循环，以可补充四KiB解析器替代Scanner。Rust保留两组排序值并维护剩余总和：从k=0开始，每次先减去各组下一个最大系数，再评估新的k。排序后每个候选O(1)，总时间O(n log n+m log m)，数组O(n+m)。C运行时getchar/putchar及固定十进制暂存避免完整解码String与格式化输出分配。

C++和Rust的记录时间与基础版相同、内存更少，Java两项均改善；Rust还改善求和渐近界。测量不保证重复同一计时刻度。五种易读版本及有意义注释全部保留，准确提交对仅列于表格。

## 各语言说明

五种语言族均有满足共享[排名标准](../../RATING_CRITERIA.md)的匹配源码。达标易读Go/Python无需相同优化副本。基础Java保留作教学，紧凑版负责快速覆盖。严格低于1024KB才忽略内存，边界及以上两项均需达标；没有当前编译器对手时采用文档规定的同语言回退，历史排名不覆盖当前表格。

`tests/test_selection.py`独立枚举小群组的实际部分匹配，再以未排序系数选择动态规划验证所有保存的参考代价。动态规划直接选择未匹配成员，不借用排序交换公式。全部生成用例还运行各编译器版本实现。数组均来自输入，无预生成序列。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1788_greedy.cpp](1788_greedy.cpp) | G++ 13.2 x64 | greedy | O((n + m)^2) | AC | 0.015 s | 404 KB | 11304222 |
| [1788_greedy.go](1788_greedy.go) | Go 1.14 x64 | greedy | O((n + m)^2) | AC | 0.031 s | 1100 KB | 11289825 |
| [1788_greedy.java](1788_greedy.java) | Java 1.8 | greedy | O((n + m)^2) | AC | 0.125 s | 1852 KB | 11304227 |
| [1788_greedy.py](1788_greedy.py) | Python 3.12 x64 | greedy | O((n + m)^2) | AC | 0.093 s | 448 KB | 11304230 |
| [1788_greedy.rs](1788_greedy.rs) | Rust 1.75 x64 | greedy | O((n + m)^2) | AC | 0.046 s | 232 KB | 11304233 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1788_greedy_optimized.cpp](1788_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O((n + m)^2) | AC | 0.015 s | 172 KB | 11307198 |
| [1788_greedy_optimized.java](1788_greedy_optimized.java) | Java 1.8 | greedy | O((n + m)^2) | AC | 0.093 s | 396 KB | 11307199 |
| [1788_greedy_optimized.rs](1788_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(n log n+m log m) | AC | 0.046 s | 72 KB | 11325110 |
