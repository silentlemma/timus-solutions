# 1964. 根据大小下界求最小交集

[Timus 1964](https://acm.timus.ru/problem.aspx?space=1&num=1964) · 难度 172 · math

Original problem from Open Ural FU Personal Contest 2013 | by Alexander Ipatov.

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

全集含 n 个不同元素，有 k 个子集。只知道第 i 个子集至少包含 a_i
个元素，子集之间可以任意重叠。求同时属于全部 k 个子集的元素数量
的最小可能值。时间限制 1 秒，内存限制 64 MB。

## 输入

第一行 n,k，满足 1≤n≤10⁹、2≤k≤20。第二行 k 个整数 a_i，均满足
1≤a_i≤n。

## 输出

一个整数：所有 k 个子集的公共交集的最小大小。

## 评测方式

按记号逐个比较输出。

## 样例

```
12 3
10 9 11
```

```
6
```

```
9 3
7 6 5
```

```
0
```

## 解法

第一个样例中三个集合分别最多缺少 2、3、1 个元素。缺少的部分互不相交时恰好剩 6 个公共元素。第二个样例中大小为 2、3、4 的补集可以覆盖全部 9 个元素。

考虑补集，令 b_i=n−a_i。第 i 个集合最多缺少 b_i 个元素。一个元素
不在公共交集中，当且仅当它至少在一个补集中。所有补集的并集大小
至多为 min(n,Σb_i)，故公共交集至少有

max(0,n−Σb_i) = max(0,Σa_i−(k−1)n)

个元素。

还需证明可达到该下界。将元素按 0,…,n−1 循环编号，依次给各补集
分配接下来的 b_i 个连续编号，到末尾后从零继续。每个 b_i<n，所以
同一个补集内不会重复，大小恰好是 b_i。对应原集合大小恰好为 a_i，
因此也满足“至少”的要求。

若 Σb_i<n，补集互不相交，并集大小为 Σb_i。若 Σb_i≥n，连续行走
至少绕过全部 n 个编号，并集就是全集。因此并集大小始终可达到
min(n,Σb_i)，公共交集正好达到所述下界。

程序不需要真正构造集合。从 n 开始依次减去 n−a_i，最后与零取较大值。

基础版本用时 O(k)，保存 k 个下界。累加器仅需 O(1) 空间。

输入是集合大小的下界，不是概率或独立事件。不能只看最小集合或相加
两两交集。结果为负时取零。虽然最终答案不超过 n，中间总和可以接近
20·10⁹，减法结果可能小于 −2³¹，必须使用有符号 64 位整数。所有
a_i=n 时答案是 n。

## 优化解法

C++ 使用 C 格式化输入，读到一个差额就将其减去，只需常量工作空间。Java 用缓冲分词替代 Scanner，保留 O(k) 数组。两者均用时 O(k)，实测时间和内存都减少。

## 各语言说明

Go 和 Rust 使用 64 位有符号整数，Python 使用任意精度整数。Python 和 Rust 还保存全部输入。这三种语言的基础版本均已达标。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1964_math.cpp](1964_math.cpp) | G++ 13.2 x64 | math | O(k) | AC | 0.031 s | 408 KB | 11292204 |
| [1964_math.go](1964_math.go) | Go 1.14 x64 | math | O(k) | AC | 0.031 s | 1120 KB | 11292206 |
| [1964_math.java](1964_math.java) | Java 1.8 | math | O(k) | AC | 0.125 s | 1648 KB | 11304242 |
| [1964_math.py](1964_math.py) | Python 3.12 x64 | math | O(k) | AC | 0.078 s | 476 KB | 11304244 |
| [1964_math.rs](1964_math.rs) | Rust 1.75 x64 | math | O(k) | AC | 0.031 s | 236 KB | 11292211 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1964_math_optimized.cpp](1964_math_optimized.cpp) | G++ 13.2 x64 | math | O(k) | AC | 0.015 s | 108 KB | 11307259 |
| [1964_math_optimized.java](1964_math_optimized.java) | Java 1.8 | math | O(k) | AC | 0.093 s | 524 KB | 11307263 |
