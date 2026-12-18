# 1026. 数据库中第 k 小的元素

[Timus 1026](https://acm.timus.ru/problem.aspx?space=1&num=1026) · 难度 156 · sorting, prefix_sums

原题作者 Leonid Volkov，出自 2000 年 10 月 7 日斯维尔德洛夫斯克州第二届中学生团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

数据库中有 `N` 个整数（`N ≤ 100 000`，每个在 1 到 5000 之间，顺序任意，可重复）。回答 `K` 个询问
（`1 ≤ K ≤ 100`）：给定 `i`（`1 ≤ i ≤ N`），输出第 `i` 小的元素（重复的值分别计数）。

时间限制：1 秒。内存限制：64 MB。

## 输入

`N`，然后每行一个共 `N` 个数；接着一行 `###`；然后是 `K` 和每行一个的 `K` 个询问。

## 输出

`K` 行：按顺序给出各询问的答案。

## 评测方式

按记号逐一比较输出，多余的空白字符不影响结果。

## 样例

### 样例 1

输入：

```
6
42
7
5000
7
1
300
###
5
1
2
3
6
4
```

输出：

```
1
7
7
5000
42
```

### 样例 2

输入：

```
1
3000
###
1
1
```

输出：

```
3000
```

## 题解

**排序。** 把数据库排序一次；询问 `i` 的答案是位置 `i`（从 1 计）上的元素。`O(N log N + K)`。

**计数。** 值很小，因此统计每个值 `v ≤ 5000` 出现的次数并求前缀和：`atMost[v]` 是不大于 `v` 的元素个数。
第 `i` 小的元素是满足 `atMost[v] ≥ i` 的最小 `v`，可在这个不降数组上二分查找得到。`O(N + V + K log V)`，
`V = 5000`。

排序保存 `O(N)` 个数据库值；计数保存 `O(V)` 个计数器，`V = 5000`，
无需数据库数组。累计查询或答案的版本另需 `O(K)` 存储。完整读取输入的
版本准备输入另需 `O(I)` 字节，`I` 为输入长度。流式计数版本只需计数器
加固定输入输出缓冲或可复用的当前行缓冲；行长度与计数数组分开计算。

注意事项：

- 重复的值占据多个位置：某值若出现两次且恰有 c 个元素更小，就占据排名 c+1 和 c+2；
- 分隔行 `###` 要跳过，不能当作数解析；
- 快速读入：共 `10^5` 行。

排序界描述一般比较排序。Java 8 对 int 数组调用 Arrays.sort：O(N log N + K) 是典型复杂度，但其双轴快速排序实现不保证最坏 O(N log N)；该教学程序可采用保守的 O(N² + K) 上界。

基础 Rust 计数解法把输入逐行读进同一个反复使用的 `String`，同时在含 5001 个 `u32`
的固定数组中计数，然后不排序，而是在前缀和上二分查找来回答每个询问；既不保存整个
输入，也不保存数据库。

## 优化解法

优化的 C++ 解法和简单的计数解法一样统计各值出现的次数，但把计数放在含 5001 个
`int` 的全局数组里，从用 `fread` 反复填充的 4 KB 缓冲区中手工解析数字（`###` 这
一行和其他非数字字符一起被跳过），并用 `printf` 代替 `iostream` 输出。

优化的 Go 解法用计数代替排序：只记录 1 到 5000 中每个值出现的次数，求前缀和，每
个询问用 `sort.SearchInts` 二分查找，因此数据库既不保存也不排序。它还从 `bufio`
读取器中手工解析数字，而不是用 `fmt.Fscan`。

优化的 Java 解法同样用计数代替排序：统计不超过 5000 的各值的频数，求前缀和，每个
询问二分查找一次。它按 4 KB 分块读入并手工解析数字，跳过 `###` 这一行，而不是为
每一行创建一个 `String`。

优化的 Python 解法也用计数代替排序。由于每个值单独占一行，它逐行读入数据库，在含
5001 个频数的列表中统计每个值，求前缀和，每个询问用 `bisect_left` 回答；既不保存
全部记号的列表，也不保存 `N` 个数排好序的列表。


### 实测改进

缓冲 C++ 计数版的实测内存低于易读计数版。表格保留历史上低于一个时钟刻度的 C++ 时间；排名比较将两者均按 0.015 s 下限处理，因此记录差异不能证明稳定加速。Go 和 Python 计数版的记录时间与内存均低于排序版。Java 计数版显示时间相同，内存更少。Rust 计数版的成对测量更慢，但内存明显更少：排序版未达到适用的内存目标，流式计数版则达标。两个真正不同的 Rust 算法均保留在基础表中。

## 各语言说明

五种语言均有排序与频数前缀和方案。基础 C++ 表包含两种算法。Go、Java 和 Python 保留易读排序版以及达标计数版。两份 Rust 都是基础替代算法；流式计数提供达标 Rust 覆盖，不称为更快。Python 排序版一次读入并切分整个输入，而计数版每行读一个值。准确的 Accepted 成对测量仅列于表格。

## 题解代码

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1026_prefix_sums.cpp](1026_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(N + V + K log V), V = 5000 | AC | 0.015 s | 440 KB | 11278309 |
| [1026_sorting.cpp](1026_sorting.cpp) | G++ 13.2 x64 | sorting | O(N log N + K) | AC | 0.015 s | 816 KB | 11278308 |
| [1026_sorting.go](1026_sorting.go) | Go 1.14 x64 | sorting | O(N log N + K) | AC | 0.046 s | 2324 KB | 11278311 |
| [1026_sorting.java](1026_sorting.java) | Java 1.8 | sorting | typical O(N log N + K); conservative worst O(N² + K) | AC | 0.109 s | 5112 KB | 11278313 |
| [1026_sorting.py](1026_sorting.py) | Python 3.12 x64 | sorting | O(N log N + K) | AC | 0.109 s | 11668 KB | 11278312 |
| [1026_sorting.rs](1026_sorting.rs) | Rust 1.75 x64 | sorting | O(N log N + K) | AC | 0.031 s | 2128 KB | 11278314 |
| [1026_prefix_sums.rs](1026_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(N + V + K log V), V = 5000 | AC | 0.046 s | 232 KB | 11305916 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1026_prefix_sums_optimized.cpp](1026_prefix_sums_optimized.cpp) | G++ 13.2 x64 | prefix_sums | O(N + V + K log V), V = 5000 | AC | 0.001 s | 104 KB | 11305903 |
| [1026_prefix_sums_optimized.go](1026_prefix_sums_optimized.go) | Go 1.14 x64 | prefix_sums | O(N + V + K log V), V = 5000 | AC | 0.015 s | 1072 KB | 11305908 |
| [1026_prefix_sums_optimized.java](1026_prefix_sums_optimized.java) | Java 1.8 | prefix_sums | O(N + V + K log V), V = 5000 | AC | 0.109 s | 396 KB | 11305911 |
| [1026_prefix_sums_optimized.py](1026_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(N + V + K log V), V = 5000 | AC | 0.093 s | 564 KB | 11305912 |
