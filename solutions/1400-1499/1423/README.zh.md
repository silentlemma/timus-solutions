# 1423. 匹配字节串的循环移位

[Timus 1423](https://acm.timus.ru/problem.aspx?space=1&num=1423) · 难度 170 · strings

原题作者 Nikita Rybak、Ilya Grebnov 与 Dmitry Kovalioff，出自 Timus Top Coders: First Challenge。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

字符串 S 和 T 长度都是 N（1 ≤ N ≤ 250 000），由编码 33 到 255 的字符组成。一次循
环移位把字符串的最后一个字符移到开头。输出一个数 X（0 ≤ X < N），使 X 次移位把 S
变成 T；若不存在，输出 −1；任何满足的 X 都可以。

时间限制：1 秒。内存限制：64 MB。

## 输入

第 1 行为 N（1≤N≤250000），第 2 行恰含 N 字节的 S，第 3 行恰含 N 字节的 T。字符串字节值为 33..255，须保留原始字节，不能按 UTF-8 字符或 Unicode 空白解析。

## 输出

X 或 −1。

## 评测方式

检查器要求一个十进制整数。仅当参考答案表明无解时才接受 −1。否则检查 0 ≤ X < N，并验证实际右移后是否等于 T。周期串可以有多个答案。

## 样例

### 样例 1

输入:

```
7
cabinet
netcabi
```

输出:

```
3
```

## 解法

S+S 中从 0 到 N−1 开始的 N 个长度为 N 的窗口恰好是 S 的所有左移结果。位置 k 的匹配对应右移 (N−k) mod N。无匹配时返回 −1。位置 N 的窗口与首个窗口相同。

KMP 计算 T 的前缀函数，再扫描 S+S 的前 2N−1 个字节。失配时沿最长的较短相等前后缀回退，保留可能的匹配。回退次数不超过匹配长度增加的次数，总时间和空间均为 O(N)。Python 对完整的双倍串调用 bytes.find，耗时为线性复制加库函数搜索，空间 O(N)。

## 优化解法

Go 直接读取定长字节切片，Rust 用迭代器串联两个切片。N ≤ 250000，二者的前缀长度用 32 位即可。实测与基础版耗时相同，内存更少。Java 直接读入字节数组并循环移动下标，两项指标均改善。Python 采用直接二进制读写，写出答案后立即退出，实测更快但内存更多。

## 各语言说明

C++ 显式拼接 S+S。Java 基础版用 ISO-8859-1 将每个字节映射到一个字符。Go 和 Rust 基础版以及两个 Python 版本保留完整输入。字节 133 和 160 是数据。测试程序在运行前把存储的 UTF-8 文本转成 Latin-1。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1423_strings.cpp](1423_strings.cpp) | G++ 13.2 x64 | strings | O(N) | AC | 0.015 s | 1940 KB | 11286160 |
| [1423_strings.go](1423_strings.go) | Go 1.14 x64 | strings | O(N) | AC | 0.031 s | 4268 KB | 11286161 |
| [1423_strings.java](1423_strings.java) | Java 1.8 | strings | O(N) | AC | 0.156 s | 5744 KB | 11307252 |
| [1423_strings.py](1423_strings.py) | Python 3.12 x64 | strings | Linear I/O plus runtime substring search, O(N) bytes | AC | 0.109 s | 1372 KB | 11286163 |
| [1423_strings.rs](1423_strings.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.031 s | 3052 KB | 11286168 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1423_strings_optimized.go](1423_strings_optimized.go) | Go 1.14 x64 | strings | O(N) | AC | 0.031 s | 2544 KB | 11307255 |
| [1423_strings_optimized.java](1423_strings_optimized.java) | Java 1.8 | strings | O(N) | AC | 0.109 s | 1920 KB | 11326951 |
| [1423_strings_optimized.py](1423_strings_optimized.py) | Python 3.12 x64 | strings | Linear I/O plus runtime substring search; O(N) bytes | AC | 0.078 s | 1640 KB | 11341319 |
| [1423_strings_optimized.rs](1423_strings_optimized.rs) | Rust 1.75 x64 | strings | O(N) time; O(N) space | AC | 0.031 s | 1804 KB | 11325527 |
