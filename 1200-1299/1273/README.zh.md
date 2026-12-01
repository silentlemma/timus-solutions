# 1273. 枕木

[Timus 1273](https://acm.timus.ru/problem.aspx?space=1&num=1273) · 难度 464 · dp

原题作者 Magaz Asanov（由 Leonid Volkov 准备），出自 2003 年 10 月 25 日乌拉尔国立大学锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

K条线段，0≤K≤100，每条连接轨道x=0上的(0, Y1)及x=1上的(1, Y2)。坐标整数−1000..1000，所有左端不同、所有右端不同。最少删除若干线段，使余者互不相交。

时间限制：1 秒。内存限制：64 MB。

## 输入

首项K，0≤K≤100，随后K行Y 1 Y2，|Y1|,|Y2|≤1000。左坐标各异，右坐标各异，输入顺序任意。

## 输出

最少需要移走的枕木数。

## 检查

`tests/tests.json`用精确`tokens`：一个0..K十进制整数，最少删除数。忽略周围空白/换行，额外token或其他数字写法失败。输出K−LIS长度而非保留数；排序后可跳过位置，不要求连续区间。

## 样例

### 样例 1

输入：

```
6
4 3
-5 1
8 6
-1 2
-3 4
2 5
```

输出：

```
2
```

## 解法

由于端点从不重合，两根枕木相交当且仅当它们的左端点与右端点顺序相反。按左端点排序后，
无交叉的集合就是右端点递增的集合，能保留的最多枕木数就是右端点的最长上升子序列长度。
答案是 K 减去它，用以最后保留的枕木为状态的平方 DP 求出。`O(K²)`。

注意事项：

- 输入不按任何一端排序（测试 06）；
- K 可能为 0（测试 02）；
- 坐标可以为负。

在 119 个最多 12 根枕木的随机数据上，与枚举所有子集的结果比较过。

I输入字节、B有界缓冲。基础C++/Go/Java K对端点及K个DP长度，含排序辅助O(K+B)；Java对象排序可有O(K)临时引用。Python全分词输入/端点/DP/排序工作区，Rust全String/向量/稳定排序工作区：O(I+K)。二次时间指DP，另读取字节线性时间。快速Java K个打包int/K尾、256输入：O(K+B)；两快速Python全输入/K对/K尾O(I+K)。快速C++/Go/Rust固定W=100端点或打包项、W尾，即使K=0也预留，加有界缓冲/排序栈O(W+B)，并非随K缩小。

## 优化解法

按左端排序后，用LIS尾数组代替二次DP：tails[i]为长度i+1严格递增子序列最小末右端。替换第一个不小于当前右端的尾，不存在则扩展。更小尾保留全部后续选择，已占长度即最优。返回K减长度，允许保留位置间有空隙。排序/搜索O(K log(K+1))，概念尾数组O(K)，实际固定容量见下。K=0返回0。

通过评测的 Rust 1.75 x 64 版本耗时 0.031 秒，基础版为 0.015 秒，内存为 56 KB，基础版为 232 KB。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1273_dp_binary_search_optimized.py`. 使用 bisect_left 查找严格递增子序列尾值的位置，保持原来的不变量和 O(n log n) 时间。 独立程序先刷新两个输出流，再调用 os._exit(0)，在完整答案写出后跳过解释器清理。这只改变进程结束方式，不改变数学算法；简单版本仍保留。

Accepted #11328532 (Python 3.12 x 64): **0.078 s / 712 KB**. 历史对照: `1273_dp.py` (Python 3.12 x 64) — 0.093 s / 392 KB (#11284283).

## 各语言说明

所有简单版本保留平方动态规划。新的 Go 和 Java 实现把两个平移后的坐标打包为一个整数；每个坐标在 0..2000 内，占 11 位。对打包值排序即可按左端点排序，用掩码还原右端点。C++、Rust 使用 K ≤ 100 的定长数组，Python 使用 bisect_left。Go 使用标准句柄，Rust 使用有界 C runtime 输入输出及 C 入口。

当前简单 Go 版本 Accepted #11331031 为 0.031 秒 / 1120 KB，旧 #11284281 为 0.015 秒 / 1140 KB。本次更慢，不标记为无性能退化。优化 Go 源码和 C++ 参照均未变，仍绑定 #11314678 与 #11314674；优化 Go 的精确源码结果仍为 0.015 秒 / 260 KB，并保留无对手语言位置的定性批准。简单 DP 作为教学版本保留。

六个仅修改注释的版本均已在 160 文件批次取得精确源码的新 Accepted，表格已更新。执行代码和其他实质注释保留。其余五个快速源码未变，保留原精确 Accepted。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1273_dp.cpp](1273_dp.cpp) | G++ 13.2 x64 | dp | O(K²) | AC | 0.015 s | 180 KB | 11331151 |
| [1273_dp.go](1273_dp.go) | Go 1.14 x64 | dp | O(K²) | AC | 0.031 s | 1120 KB | 11331031 |
| [1273_dp.java](1273_dp.java) | Java 1.8 | dp | O(K²) | AC | 0.156 s | 2776 KB | 11331054 |
| [1273_dp.py](1273_dp.py) | Python 3.12 x64 | dp | O(K²) | AC | 0.093 s | 484 KB | 11331084 |
| [1273_dp.rs](1273_dp.rs) | Rust 1.75 x64 | dp | O(K²) | AC | 0.031 s | 220 KB | 11331128 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1273_binary_search_sorting.cpp](1273_binary_search_sorting.cpp) | G++ 13.2 x64 | binary_search, sorting | O(K log K) | AC | 0.001 s | 116 KB | 11314674 |
| [1273_binary_search_sorting.go](1273_binary_search_sorting.go) \* | Go 1.14 x64 | binary_search, sorting | O(K log K) | AC | 0.015 s | 260 KB | 11314678 |
| [1273_binary_search_sorting.java](1273_binary_search_sorting.java) | Java 1.8 | binary_search, sorting | O(K log K) | AC | 0.109 s | 392 KB | 11314681 |
| [1273_binary_search_sorting.py](1273_binary_search_sorting.py) | Python 3.12 x64 | binary_search, sorting | O(K log K) | AC | 0.093 s | 384 KB | 11314686 |
| [1273_binary_search_sorting.rs](1273_binary_search_sorting.rs) | Rust 1.75 x64 | binary_search, sorting | O(K log K) | AC | 0.031 s | 56 KB | 11314875 |
| [1273_dp_binary_search_optimized.py](1273_dp_binary_search_optimized.py) | Python 3.12 x64 | dp, binary_search | O(K log K) time; O(K) space | AC | 0.078 s | 716 KB | 11331085 |

\* Go继承标记：缓存数值参照未知。此前另有定性复核；本标记不证明数值门槛失败。
