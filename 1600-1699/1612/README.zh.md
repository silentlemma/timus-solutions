# 1612. 电车论坛

[Timus 1612](https://acm.timus.ru/problem.aspx?space=1&num=1612) · 难度 152 · strings

原题作者 Alexander Ipatov，由 Denis Musin 准备，出自 2008 年 3 月 29 日第十二届乌拉尔竞技编程锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

论坛上一条不超过 10000 个字符的消息由小写拉丁字母、空格、换行和标点 `. , - : ! ?` 组成。若其中单词 `tram`
出现得比 `trolleybus` 多，作者是电车司机；反之是无轨电车司机；否则是公交车司机。单词是由字母组成的连续片段。
这条消息是谁写的？

时间限制：0.5 秒。内存限制：64 MB。

## 输入

消息。

## 输出

`Tram driver`、`Trolleybus driver` 或 `Bus driver`。

## 评测方式

仓库测试比较完整输出文本，仅忽略末尾空白。应保留有意义的空格、换行、大小写及标点。

## 样例

### 样例 1

输入:

```
tram? tramway, tram!
```

输出:

```
Tram driver
```

### 样例 2

输入:

```
trolleybus-tram
trams trolleybus.
```

输出:

```
Trolleybus driver
```

### 样例 3

输入:

```
tram:trolleybus
tramway trolleybuses!
```

输出:

```
Bus driver
```

## 解法

在每个非字母字符处把消息切成单词，分别统计等于 `tram` 和 `trolleybus` 的单词个数并比较：`O(n)`。
答案已在生成的消息上与独立实现对比过。

注意事项：

- 只统计完整目标词：样例2、3中的`trams`、`tramway`和`trolleybuses`均不匹配；
- 标点也分隔单词，所以 `tram-tram` 中有两个 tram，`tram,trolleybus` 中各有一个（测试 06 和 07）；
- 两个数相等（包括都为零）时是公交车司机。

## 优化解法

`1612_strings_optimized.go`. 用两个流式单词状态识别 tram 与 trolleybus。仅小写 ASCII 字母组成单词，分隔符和 EOF 结束单词。避免完整输入字符串及 FieldsFunc 词列表，保留整词语义。I 个字节下 O(I) 时间、常数额外空间。 以 Go 1.14 syscall.Read/Write 使用有界 256 字节输入及 64 字节输出缓冲，重试 EINTR、部分写入并处理零字节 EOF，移除 fmt/bufio/os.File 初始化开销。Linux 测试和 Windows 交叉构建验证功能及构建；下列配对内存指标来自我们精确源在 Windows 评测的 Accepted。保留清晰教学源。

与 `1612_strings.go` 相比：时间 0.031 s → 0.015 s；内存 1124 KB → 296 KB。

优化的 C++ 解法把单词收集在一个固定的 11 字节 `char` 数组中，而不是
`std::string`：只有不超过 10 个字母（`trolleybus` 的长度）的单词才可能匹配，所以
第 10 个之后的字母只计数、不保存。它用范围比较判断字母，而不是 `islower`：
[1612_strings_optimized.cpp](1612_strings_optimized.cpp)。

优化的 Java 解法从 4 KB 缓冲区中读取字节，而不是把整条消息收集到 `StringBuilder`
里再用正则表达式切分。对当前单词，它只记录长度以及它是否仍是 `tram` 和
`trolleybus` 的前缀，因此从不保存任何单词：[1612_strings_optimized.java](1612_strings_optimized.java)。

### 实测改进

下列C++与Java降低比例是相对所列基础版的历史配对观测，不是通用准入规则。所有当前优化文件都有精确源Accepted。Python #11328576为0.078秒/732KB，基础#11288253为0.093秒/444KB：时间约低16.13%，内存约高64.86%，任一指标均未降低30%。它因内存低于1024KB而按统一时间排名规则通过。百分比或一次有噪声的计时刻度不保证跨平台加速；基础源文件保留。

- `1612_strings_optimized.cpp`: 时间降低 +0.00%; 内存降低 +56.41%; 基础版本: `1612_strings.cpp`.

- `1612_strings_optimized.java`: 时间降低 +14.68%; 内存降低 +51.90%; 基础版本: `1612_strings.java`.

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1612_strings_optimized.py`. 用字节转换表分隔 ASCII 单词，替代正则表达式，保留原来的单词边界。 独立程序先刷新两个输出流，再调用 os._exit(0)，在完整答案写出后跳过解释器清理。这只改变进程结束方式，不改变数学算法；简单版本仍保留。

Accepted #11328576 (Python 3.12 x64): **0.078 s / 732 KB**. 历史对照: `1612_strings.py` (Python 3.12 x64) — 0.093 s / 444 KB (#11288253).

## 各语言说明

令I为输入ASCII字节数（表中O(n)的n），L为最长单词长度，W为单词数。每版耗时O(I)，包括EOF结束末词。教学C++流式读取，但保留不断增长的std::string，需O(L)空间；clear()后容量仍可达到最长词。优化C++仅用11字节数组保存至多十个字母，另计完整长度，故即使有10000字母非匹配词也只需O(1)空间。

教学Go保留全部输入、字符串转换副本和含W个子串的FieldsFunc切片，O(I+W)空间。教学Java保留StringBuilder、复制的String及正则split结果，O(I+W)。教学Python保存正则findall词表，O(I+W)；优化字节转换仍读取全文，生成转换字节串及split词表，也为O(I+W)，另加256字节表。字节转换与os._exit改变常数/退出而不改变此空间阶。Rust保留完整输入String，O(I)，但split迭代器借用切片，不收集词向量，扫描状态O(1)。

优化Go用256字节输入、64字节输出缓冲及两个前缀标志和长度计数；优化Java用4096字节输入缓冲和相同识别状态，额外空间均O(1)。只匹配完整ASCII词，超长词不匹配，分隔符重置状态，EOF也在无末尾换行时结束单词。新增测试覆盖256/4096字节缓冲边界。

2026-10-31归档注释记录Go/Rust教学覆盖。当前缓存中C++、Go、Python、Rust教学版符合，Java由流式优化版覆盖，所有优化行符合。统一采用[排名标准](../../RATING_CRITERIA.md)：内存严格小于1024KB时仅检查时间；教学Go为1124KB，仍检查两项。不以改善30%单独准入。源代码、有意义注释及编译器、Accepted、时间、内存配对不变。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1612_strings.cpp](1612_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 156 KB | 11288250 |
| [1612_strings.go](1612_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1124 KB | 11288251 |
| [1612_strings.java](1612_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 840 KB | 11288255 |
| [1612_strings.py](1612_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.093 s | 444 KB | 11288253 |
| [1612_strings.rs](1612_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.015 s | 232 KB | 11288257 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1612_strings_optimized.cpp](1612_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 68 KB | 11305846 |
| [1612_strings_optimized.java](1612_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 404 KB | 11305849 |
| [1612_strings_optimized.go](1612_strings_optimized.go) | Go 1.14 x64 | strings | O(I) time; O(1) space | AC | 0.015 s | 296 KB | 11328278 |
| [1612_strings_optimized.py](1612_strings_optimized.py) | Python 3.12 x64 | strings | O(n) | AC | 0.078 s | 732 KB | 11328576 |
