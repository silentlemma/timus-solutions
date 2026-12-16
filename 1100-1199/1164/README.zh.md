# 1164. 找出填字游戏中所有单词后剩下哪些字母

[Timus 1164](https://acm.timus.ru/problem.aspx?space=1&num=1164) · 难度 207 · strings

原题作者 Alex Selivanov，出自 2001 年 ACM ICPC 东北欧区域赛北部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一个 `N×M` 的大写字母网格（`2 ≤ N, M ≤ 10`）中藏着 `P ≤ 100` 个单词。每个
单词占据一条由边相邻格子组成的路径，任何格子都不属于两个单词，也不会在同一个
单词中出现两次。合法的摆放方式总是存在。按字母顺序输出没有被任何单词使用的
格子里的字母。

时间限制：1 秒。内存限制：64 MB。

## 输入

第一行包含 N、M 和 P。接下来 N 行每行有 M 个大写英文字母。最后 P 行每行一个由大写英文字母组成的单词。

## 输出

排好序的剩余字母，占一行。

## 评测方式

本地检查器按空白分隔并比较词元。非空答案是一个按字母排序的大写字符串。若没有剩余格子，输出空行即可得到所需的零个词元。

## 样例

### 样例 1

输入：

```
3 3 2
CAT
BAA
DOG
CAT
DOG
```

输出：

```
AAB
```

## 解法

不必搜索路径。对于字母 `c`，设 `G[c]` 为网格中该字母的格数，
`U[c]` 为所有给定单词中它的出现次数。任意合法放置恰好使用 `U[c]` 个
不同的 `c` 格：一条路径不能重复格子，不同单词也不能重叠。
因此无论几何位置如何，总剩 `G[c] − U[c]` 个 `c`。存在合法放置的保证
意味着所有差值非负。

统计网格字母，按重数减去单词字母，再依 `A..Z` 输出每个字母的剩余次数，
就得到排序后的准确剩余多重集。重复单词也分别消耗字母。若全部格子被占用，
输出空行。保证条件还给出总词长 `W ≤ N M ≤ 100`，故单词各自也至多 100 字符。

时间 `O(N M + W + 26)`。原生语言基线保存 26 个计数器，易读 Python 基线用
`Counter`。含存储的输入输出时，所有版本均可用 `O(N M + W)` 空间界；
流式版本保存的输入更少。五份原始 Accepted 源码均逐字节保留。

## 优化解法

C++ 使用可容纳 100 个字母和终止符的缓冲区读取一行或一个单词。Java 直接从可重复填充的字节缓冲区更新计数。Rust 通过 C 函数读取字符。Go 扫描保存全部输入的字节切片，输入为 I 字节时额外需要 O(I) 空间。各版本都以相同的 26 个计数确定答案。

表中 A = N M − W 表示输出的字母数，不计换行符。Java 构造长度为 A 的字符串，Rust 则根据 26 个计数器直接输出剩余字母。

## 各语言说明

Python 使用 Counter 表示多重集相减。C++、Go 和 Rust 在用时相同的情况下减少了内存，Java 则同时减少了时间和内存。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1164_strings.cpp](1164_strings.cpp) | G++ 13.2 x64 | strings | O(N M + W) | AC | 0.015 s | 380 KB | 11283052 |
| [1164_strings.go](1164_strings.go) | Go 1.14 x64 | strings | O(N M + W) | AC | 0.031 s | 1184 KB | 11283056 |
| [1164_strings.java](1164_strings.java) | Java 1.8 | strings | O(N M + W) | AC | 0.109 s | 1640 KB | 11283063 |
| [1164_strings.py](1164_strings.py) | Python 3.12 x64 | strings | O(N M + W) | AC | 0.078 s | 436 KB | 11283059 |
| [1164_strings.rs](1164_strings.rs) | Rust 1.75 x64 | strings | O(N M + W) | AC | 0.015 s | 220 KB | 11283064 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1164_strings_optimized.cpp](1164_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(N M + W) | AC | 0.015 s | 104 KB | 11308330 |
| [1164_strings_optimized.java](1164_strings_optimized.java) | Java 1.8 | strings | O(N M + W + A) time; O(A + 26) space + fixed buffer | AC | 0.093 s | 456 KB | 11327328 |
| [1164_strings_optimized.rs](1164_strings_optimized.rs) | Rust 1.75 x64 | strings | O(I+A) time; O(26) space | AC | 0.015 s | 60 KB | 11325544 |
| [1164_strings_optimized.go](1164_strings_optimized.go) | Go 1.14 x64 | strings | O(N M + W) | AC | 0.031 s | 972 KB | 11331014 |
