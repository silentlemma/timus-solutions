# 1684. 将一个单词拆分为另一个单词的前缀

[Timus 1684](https://acm.timus.ru/problem.aspx?space=1&num=1684) · 难度 266 · strings

原题作者 Dmitry Ivankov，出自 2009 年 2 月 28 日第十届乌拉尔国立大学个人公开赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定一个词和第二个词。把第二个词切成若干段，每段都是第一个词的非空前缀，或者报告无法做到。

时间限制：0.5秒。内存限制：64MB。

## 输入

两个词，每行一个，非空，由小写拉丁字母组成，长度不超过 75000。

## 输出

若存在切分，输出 No，下一行输出用空格分隔的各段；否则输出 Yes。任何正确的切分都可以。

## 评测方式

仓库用`judging: checker`。静态测试由runner提供保存期望输出，生成测试用配置的C++参考结果。检查器自身不运行独立Accepted程序，也不判定可分性；首输出词元须大小写完全匹配参考首词。Yes只允许单词元，信任参考结论。No时检查随后每个非空词元为模式前缀、全部拼接恰为目标，不要求参考分块或最少块数。忽略空白布局，包括题面两行格式。缺片段、改字母、错误结论大小写或Yes后额外输出均失败。

## 样例

### 样例 1

输入：

```
bba
bbba
```

输出：

```
No
b bba
```

### 样例 2

输入：

```
cab
caba
```

输出：

```
Yes
```

## 解法

设 z[p] 为从第二个词的位置 p 开始、与第一个词前缀相同的最长长度：
对 word + "#" + last 求 Z 函数即可在线性时间内得到全部。从切点 p 出发，
下一段可以在 p + 1, …, p + z[p] 中任意位置结束，因为更短的前缀也都匹配。
所以可达的切点总是一整段 0, …, reach：让 p 从 0 开始、在 p ≤ reach 时前进，
并把 reach 扩展到 p + z[p]。每个新覆盖的切点 q 记住覆盖它的 p，从末尾沿这些链接回溯就得到各段。

辅助空间：教学Z版保存m+n+1个Z项及n+1个切点前驱，O(m+n)整数，加输入、组合串、输出。至多n片段内容总计n字符，片段头及加空格答案也O(n)。C++/Java/Python复制片段内容；Go字符串切片与Rust &str借用保留文本。Java还存read-all文本/StringBuilder，Python存分词字符串及装箱整数列表，Go为native int切片，Rust为usize向量。在题定字母/范围下均O(m+n)，常数不同。每切点前驱仅写一次，内层范围循环不导致平方时间。

如果扫描在第二个词结束之前停止，答案为 Yes。两词长度为 m 和 n 时为 `O(m + n)`。

注意事项：

- 每次取最长前缀可能失败：对 aab 和 aaab，贪心取 aa 后剩下 ab，而 a + aab 可行（测试 06）；
- 答案的词是反着的：No 表示存在切分；
- 答案可有75000片段：可整批组装或缓冲写切片，并非每版保存全部输出。

这里 z[p] 的下标相对于文本起点。在合并串的 Z 数组中，需要跳过模式串的 m 个字母和分隔符，对应下标为 m + 1 + p。

## 优化解法

新算法用前缀函数匹配及从后向前的最长末段贪心，替代基础版的 Z 函数和正向可达切分。字典对取前缀封闭：把最后一段向左延长，只会截短更早的合法前缀，因此可安全取最长末段。记录每个文本终点的匹配长度，逆向恢复切点并输出原串片段。紧凑链接及长度数组代替合并 Z 缓冲与输出副本。

输出/存储：前缀匹配为每个目标终点记录最长模式前缀后缀。逆向重建时在matched[end]置第31位标切点；正长度≤75000占17位，与标记不交。下一个终点更小尚未标，无需另存切点列表。C++/Go/Java/Rust经stdio/缓冲写原串切片；Python则建bytearray、复制切片扩展，最后一次写全部答案，并非流式。p片段时bytearray为n+p+3字节，至多2n+3，另可能有临时切片副本。

Go/Rust保留全部原输入、32位prefix[m]/matched[n+1]及4096输出缓冲。Python用四字节array("I")和字节输入，另O(n)输出。C++始终固定MAX_LENGTH=75000：两75001字节串、75000前缀值、75001匹配值，共750006元素字节，未计stdio/标量。Java固定两75000字节词缓冲，实际长度int数组，输入/输出各4096。固定预留与动态逻辑O(m+n)不同。各优化版仍O(m+n)时间，可组装输出或分块缓冲。

## 语言说明

在表中所列的运行中，优化版与对应基础版的比较如下。

- C++、Java、Python：用时和内存都减少。
- Go、Rust：用时相同，内存减少。

## 解答

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1684_strings.cpp](1684_strings.cpp) | G++ 13.2 x64 | strings | O(m + n) | AC | 0.031 s | 6088 KB | 11342512 |
| [1684_strings.go](1684_strings.go) | Go 1.14 x64 | strings | O(m + n) | AC | 0.031 s | 7016 KB | 11342513 |
| [1684_strings.java](1684_strings.java) | Java 1.8 | strings | O(m + n) | AC | 0.14 s | 8564 KB | 11342515 |
| [1684_strings.py](1684_strings.py) | Python 3.12 x64 | strings | O(m + n) | AC | 0.25 s | 7060 KB | 11342517 |
| [1684_strings.rs](1684_strings.rs) | Rust 1.75 x64 | strings | O(m + n) | AC | 0.015 s | 4176 KB | 11342519 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1684_greedy_strings_optimized.cpp](1684_greedy_strings_optimized.cpp) | G++ 13.2 x64 | greedy, strings | O(pattern length + text length) | AC | 0.015 s | 840 KB | 11342600 |
| [1684_greedy_strings_optimized.go](1684_greedy_strings_optimized.go) | Go 1.14 x64 | greedy, strings | O(pattern length + text length) | AC | 0.031 s | 2080 KB | 11342601 |
| [1684_greedy_strings_optimized.java](1684_greedy_strings_optimized.java) | Java 1.8 | greedy, strings | O(pattern length + text length) | AC | 0.109 s | 1260 KB | 11342663 |
| [1684_greedy_strings_optimized.py](1684_greedy_strings_optimized.py) | Python 3.12 x64 | greedy, strings | O(pattern length + text length) | AC | 0.14 s | 1432 KB | 11342605 |
| [1684_greedy_strings_optimized.rs](1684_greedy_strings_optimized.rs) | Rust 1.75 x64 | greedy, strings | O(pattern length + text length) | AC | 0.015 s | 1300 KB | 11342650 |
