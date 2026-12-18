# 1002. 用最少的单词拼出号码

[Timus 1002](https://acm.timus.ru/problem.aspx?space=1&num=1002) · 难度 225 · dp, hashing, strings

原题出自 1999 年中欧信息学奥林匹克竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

每个小写拉丁字母按下表编码为一位数字。给定最多 100 位的数字串和最多 50000 个单词，每词 1–50 个字母，选取可重复使用的词串联成该数字串，使词数最少。输入含多个测试，总大小不超过 300 KB。保留前导零。时间限制：2 秒；内存限制：64 MB。

| 数字 | 字母 |
|---|---|
| 0 | o q z |
| 1 | i j |
| 2 | a b c |
| 3 | d e f |
| 4 | g h |
| 5 | k l |
| 6 | m n |
| 7 | p r s |
| 8 | t u v |
| 9 | w x y |

## 输入

每组数据的第一行是由数字组成的电话号码，第二行是词典中的单词数。随后每个单词占一行。输入以仅含 `-1` 的一行结束。

## 输出

每例输出一个词数最少的序列，词间一个空格；无解时输出准确的 `No solution.`。

## 评测方式

检查器逐例对照参考输出。若参考答案无解，则须给出同样的提示。否则每个词必须在字典中，拼出的号码必须完全相同，词数要与参考答案一致。因此允许不同的最优解，最优性依赖参考答案。多余的非空行会被拒绝。

检查器先去掉每行首尾的空白，再要求相邻单词之间恰有一个 ASCII 空格。解法中的数字表按 a 到 z 的顺序记录题目给出的键盘映射。

## 样例

### 样例 1

输入：

```
8733
3
use
e
tree
12
2
ab
cd
-1
```

输出：

```
tree
No solution.
```

### 样例 2

输入：

```
22
4
ac
ba
b
c
-1
```

输出：

```
ac
```

## 解法

令 `best[i]` 为拼出前 `i` 位的最少词数，起初仅 `best[0] = 0` 可达。
从每个可达位置出发，每个匹配后续子串的字典编码都给出一条到该子串末尾、代价为一的边。
位置严格递增，按前缀顺序即可求此 DAG 的最短路。记录最后选用的词并逆向恢复答案；
并列最优解均有效。

简单版本用哈希表保存“单词编码 → 一个代表词”。相同编码只需保留任意一个词。
每个可达位置只查长度 1 到 `W = 50` 的子串。设号码长为 `P`、字典总字符数为 `T`，
计入子串构造与哈希后，期望时间为 `O(T + P W²)`。每例辅助空间为
`O(T + P)`，用于单词、哈希键以及 DP 和答案恢复数组。Python 和 Rust 还保存
全部输入和累计输出，额外需要 `O(I + O)` 空间，其中 `I` 和 `O` 分别为全部
输入和输出的长度。五份 Accepted 哈希版本全部原样保留。

## 优化解法

C++、Go、Java 和 Python 在读取字典前，为号码中长度不超过 W 的全部子串建字典树，最多有 1 + P·W 个结点。按每个词对应的数字走树，仅在路径存在时于终点保留一个代表词。能使用的词必定编码为号码的子串，因此从每个可达前缀沿树转移，与哈希法的转移完全一致。数字字母表固定，每例耗时 O(T + P·W)，除输入输出外工作空间为 O(P·W + R)，R 是保留的词的总字节数。Rust 也将这种算法作为第二份基础解法。

## 各语言说明

五种语言的字典树实现都比哈希实现节省内存。C++、Go、Java 和 Python 的用时与各自的基础版相同。C++ 复用有界结点池，在各组数据之间清空用过的结点。Java 累积输出行。Rust 流式字典树用时较长但占用内存较少，因此与较快的哈希解法一同列为基础算法。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1002_dp_hashing.cpp](1002_dp_hashing.cpp) | G++ 13.2 x64 | dp, hashing | O(T + P W^2) expected | AC | 0.015 s | 2756 KB | 11341906 |
| [1002_dp_hashing.go](1002_dp_hashing.go) | Go 1.14 x64 | dp, hashing | O(T + P W^2) expected | AC | 0.015 s | 3008 KB | 11341911 |
| [1002_dp_hashing.java](1002_dp_hashing.java) | Java 1.8 | dp, hashing | O(T + P W^2) expected | AC | 0.109 s | 6992 KB | 11341913 |
| [1002_dp_hashing.py](1002_dp_hashing.py) | Python 3.12 x64 | dp, hashing | O(T + P W^2) expected | AC | 0.078 s | 5780 KB | 11341914 |
| [1002_dp_hashing.rs](1002_dp_hashing.rs) | Rust 1.75 x64 | dp, hashing | O(T + P W^2) expected | AC | 0.015 s | 2528 KB | 11341915 |
| [1002_dp_strings.rs](1002_dp_strings.rs) | Rust 1.75 x64 | dp, strings | O(T + P W) | AC | 0.046 s | 596 KB | 11341916 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1002_dp_strings_optimized.cpp](1002_dp_strings_optimized.cpp) | G++ 13.2 x64 | dp, strings | O(T + P W) | AC | 0.015 s | 476 KB | 11341917 |
| [1002_dp_strings_optimized.go](1002_dp_strings_optimized.go) | Go 1.14 x64 | dp, strings | O(T + P W) | AC | 0.015 s | 1300 KB | 11341918 |
| [1002_dp_strings_optimized.java](1002_dp_strings_optimized.java) | Java 1.8 | dp, strings | O(T + P W) | AC | 0.109 s | 748 KB | 11341919 |
| [1002_dp_strings_optimized.py](1002_dp_strings_optimized.py) | Python 3.12 x64 | dp, strings | O(T + P W) | AC | 0.078 s | 836 KB | 11341923 |
