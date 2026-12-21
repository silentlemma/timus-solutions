# 1427. 两种长度限制下的最少短信数

[Timus 1427](https://acm.timus.ru/problem.aspx?space=1&num=1427) · 难度 364 · greedy

原题作者 Dmitry Kovalioff、Nikita Rybak 与 Ilya Grebnov，出自 Timus Top Coders: First Challenge。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一段最多 100 000 个字符的文本（拉丁字母、空格、数字和标点 . , ; : ! ? - "）被切
成连续的若干条短信。只含字母和空格的短信最长可达 M 个字符，其他短信最长只有 N 个
（1 ≤ N ≤ M ≤ 10 000）。求短信的最少条数。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

第 1 行为 N、M，1≤N≤M≤10000；第 2 行为长 1≤L≤100000 的文本及末尾换行。开头、结尾空格有意义，必须保留。

## 输出

短信的最少条数。

## 评测方式

仓库测试比较完整输出文本，仅忽略末尾空白。应保留有意义的空格、换行、大小写及标点。

## 样例

### 样例 1

输入:

```
3 6
Hello 12!
```

输出:

```
2
```

## 解法

设 L 为文本长度，run(i) 为从下标 i 开始连续的字母和空格数，下标从零开始。短信能达到的最远右端点（不含）为 min(L, i + max(N, min(M, run(i))))。最后一次循环可以让下标超过 L，因为末尾不足一条的消息已经计数，循环随即结束。随着 i 增大，i + N、i + M 和 i + run(i) 均不减，取最小值和最大值也保持这一性质。因此归纳可知，发送相同条数的短信后，每次选最长合法前缀的贪心方案至少能走到其他方案到达的位置。从后向前计算段长再扫描文本的时间为 O(L)。

注意事项：

- 文本可能以空格开头，所以第二行必须整行读入，而不能先跳过空白（测试 04）；
- 数字不算字母（测试 03、06）；
- 只有 M > N 且连续超过 N 个字符均为字母或空格时，长短信才可能节省条数（测试 01 和 07）。测试 05 的两个长度限制相同。

## 优化解法

C++ 边读边扩展消息，若加入下一个字符会超过相应上限就另起一条。Python 每个字符用一个字节标记是否为字母或空格。若 N = M，直接向上取整计算条数。否则查找首个至少连续 N+1 个标记的位置。在此之前贪心步长只能为 N。将距离向上取整到 N 的倍数，最多越过起点 N−1 个字符，因此仍在该段内。先取若干条长度为 M 的消息，若有余段，再取一条，文本足够时至少前进 N 个字符。若找不到这样的段，余下按 N 分块。各段互不相交，每次匹配的模式长度可计入该段，使用线性字节搜索时总工作量为 O(L)。

与表中的基础版本相比，本次记录有以下差异。相差一个计时刻度不能证明稳定加速。

- **C++** — 耗时更短，内存更少。
- **Python** — 耗时更短，内存更少。
- **Go** — 耗时更短，内存更少。
- **Rust** — 耗时更短，内存更少。

## 各语言说明

基础版 C++ 保存文本和连续段长度向量，优化版用固定大小的缓冲区流式处理。Go 和 Rust 保留文本，在 x64 上将段长从 64 位缩减为 32 位。优化版 Go 把读缓冲区从 1 MiB 减为 8 KiB，并用直接转换替代格式化输入输出。优化版 Rust 直接解析字节，调用原生读写函数。优化版 Python 用字节掩码替代基础版的段长数组，在立即退出前刷新输出。所有版本都计入首尾空格。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1427_greedy.cpp](1427_greedy.cpp) | G++ 13.2 x64 | greedy | O(L) | AC | 0.031 s | 924 KB | 11286185 |
| [1427_greedy.go](1427_greedy.go) | Go 1.14 x64 | greedy | O(L) | AC | 0.031 s | 3196 KB | 11286186 |
| [1427_greedy.java](1427_greedy.java) | Java 1.8 | greedy | O(L) | AC | 0.093 s | 1612 KB | 11286188 |
| [1427_greedy.py](1427_greedy.py) | Python 3.12 x64 | greedy | O(L) | AC | 0.093 s | 4392 KB | 11286187 |
| [1427_greedy.rs](1427_greedy.rs) | Rust 1.75 x64 | greedy | O(L) | AC | 0.031 s | 1252 KB | 11286189 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1427_greedy_optimized.cpp](1427_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(L) | AC | 0.015 s | 88 KB | 11344257 |
| [1427_greedy_optimized.py](1427_greedy_optimized.py) | Python 3.12 x64 | greedy | O(L) time; O(L) input space | AC | 0.078 s | 972 KB | 11344161 |
| [1427_greedy_implementation_optimized.go](1427_greedy_implementation_optimized.go) | Go 1.14 x64 | greedy, implementation | O(L) | AC | 0.015 s | 1668 KB | 11329094 |
| [1427_greedy_implementation_parsing_optimized.rs](1427_greedy_implementation_parsing_optimized.rs) | Rust 1.75 x64 | greedy, implementation, parsing | O(L) | AC | 0.015 s | 708 KB | 11329172 |
