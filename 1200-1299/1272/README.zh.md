# 1272. 用最少桥梁连接隧道分量

[Timus 1272](https://acm.timus.ru/problem.aspx?space=1&num=1272) · 难度 144 · dsu

原题作者 Magaz Asanov（由 Igor Goldberg 准备），出自 2003 年 10 月 25 日乌拉尔国立大学锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

城市有 1 ≤ N ≤ 10000 个岛、0 ≤ K ≤ 12000 条隧道和 0 ≤ M ≤ 12000 座桥。所有可用连接合起来连通全城。先使连通地铁的总跨越数最少，再在这些网络中使桥最少，输出桥数。

时间限制：1 秒。内存限制：64 MB。

## 输入

N、K 和 M，然后是 K 条隧道和 M 座桥，每条用两个 1 到 N 之间的岛屿编号表示。

## 输出

最少的桥数。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
7 4 4
1 2
2 3
4 5
6 7
1 3
2 4
5 6
6 7
```

输出：

```
2
```

## 解法

N 顶点连通网络至少需 N−1 个跨越，生成树可以达到。合并每条隧道的端点得到 C 个分量；实际建树只取成功合并的隧道，形成 N−C 条边的森林。连接 C 个分量至少要 C−1 座桥。完整网络连通保证缩点后存在桥的生成树，因此所需桥存在。于是用 N−1 个跨越且桥最少为 C−1。重复隧道、自环、分量内部的桥不影响证明。

基础原生实现无秩连接根并使用路径减半。DSU 摊还界为 O((N+K)log(N+1))，不是反 Ackermann；单次 find 可为线性（[Tarjan–van Leeuwen 引理 7–8](https://doi.org/10.1145/62.2160)）。另计实际消耗字节与有界预读 O(Iᶜ)。基础 C++、Go、Java 在隧道后停止，基础 Python、Rust 读完整输入。存 N+1 个父节点及有界缓冲或 O(I) 文本、词元，不需桥列表。N=1 或隧道已连通时答案为零。

## 优化解法

C++ 用 4096 字节缓冲解析，固定预留 10001 个全局父节点而不用 vector；Go 通过 bufio.Reader 逐字节读，用足够容纳 ID≤10000 的 uint16 存父节点。两者保持无秩连接与路径减半，读取桥但不存储。时间 O((N+K)log(N+1)+Iᶜ)，C++ 固定空间 O(W+B)，W=10000；Go 空间 O(N+B)。

Python 结合按大小合并与路径分裂：保存旧父节点、重连到祖父、前进到旧父节点，而非路径减半的新父节点。负根记录大小。以 1024 字节块解析必要词元，剩一分量即停止；N=1 或 K=0 无需 DSU。摊还时间 O(N+K·α(N)+Iᶜ)，空间 O(N+B)。保留易读 DSU 基础版。

表中配对显示 C++、Go 时间相同、内存更少，Python 时间和内存更少。Java 输入适配器时间相同而内存更多，流式 Rust 比达标基础版慢。这些重复候选连注释私下保留。

## 各语言说明

数值审计认可保留的 C++、Go 方案及基础 Java、Rust。Python 由压缩按大小 DSU 覆盖；易读基础版保留，不要求快速排名。当前表格为精确源码 Accepted 配对，无过期待收据声明。采用[统一标准](../../RATING_CRITERIA.md)，内存严格小于 1024 KB 时只比较时间。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1272_dsu.cpp](1272_dsu.cpp) | G++ 13.2 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.015 s | 216 KB | 11331137 |
| [1272_dsu.go](1272_dsu.go) | Go 1.14 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.031 s | 1396 KB | 11331005 |
| [1272_dsu.java](1272_dsu.java) | Java 1.8 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.109 s | 472 KB | 11331044 |
| [1272_dsu.py](1272_dsu.py) | Python 3.12 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.125 s | 3220 KB | 11331064 |
| [1272_dsu.rs](1272_dsu.rs) | Rust 1.75 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.015 s | 724 KB | 11331101 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1272_dsu_optimized.cpp](1272_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.015 s | 128 KB | 11331138 |
| [1272_dsu_optimized.go](1272_dsu_optimized.go) | Go 1.14 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.031 s | 924 KB | 11331006 |
| [1272_dsu_optimized.py](1272_dsu_optimized.py) | Python 3.12 x64 | dsu | O(N+K·α(N)+Iᶜ) amortized | AC | 0.078 s | 828 KB | 11341130 |
