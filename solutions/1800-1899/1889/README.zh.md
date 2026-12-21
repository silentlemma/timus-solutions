# 1889. 机场广播

[Timus 1889](https://acm.timus.ru/problem.aspx?space=1&num=1889) · 难度 308 · bruteforce

原题作者 Denis Dublennykh，出自 NEERC 2011 东部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

听众听到了一段广播的 n 句话，知道其中一些句子的语言，其余是 "unknown"。广播用一种或多种语言播报，每种语言至多一次，每种语言的句数相同。广播可能用了几种语言？按递增顺序列出所有可能，若一种也没有则输出 "Igor is wrong."。

时间限制：1 秒。内存限制：64 MB。句子按时间排列，每种语言占一个连续块，所有块有相同的正长度。

## 输入

第一行是整数 n（2 ≤ n ≤ 1000）。接着 n 行，每行一个由 4–20 个小写拉丁字母构成的语言名，或保留记号 "unknown"。至少一句的语言已知。

## 输出

按递增顺序列出所有可能的语言数，或者 "Igor is wrong."。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
8
unknown
unknown
sami
unknown
unknown
unknown
unknown
unknown
```

输出：

```
1 2 4 8
```

### 样例 2

输入：

```
6
sami
unknown
tamil
unknown
sami
unknown
```

输出：

```
Igor is wrong.
```

### 样例 3

输入：

```
4
tamil
unknown
tamil
tamil
```

输出：

```
1
```

## 解法

候选语言数 k 必须整除 n，于是连续块长为 n/k。每块最多含一个已知语言，同一已知语言不能跨块。这既必要又充分：完全未知的块各分配不同的新语言。仅四字母名字就超过 1000 种，足够使用。按递增 k 检查约数。

第一个自编例仅一句已知，故 8 的全部约数 1、2、4、8 均可。第二例中同一语言在另一已知语言后重复，不可能。第三例中同名重复覆盖整个公告，只允许一块。失败句保留原样及句点。

设 I 为输入字节数，d(n) 为约数个数，名字长度上限为 20。基础版本遍历 1..n，仅约数扫描全部短语。C++ 用有序集合，时间 O(I + n d(n) log n)；Go/Java/Python/Rust 用哈希结构，期望 O(I + n d(n))，不保证哈希最坏常数。短语及工作集合占 O(n)。Python 还保留完整输入、记号及切片，Rust 保留整个 String，合计 O(I+n)。计入库输入/记号缓冲时，C++/Go/Java 的保守总界也是 O(I+n)，算法数据自身为 O(n)。

独立验证逐对比较已知短语：同名当且仅当块号相同。对长度为 2 至 6、由两种已知语言和 unknown 构成的所有合法公告，另穷举未知语言的完整赋值，用最大同名连续段验证此判定。覆盖 20 字母名字、最大 n、穿过 unknown 的重复、哈希冲突、输入缓冲边界及十进制前导零。

## 优化解法

把已知语言映射为正整数，未知短语记为零。块中所有非零编号必须相同。时间戳数组记录同一候选长度下前面各块已经使用的编号。更换时间戳即可避免对每个约数清空集合。完全未知的块可以使用新的语言。

与表中的基础版本相比，本次记录有以下差异。相差一个计时刻度不能证明稳定加速。

- **Java** — 耗时更短，内存更多。
- **Rust** — 耗时更短，内存更少。

## 各语言说明

Java 用哈希表分配编号，Rust 使用有序映射。编号后检查所有约数耗时 O(n d(n))，空间 O(n)。C++、Go 和 Python 保留直接检查。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1889_bruteforce.cpp](1889_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(I + n d(n) log n) time; O(I + n) total space | AC | 0.001 s | 512 KB | 11325660 |
| [1889_bruteforce.go](1889_bruteforce.go) | Go 1.14 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.015 s | 1228 KB | 11333287 |
| [1889_bruteforce.java](1889_bruteforce.java) | Java 1.8 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.125 s | 684 KB | 11291124 |
| [1889_bruteforce.py](1889_bruteforce.py) | Python 3.12 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.078 s | 528 KB | 11325663 |
| [1889_bruteforce.rs](1889_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.046 s | 448 KB | 11325666 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1889_bruteforce_optimized.java](1889_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(I + n d(n)) expected time; O(n) space | AC | 0.093 s | 720 KB | 11344009 |
| [1889_trees_parsing_optimized.rs](1889_trees_parsing_optimized.rs) | Rust 1.75 x64 | trees, parsing | O(I + n log n + n d(n)) time; O(I + n) total space | AC | 0.031 s | 128 KB | 11344010 |
