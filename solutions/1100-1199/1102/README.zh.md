# 1102. 把一行拆成奇怪对话中的单词

[Timus 1102](https://acm.timus.ru/problem.aspx?space=1&num=1102) · 难度 176 · strings

原题作者 Katya Ovechkina，出自 2001 年 5 月 Tetrahedron Team Contest。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

对话是由单词 `out`、`output`、`puton`、`in`、`input` 和 `one` 组成、不带空格写在一起的任意序列。对 `N` 行
（`N ≤ 1000`，小写拉丁字母，总共 `≤ 4 · 10^6` 个字母）中的每一行，若它是对话则输出 `YES`，否则输出 `NO`。

时间限制：1 秒。内存限制：16 MB。

## 输入

`N`（`1 ≤ N ≤ 1000`），然后 `N` 行非空的小写拉丁字母序列。

## 输出

每行对应 `YES` 或 `NO`。

## 评测方式

按记号逐个比较输出；多余的空白不影响结果。

## 样例

### 样例 1

输入：

```
7
outoneinput
outputon
inputoneputon
oneput
outoutp
ininputone
putonoutonee
```

输出：

```
YES
YES
YES
NO
NO
YES
NO
```

## 题解

从前往后读，这些单词重叠得很麻烦：`out` 是 `output` 的开头，`in` 是 `input` 的开头，而 `output` + `one` 读起来像
`out` + `puton` + `e`。倒过来读，它们变成 `tuo`、`tuptuo`、`notup`、`ni`、`tupni` 和 `eno`，其中没有一个是另一个
的开头。所以在每个位置最多只有一个单词在那里结束，从行尾开始一个一个地贪心切下单词，要么切完整行，要么证明不存在
拆分。`L` 个字母需要 `O(L)`。

设最长行长为 B，逆向扫描使用常量匹配状态和 O(B) 行空间。基础 Java 预留四百万个字符。累积答案另需 O(N)。

注意事项：

- 从前往后、总是取最长单词的贪心是错误的：`outputon` 是 `out` + `puton`，但先取 `output` 就会剩下 `on`；
- 行很长而内存限制只有 16 MB，所以要避免复制整个输入。

答案与按前缀从前往后的动态规划做了核对，覆盖所有不超过三个单词的对话、几乎是对话的串以及随机破坏过的行。

## 优化解法

24 个字母至多产生 25 个字典树节点。用 32 位掩码记录当前匹配的词前缀。初始只有根活跃。每读一个字母，从所有活跃节点沿边转移，到达词尾时额外激活根。保留词尾节点才能继续匹配更长的词。归纳可知，根活跃恰好表示此处可以完整切分。预先计算可达掩码的转移，行末检查根。时间 O(L)，自动机和输入缓冲区占常量空间，累积输出另计。

C++、Go 和 Java 比逆向扫描更快且更省内存。Rust 也将流式算法列为第二种基础解法，它节省内存，但逆向扫描更快。

## 各语言说明

Python 反转字节串得到副本并用正则表达式的占有型重复 `*+` 匹配。前缀性质保证无需回溯。基础 Java 的字符数组约占 8 MB，避免临时复制长行。

## 题解代码

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1102_strings.cpp](1102_strings.cpp) | G++ 13.2 x64 | strings | O(L) | AC | 0.156 s | 5768 KB | 11279162 |
| [1102_strings.go](1102_strings.go) | Go 1.14 x64 | strings | O(L) | AC | 0.078 s | 11448 KB | 11279163 |
| [1102_strings.java](1102_strings.java) | Java 1.8 | strings | O(L) | AC | 0.250 s | 8372 KB | 11307280 |
| [1102_strings.py](1102_strings.py) | Python 3.12 x64 | strings | O(L) | AC | 0.140 s | 8328 KB | 11279164 |
| [1102_strings.rs](1102_strings.rs) | Rust 1.75 x64 | strings | O(L) | AC | 0.015 s | 7760 KB | 11279166 |
| [1102_strings_parsing.rs](1102_strings_parsing.rs) | Rust 1.75 x64 | strings, parsing | O(L) | AC | 0.031 s | 448 KB | 11341368 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1102_parsing_optimized.cpp](1102_parsing_optimized.cpp) | G++ 13.2 x64 | parsing | O(L) | AC | 0.031 s | 152 KB | 11341359 |
| [1102_parsing_optimized.go](1102_parsing_optimized.go) | Go 1.14 x64 | parsing | O(L) | AC | 0.046 s | 1084 KB | 11341362 |
| [1102_parsing_optimized.java](1102_parsing_optimized.java) | Java 1.8 | parsing | O(L) | AC | 0.109 s | 792 KB | 11341366 |
