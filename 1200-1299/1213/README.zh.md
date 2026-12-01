# 1213. 把蟑螂赶进气闸最少要开几次隔板

[Timus 1213](https://acm.timus.ru/problem.aspx?space=1&num=1213) · 难度 170 · graphs

原题作者 Evgeny Krokhalev，出自 2002 年 10 月 USU Open Collegiate Programming Contest（Junior Session）。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

货舱最多有 30 个隔舱，由隔板相连，每个隔舱里都满是蟑螂。向一个隔舱放毒气并打开
它的一块隔板，所有蟑螂都会跑到相邻的隔舱。每个隔舱都与气闸相通。求把所有蟑螂都
赶进气闸最少要打开几次隔板。

时间限制：1 秒。内存限制：64 MB。

## 输入

气闸的名字，然后每行一块隔板，写作用 `-` 连接的两个隔舱名，最后一行是 `#`。名字
最多 20 个拉丁字母和数字，区分大小写。

## 输出

最少的打开次数。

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

除气闸外，每个隔舱一开始都有蟑螂，最后必须为空，而隔舱只有在打开它自己的某块隔板
时才会变空，所以每个隔舱至少要打开一次。这也足够了：取一棵能从每个隔舱通到气闸的
隔板树，从最远的隔舱开始向气闸方向依次清空，每个隔舱都通过通往气闸路上的那块隔板。
答案就是不同隔舱名的个数减一。

令 P 为隔板记录数，U≤30 为不同名称数，A≤20 为最长名称，I 为输入字节数，H 为最长输入行。基础 C++ 使用有序 `std::set`，时间 `O(I + P A log(U+1))`，名称空间 `O(U A)` 加缓冲。Go/Java/Python/Rust 使用哈希集合，期望时间 `O(I + P A)`，并非统一的比较树 `O(P log P)` 算法。基础 Python 保留全部切分 token，Rust 保留整个输入 String，空间 `O(I + U A)`；流式 Go/Java 保存 `O(U A)` 名称及读取缓冲/当前 token。优化 Java、Python 只保留当前行/token 与名称，空间 `O(U A + H + B)`，B 为库缓冲。优化 C++、Rust 线性查找名称，最坏时间 `O(I + P U A)`。C++ 实际分配固定 30×21 字节名称表和 42 字节 token 缓冲；优化 Rust 空间 `O(U A + H + B)`。固定 U、A 后时间随输入长度线性，但结构与保留的输入不同。

注意事项：

- `Engine` 和 `engine` 是不同的隔舱；
- 气闸可能根本没有列出隔板，这时答案是 0；
- 隔板的布局无关紧要，只有隔舱的数量有关。

答案已在 100 个随机货舱上与另一份独立解答比对。

## 优化解法

`1213_graphs_optimized.py` 逐行读隔板并加入哈希集合，不保留全部输入 token。仍使用 U−1 计数证明；直接退出 PyPy 前刷新结果。时间和空间分析见上文。

与 `1213_graphs.py` 相比：时间 0.078 s → 0.125 s；内存 384 KB → 268 KB。

优化的 C++ 解法用 `scanf` 把隔板读入 42 字节的缓冲区（足够放下两个最多 20 个字符
的名字和连字符），并把不同的名字存在一个 30 个名字、每个 21 字节的静态表中，用
`strcmp` 查找：隔舱最多 30 个，线性查找很便宜。这取代了 `iostream`、
`std::string` 和 `std::set` 的结点：{1213_graphs_optimized.cpp}。

优化的 Java 解法用 `BufferedReader` 和 `StringTokenizer` 读取记号，而不是用初始
化正则表达式代价较高的 `Scanner`。它用 `indexOf` 找到连字符并直接加入两个名字，
省去了 `split` 和 `Arrays.asList` 产生的临时数组和列表包装对象：
{1213_graphs_optimized.java}。

优化的 Rust 解法逐行读取输入，而不是把全部输入读进一个字符串，并把不同的名字存在
一个线性查找的小向量中，而不是哈希集合：隔舱最多 30 个，所以无论隔板有多少，最多
只保存 30 个名字：{1213_graphs_optimized.rs}。

### 实测改进

以下是成对 Accepted 测量的历史差异，不是统一改进 30% 准入规则。所有有意义基础源码保留。负的降低表示开销增加；单个计时 tick 不保证加速。

- `1213_graphs_optimized.cpp`: 时间降低 +0.00%; 内存降低 +74.49%; 基础版本: `1213_graphs.cpp`.

- `1213_graphs_optimized.java`: 时间降低 +28.44%; 内存降低 +72.07%; 基础版本: `1213_graphs.java`.

- `1213_graphs_optimized.rs`: 时间降低 +50.00%; 内存降低 +50.96%; 基础版本: `1213_graphs.rs`.

## 各语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)和精确源码缓存。两份 C++、基础 Go、优化 Java、基础 CPython 和两份 Rust 达标。基础 Java 不标星教学保留；独立 PyPy 的 0.125 s / 268 KB 未过时间目标，保留标记，基础 CPython 的 0.078 s / 384 KB 提供 Python 快速覆盖。低于 1024 KB 只比时间；Go 的 1064 KB 需两项并采用唯一精确编译器对手作参照。Rust 回退同语言版本。仅省内存不能让 PyPy 达标。

全部实现统计含气闸的区分大小写名称并输出 U−1。基础 C++ 用有序集合，Go/Java/Python/Rust 用哈希；优化 C++、Rust 线性查找，优化 Java/Python 仍用哈希。虽然证明使用生成树，实现不保存图。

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
| [1213_graphs_optimized.py](1213_graphs_optimized.py) \* | PyPy 3.10 x64 | graphs | O(I + P A) expected time; O(U A + H + B) space | AC | 0.125 s | 268 KB | 11325706 |

\* Accepted；尚未达到排名目标，该版本仍有优化空间。
