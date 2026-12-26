# 1090. 跳得最多的一排新兵：统计逆序对

[Timus 1090](https://acm.timus.ru/problem.aspx?space=1&num=1090) · 难度 366 · fenwick, binary_search

原题作者 Nikita Shamgunov，出自 2001 年 3 月 USU Open Collegiate Programming Contest（Senior Session）。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

有 `K` 排（`1 ≤ K ≤ 20`），每排 `N` 名新兵（`2 ≤ N ≤ 10000`），按身高从 1（最高）到 `N` 编号；每排是 `1 … N` 的
一个排列。每名新兵对站在他前面、编号比他大的每个人各跳一次。输出总跳跃次数最多的那一排；相同时输出编号最小的。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

`N` 和 `K`，然后 `K` 行，每行 `N` 个数。

## 输出

排的编号。

## 评测方式

按记号逐个比较输出；多余的空白不影响结果。

## 样例

### 样例 1

输入：

```
4 3
1 3 2 4
4 3 2 1
4 3 2 1
```

输出：

```
2
```

## 题解

一排的总跳跃次数就是排列的逆序对数：满足 `i < j` 且 `a[i] > a[j]` 的位置对。`N = 10000` 时二重循环太慢，所以在
读入这一排时边读边统计。位置 `i` 上的新兵 `x` 前面有 `i` 个人，其中编号比他小的人数是在编号 `1 … N` 上建立的
树状数组中的前缀和；`x` 的跳跃次数就是 `i` 减去这个数。然后把 `x` 加入树中。`O(K · N log N)`。

教学 Python 把之前的值保持有序。bisect 返回插入下标，所以
i-index 个之前的值更大，贡献相应逆序对；list.insert 再移动后缀
保持排序。同一行元素互异。二分 O(log N)，但每次移动 O(N)，
K 行共 O(K N^2) 时间。当前行列表/切片占 O(N) 个工作字；这个
具体实现还保留全部 O(KN) 个解析输入整数，需与工作状态分开计算。

注意事项：

- 最大 N(N-1)/2=49 995 000 放得进有符号 32 位。教学
  C++/Go/Java/Rust 用 64 位总数；优化 C++ 用 int、优化 Go 用
  原生 int，在此界内安全。Python 整数无界。
- 相同时取第一排，所以只有严格更大的总数才替换当前最优；
- 每一排都要清空树状数组。

答案与用归并排序统计逆序对的结果做了核对，`N ≤ 300` 时还与二重循环做了核对。

## 优化解法

C++ 和 Go 保留树状数组并使用固定大小的输入缓冲区。每个单元最多存 N，可用 16 位整数。Python 用树状数组的前缀查询和更新替代有序列表插入，将时间从 O(KN²) 降到 O(KN log N)，工作空间为 O(N)。优化 Rust 使用有界的原生输入缓冲区。至多 32 字节的词元保存在内联空间，更长的词元使用额外存储。转换保留有符号数的边界，C 入口直接调用求解器并在返回前刷新输出。普通入口的 Rust 版本保留为基础实现。所列优化提交相对于对应基础版本时间更少，或时间相同时内存更少；单次评测并不能证明可重复的收益。

## 各语言说明

使用有序列表的 Python 展示直接计算逆序对的方法。基础 C++ 提供清晰的树状数组参考，基础 Java 已达标。独立的树状数组 Python 改善算法，优化 C++、Go 和 Rust 减少输入与存储开销。解法表列出与当前源码匹配的 Accepted 成对测量值。采用统一[标准](../../../docs/RATING_CRITERIA.md)，包括小样本规则、时间刻度和严格低于 1024 KB 的内存例外。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1090_binary_search.py](1090_binary_search.py) | PyPy 3.10 x64 | binary_search | O(K·N^2) | AC | 0.437 s | 20044 KB | 11279088 |
| [1090_fenwick.cpp](1090_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(K·N log N) | AC | 0.156 s | 236 KB | 11279084 |
| [1090_fenwick.go](1090_fenwick.go) | Go 1.14 x64 | fenwick | O(K·N log N) | AC | 0.046 s | 1916 KB | 11279085 |
| [1090_fenwick.java](1090_fenwick.java) | Java 1.8 | fenwick | O(K·N log N) | AC | 0.125 s | 512 KB | 11279089 |
| [1090_fenwick.rs](1090_fenwick.rs) | Rust 1.75 x64 | fenwick | O(K·N log N) | AC | 0.015 s | 2120 KB | 11279090 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1090_fenwick_optimized.cpp](1090_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(K·N log N) | AC | 0.015 s | 108 KB | 11345821 |
| [1090_fenwick_optimized.go](1090_fenwick_optimized.go) | Go 1.14 x64 | fenwick | O(K·N log N) | AC | 0.031 s | 828 KB | 11345824 |
| [1090_fenwick_optimized.py](1090_fenwick_optimized.py) | PyPy 3.10 x64 | fenwick | O(K·N log N) | AC | 0.156 s | 9076 KB | 11310319 |
| [1090_fenwick_implementation_optimized.rs](1090_fenwick_implementation_optimized.rs) | Rust 1.75 x64 | fenwick, implementation | O(K·N log N) | AC | 0.015 s | 232 KB | 11331115 |
