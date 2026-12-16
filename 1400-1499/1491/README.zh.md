# 1491. 闭区间加法后的各位置总量

[Timus 1491](https://acm.timus.ru/problem.aspx?space=1&num=1491) · 难度 203 · prefix_sums

原题作者 Alexander Toropov，出自 2006 年 10 月 14 日第十三届斯维尔德洛夫斯克州中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

有 `2 ≤ N ≤ 100000` 个初始总量为零的位置。操作 0 向闭区间 `a..b`
每处增加 `c` 枚金币，随后每个 `i = 1..N` 再有一个操作。
每次满足 `1 ≤ a ≤ b ≤ N`、`1 ≤ c ≤ 10000`；第 `i` 个操作不包含
自身位置（`a_i > i` 或 `b_i < i`），操作 0 无此限制。
求最终各总量；任何位置都不扣除赠送成本。时间限制 1 秒，内存限制 64 MB。

## 输入

`N`，随后初始三元组 `a b c`，再按顺序给出另外 `N` 个三元组。

## 输出

按位置顺序输出 `N` 个总量，以空格分隔。

## 评测方式

本地检查器统一换行符并忽略输出末尾的空白。开头的空格和多余的词元会影响结果。

## 样例

### 样例 1

输入:

```
3
2 3 4
2 2 7
1 1 5
1 2 1
```

输出:

```
6 12 4
```

### 样例 2

输入:

```
5
1 5 2
2 4 7
3 5 3
1 2 8
1 3 1
2 4 4
```

输出:

```
11 22 17 16 5
```

## 解法

建立 `N + 2` 个零元素的差分数组。对全部 `N + 1` 次操作，
在 `a` 加 `c`，在 `b + 1` 减 `c`，再求位置 `1..N` 的前缀和。

对单次操作，前缀 `j` 在 `j ≥ a` 时贡献 `+c`，在 `j ≥ b + 1`
时再贡献 `−c`，恰在 `a ≤ j ≤ b` 内为 `c`，外部为零。
将各操作恒等式相加即得正确性。`N + 1` 单元允许区间结束于 `N`，
但不输出该单元；不能遗漏初始操作。不能赠送给自己的限制不改变加法计算。

## 优化解法

每次操作对某个差分单元的改变量的绝对值至多为 c。即使在更新过程中，单元值的绝对值也不超过所有增量之和，即至多 (N+1)·10000 ≤ 1000010000。当前前缀和只包含其中一部分增量。因此两者都能用 32 位有符号整数表示。

缩小单元可节省空间。C++ 和 Java 手动解析字节并缓冲输出，块大小分别为 4 和 16 KiB。Java 在写入前预留十一个字节，可容纳十位数字和一个分隔符。Go 将输入缓冲区缩至 4 KiB。Python 使用紧凑的有符号整数数组，逐行读取，每 1024 个结果为一组输出。若完整的一组后面还有结果，就在组末写入空格。

## 各语言说明

所有版本的时间和空间复杂度都是 O(N)。Rust 的基础版已达标。四个优化版的实测内存都更低。C++、Go 和 Python 的实测时间也更短，Java 与基础版持平。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1491_prefix_sums.cpp](1491_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(N) | AC | 0.187 s | 980 KB | 11287189 |
| [1491_prefix_sums.go](1491_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(N) | AC | 0.031 s | 4540 KB | 11287190 |
| [1491_prefix_sums.java](1491_prefix_sums.java) | Java 1.8 | prefix_sums | O(N) | AC | 0.109 s | 8872 KB | 11287195 |
| [1491_prefix_sums.py](1491_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(N) | AC | 0.328 s | 35944 KB | 11287194 |
| [1491_prefix_sums.rs](1491_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(N) | AC | 0.046 s | 9428 KB | 11287196 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1491_prefix_sums_optimized.cpp](1491_prefix_sums_optimized.cpp) | G++ 13.2 x64 | prefix_sums | O(N) | AC | 0.031 s | 516 KB | 11341565 |
| [1491_prefix_sums_optimized.go](1491_prefix_sums_optimized.go) | Go 1.14 x64 | prefix_sums | O(N) | AC | 0.015 s | 2964 KB | 11341587 |
| [1491_prefix_sums_optimized.java](1491_prefix_sums_optimized.java) | Java 1.8 | prefix_sums | O(N) | AC | 0.109 s | 824 KB | 11341564 |
| [1491_prefix_sums_optimized.py](1491_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(N) | AC | 0.25 s | 1124 KB | 11341567 |
