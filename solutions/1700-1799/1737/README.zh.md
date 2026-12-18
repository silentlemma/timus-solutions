# 1737. 助记符与回文 3

[Timus 1737](https://acm.timus.ru/problem.aspx?space=1&num=1737) · 难度 254 · strings

原题作者 Alexander Ipatov，出自第十四届乌拉尔国立大学公开团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

时间限制：1.0 秒。内存限制：64 MB。

按字母序列出由字母 a、b、c 组成、长度为 n、且不含长度至少为 2 的回文子串的所有单词。若它们总长度超过 100 000 个字母，输出 `TOO LONG`。

## 输入

n（1 ≤ n ≤ 20 000）。

## 输出

每行一个单词，或者 `TOO LONG`。

## 评测方式

清单选择 exact，运行器比较 output.rstrip()==expected.rstrip()：忽略整个输出末尾空白，内部空格、换行、单词顺序、缺词和大小写仍重要。因此按字典序每行一词。换行不计入 100000 字母上限：n=16666 有 99996 字母，加六个 LF 是 100002 输出字节，仍需列出；n=16667 输出 TOO LONG。

## 样例

### 样例 1

输入：

```
8
```

输出：

```
abcabcab
acbacbac
bacbacba
bcabcabc
cabcabca
cbacbacb
```

## 解法

长度至少为 2 的回文中间必有长度为 2 或 3 的回文，所以只需相邻字母不同、相隔一个的字母也不同。
于是任意连续三个字母都是 a、b、c 的某种排列，每个字母都重复三位之前的字母：单词是 a、b、c 六种排列之一的重复。
因此 n = 1 时有三个单词，更大的 n 都有六个；当 6n > 100 000，即从 n = 16 667 起，答案是 `TOO LONG`。`O(n)`。

基础版先构造至多六个长度为 n 的字符串，再检查限制。即使超长也需要 O(n) 时间和空间。优化 Python 版仅在输出单词时才需要 O(n) 字节的输出空间。原生实现的输出缓冲区大小有界。一次读入全部 I 字节时还要加上 O(I) 输入空间。

自编 n=8 样例把每个三字母排列重复两遍，再取前两个字母。六个结果互异、有序，总计 48 字母。

注意事项：

- n = 1 时六种排列只给出三个不同的单词；
- 限制针对总长度，而不是单词个数。

## 优化解法

n ≥ 2 时按字典序枚举互不相同的前两个字母，剩下的字母补全周期。n = 1 时分别输出三个字母。先检查字母总数限制，再构造单词。C++ 将完整周期组成的前缀倍增，每次至多复制当前长度，因此源和目标不重叠。100006 字节的固定缓冲区可容纳含换行符的完整输出。Go、Java 和 Rust 重复使用 3072 字节的块。Python 用 3 减去前两个下标得到第三个下标，将六个字节串拼接后一次写出。时间与输入和输出的字节数之和成正比。

## 语言说明

C++、Go、Java 和 Python 的时间和内存都减少了。Rust 用时相同而内存更少。Python 在调用 os._exit 结束独立进程前刷新输出缓冲区。

Go、Java 和 Rust 基础版直接列出六个周期，它们恰好是 abc 的全部排列。指定长度的单词在运行时构造。

## 解答

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1737_strings.cpp](1737_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.031 s | 232 KB | 11308913 |
| [1737_strings.go](1737_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1448 KB | 11289457 |
| [1737_strings.java](1737_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 3016 KB | 11308916 |
| [1737_strings.py](1737_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.109 s | 980 KB | 11308917 |
| [1737_strings.rs](1737_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.015 s | 328 KB | 11289460 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1737_strings_optimized.cpp](1737_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(output size) time; fixed 100006-byte output buffer | AC | 0.015 s | 172 KB | 11327410 |
| [1737_strings_optimized.go](1737_strings_optimized.go) | Go 1.14 x64 | strings | O(output size) | AC | 0.015 s | 964 KB | 11308824 |
| [1737_strings_optimized.java](1737_strings_optimized.java) | Java 1.8 | strings | O(output size) | AC | 0.093 s | 388 KB | 11308825 |
| [1737_strings_optimized.rs](1737_strings_optimized.rs) | Rust 1.75 x64 | strings | O(output size) | AC | 0.015 s | 196 KB | 11308826 |
| [1737_strings_implementation_optimized.py](1737_strings_implementation_optimized.py) | Python 3.12 x64 | strings, implementation | O(output size) | AC | 0.062 s | 736 KB | 11329036 |
