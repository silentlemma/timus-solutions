# 1038. 统计大小写错误

[Timus 1038](https://acm.timus.ru/problem.aspx?space=1&num=1038) · 难度 489 · implementation

原题作者 Alexander Galperin，出自 2000 年 10 月第五届乌拉尔国立大学团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

一段不超过 10000 个字符的文本由拉丁字母、数字、标点 `. , ; : - ! ?` 和空白字符组成。单词是极长的连续字母
串；任何其他字符（包括换行符）都会结束单词。句子以 `.`、`?` 或 `!` 结束；文本开头也开始一个句子。统计两类
错误：

- 句子的第一个字母是小写；
- 大写字母不是所在单词的第一个字母（每个这样的字母算一个错误）。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

文本，可能有多行。

## 输出

错误的个数。

## 评测方式

按记号逐一比较输出，多余的空白字符不影响结果。

## 样例

### 样例 1

输入：

```
This sentence iz correkt! -It Has,No mista;.Kes et oll.
But there are two BIG mistakes in this one!
and here is one more.
```

输出：

```
3
```

### 样例 2

输入：

```
hello. World? yes!
OK, fine.
```

输出：

```
3
```

## 题解

对字符扫描一遍，维护两个标志：

- `new_sentence`——从文本开头或上一个 `.`、`?`、`!` 以来还没有出现过字母；
- `in_word`——前一个字符是字母。

遇到字母时：若为小写且 `new_sentence` 为真，是第一类错误；若为大写且 `in_word` 为真，是第二类错误。然后清除
`new_sentence`、设置 `in_word`。其他字符清除 `in_word`，句末符号设置 `new_sentence`。长度为 `L` 的文本
`O(L)`。

扫描状态只有两个标志和计数器，为常数。总辅助空间由读取方式决定：简单
Go/Python/Rust 保存全文，占 `O(L)`；C++ 使用 stdio，Java 使用固定大小
BufferedInputStream，缓冲空间为与 `L` 无关的 `O(1)`。优化的分块读取
也只保留固定缓冲和状态。

注意事项：

- 句子的第一个字母不一定在句子最开头：前面可能有数字、空格或其他标点（`2nd place.` 在 `n` 处有错误）；
- 数字不是字母，所以 `3Rd` 中的单词是以大写字母开头的 `Rd`，没有错误；
- 整个输入都是文本：要读到结尾，包括换行符。

## 优化解法

Go/Python 保留两标志扫描，改读有界4096字节块，标志跨块保留，词或句首跨块仍精确。Go 直接判断 ASCII 范围；Python 用256字节分类表 translate 后扫描小整数类别，表表示 ASCII 而非题目答案。数字空白结束单词，只有 .?! 开新句。时间 O(L)，额外存储固定。收录仍由真实判题指标决定，尤其 Python 启动可能占主导。保留简单文件；C++、Java、Rust 复用符合标准的基础版。

通过评测的 Python 3.12 x64 版本耗时 0.078 秒，基础版为 0.109 秒，内存为 496 KB，基础版为 364 KB。

C++、Java、Rust 保留符合要求的教学源码。统一
[排名标准](../../RATING_CRITERIA.md) 对它们低于 1 MiB 的测量只比较
时间；Rust 使用精确编译器小样本参考。这些基础版的历史测量与独立
优化 Rust 的 Accepted 分开保留。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1038_implementation_parsing_optimized.rs`：读取原生输入块，在补充缓冲
时保留句首/单词标志，不保存全文。答案非负；源码仅有一个无符号
`u64` 十进制输出函数和写换行的字节函数，没有有符号数值输出函数。
输入、输出缓冲有界；返回前完成部分原生写入。ASCII 分类规则不变。

Accepted #11329194 (Rust 1.75 x64): **0.015 s / 60 KB**. 历史对照: `1038_implementation.rs` (Rust 1.75 x64) — 0.031 s / 252 KB (#11278496).

`1038_implementation_parsing_optimized.rs`：当前修订修正脱离调用位置的安全注释，并为不变的 ASCII 和十进制长度常量命名。Accepted #11329194（0.015 s / 60 KB）属于前一修订；注释及常量命名修改的当前源代码等待自己的精确源码 Accepted。

## 各语言说明

以下说明针对基础实现。

- 各语言都整体读入输入（逐字节或作为一个字符串），并执行同样的双标志扫描。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1038_implementation.cpp](1038_implementation.cpp) | G++ 13.2 x64 | implementation | O(L) | AC | 0.015 s | 108 KB | 11278488 |
| [1038_implementation.go](1038_implementation.go) | Go 1.14 x64 | implementation | O(L) | AC | 0.031 s | 1052 KB | 11278490 |
| [1038_implementation.java](1038_implementation.java) | Java 1.8 | implementation | O(L) | AC | 0.109 s | 392 KB | 11278493 |
| [1038_implementation.py](1038_implementation.py) | Python 3.12 x64 | implementation | O(L) | AC | 0.109 s | 364 KB | 11278492 |
| [1038_implementation.rs](1038_implementation.rs) | Rust 1.75 x64 | implementation | O(L) | AC | 0.031 s | 252 KB | 11278496 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1038_implementation_optimized.go](1038_implementation_optimized.go) | Go 1.14 x64 | implementation | O(L) | AC | 0.015 s | 292 KB | 11315352 |
| [1038_implementation_optimized.py](1038_implementation_optimized.py) | Python 3.12 x64 | implementation | O(L) | AC | 0.078 s | 496 KB | 11315358 |
| [1038_implementation_parsing_optimized.rs](1038_implementation_parsing_optimized.rs) | Rust 1.75 x64 | implementation, parsing | O(text length) time; O(1) state + bounded I/O buffers | AC | 0.015 s | 48 KB | 11331129 |
