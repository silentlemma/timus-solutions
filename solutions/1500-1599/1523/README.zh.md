# 1523. K-逆序

[Timus 1523](https://acm.timus.ru/problem.aspx?space=1&num=1523) · 难度 296 · fenwick

原题作者 Dmitry Gozman，出自 2007 年 1 月彼得罗扎沃茨克冬季集训的 Dmitry Gozman Contest 1。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定 1 … n 的一个排列 a1, …, an（1 ≤ n ≤ 20000），统计它的 k-逆序（2 ≤ k ≤ 10）：满
足 ai1 > ai2 > … > aik 的下标序列 i1 < i2 < … < ik。输出数目模 10⁹。

时间限制：1 秒。内存限制：64 MB。

## 输入

第一行包含 n 和 k。第二行依次给出排列中的 n 个整数。

## 输出

k-逆序的数目模 10⁹。

## 评测方式

仓库测试只去掉末尾空白后比较完整文本。输出一个十进制整数余数；前导空白、内部换行变化和额外词元有意义。

## 样例

### 样例 1

输入:

```
4 2
3 1 4 2
```

输出:

```
3
```

### 样例 2

输入:

```
6 4
6 5 4 3 2 1
```

输出:

```
15
```

## 解法

设 ends[i] 为在位置 i 结束的长度为 L 的递减序列数；L = 1 时处处为 1。在 i 结束的长
度为 L + 1 的序列，是在更早位置 p（ap > ai）结束的长度为 L 的序列后面接上 i。所以每
一层是一次从左到右的扫描，用按值的树状数组：查询数值大于 ai 的位置所对应的上一层计数之和，再在 ai 处加上
ends[i]。把值从大到小编号，“大于”就变成前缀。k − 1 次扫描，共 `O(n·k·log n)`。

注意事项：

- k 可能超过最长递减序列的长度，甚至超过 n，这时答案为 0（测试 04、05、gen3）；
- 数目增长如 C(20000, 10)，所以累加时要取模 10⁹（gen2、gen5）。

## 优化解法

用一个数组保存计数。写入新层之前先保存旧值。查询前面位置中值更大的项之和，再把旧计数加入树状数组。加入新计数会混合不同长度。每层结束后清空树状数组。空间 O(n)。

与表中的基础版本相比，本次记录有以下差异。相差一个计时刻度不能证明稳定加速。

- **C++** — 耗时更短，内存更少。
- **Java** — 时间相同，内存更少。
- **Rust** — 时间相同，内存更少。
- **Go** — 时间相同，内存更少。

## 语言说明

优化的原生程序用 32 位余数。Go 还使用 32 位坐标和定长输入缓冲区。基础 Python 保留两层计数。Python 和 Rust 整体读取 I 字节输入时另需 O(I) 空间。

## 解答

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1523_fenwick.cpp](1523_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(n * k * log n) | AC | 0.031 s | 580 KB | 11344043 |
| [1523_fenwick.go](1523_fenwick.go) | Go 1.14 x64 | fenwick | O(n * k * log n) | AC | 0.031 s | 4556 KB | 11344044 |
| [1523_fenwick.java](1523_fenwick.java) | Java 1.8 | fenwick | O(n * k * log n) | AC | 0.093 s | 3516 KB | 11344040 |
| [1523_fenwick.py](1523_fenwick.py) | Python 3.12 x64 | fenwick | O(n * k * log n) | AC | 0.656 s | 5124 KB | 11344045 |
| [1523_fenwick.rs](1523_fenwick.rs) | Rust 1.75 x64 | fenwick | O(n * k * log n) | AC | 0.015 s | 1284 KB | 11344046 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1523_fenwick_optimized.cpp](1523_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(NK log N) | AC | 0.015 s | 192 KB | 11309407 |
| [1523_fenwick_optimized.java](1523_fenwick_optimized.java) | Java 1.8 | fenwick | O(NK log N) | AC | 0.093 s | 620 KB | 11344048 |
| [1523_fenwick_optimized.rs](1523_fenwick_optimized.rs) | Rust 1.75 x64 | fenwick | O(NK log N) | AC | 0.015 s | 468 KB | 11344050 |
| [1523_implementation_parsing_optimized.go](1523_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(n * k * log n) | AC | 0.031 s | 1052 KB | 11344041 |
