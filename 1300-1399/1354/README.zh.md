# 1354. 回文，又是回文

[Timus 1354](https://acm.timus.ru/problem.aspx?space=1&num=1354) · 难度 138 · strings

原题作者 Denis Nazarov，出自 2005 年 3 月中学生锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定一个最多 10 000 个拉丁字母的单词 S1，求最短的非空单词 S2，使 S1S2 是回文，并输出 S1S2。

时间限制：1 秒。内存限制：64 MB。

## 输入

一行，单词 S1。

## 输出

单词 S1S2。

## 评测方式

精确比较（`judging: exact`）：大小写及内部字符必须一致，忽略末尾空白。输出须为追加非空词得到的最短回文。

## 样例

### 样例 1

输入：

```
No
```

输出：

```
NoN
```

### 样例 2

输入：

```
OnLine
```

输出：

```
OnLineniLnO
```

### 样例 3

输入：

```
AbabaAab
```

输出：

```
AbabaAababA
```

## 解法

若 S1S2 是回文且 S2 不长于 S1，则 S2 是 S1 某个前缀的反转，而 S1 去掉这个前缀后剩下的部分本身必须是回文。所以
最短的 S2 来自 S1 中从位置 1 或之后开始的最长回文后缀：S2 必须非空，因此即使 S1 本身是回文也不能直接使用。

设 T 为 S1 去掉首字母后的部分，T 的后缀 X 是回文，当且仅当 X 同时是 reverse(T) 的前缀。对
reverse(T) + `#` + T 计算前缀函数，最后一个值就是最长这种后缀的长度 L，答案是 S1 后接 S1 前 |S1| − L 个字母
的反转。`O(|S1|)`。

注意事项：

- 回文也仍需添加一个字母：`abcba` 得到 `abcbabcba`（测试 05）；
- 单个字母会被重复一次，因为空的尾部也算回文（测试 04）；
- 大写和小写是不同的字母（测试 03 和 07）；
- 直接检查每个后缀，在同一字母的长串上可能需要 10⁸ 步（生成测试 4）。

在 300 个最多 12 个字母的随机单词上，与直接枚举前缀长度的结果比较过；生成的测试也检查了答案是回文且不存在更短的
补充。

## 优化解法

`1354_strings_optimized.py`. 两个 Python 文件都已使用原生列表保存前缀长度。基础版读取文本并构造 reverse(T) + `#` + T；优化版读取字节，仅为 reverse(S1) 建表，匹配真后缀并追加未匹配的逆序后缀。跳过首字节保证原词已为回文时仍需非空扩展。时间和空间 O(N)，保留易读构造。

精确源代码 CPython 3.12 Accepted #11326670：0.078 s / 892 KB。2026-11-20 保存的当前语言族编译器组比较：时间排名 1/69，内存排名 1/69。低于 1024 KB，严格收录只看时间。

- `1354_strings_optimized.py`: 0.078 s / 892 KB; 保留的教学基础版 `1354_strings.py` (Python 3.12 x64): 0.109 s / 1216 KB; 时间变化 -28.4%; 内存变化 -26.6%.

优化的 C++ 解法不构造长约 2·|S1| 的字符串 reverse(T) + `#` + T。它只对
reverse(S1) 求前缀函数，通过 S1 的倒序下标读取字母，然后以 T 为文本运行
Knuth–Morris–Pratt 的匹配阶段：读完最后一个字母时的匹配长度就是 L。表用
`unsigned short` 存，每项两个字节，因为单词最多 10 000 个字母，匹配长度最多
9999。单词用 `scanf` 读入固定数组并用 `fputs` 输出，补上的字母再用 `putchar`
逐个输出，都不经过 `iostream`：{1354_strings_optimized.cpp}。

优化的 Go 解法不构造长约 2·|S1| 的字符串 reverse(T) + `#` + T。它只对
reverse(S1) 求前缀函数，通过 S1 的倒序下标读取字母，然后以 T 为文本运行
Knuth–Morris–Pratt 的匹配阶段：读完最后一个字母时的匹配长度就是 L。表用 `uint16`
存，每项两个字节，因为单词最多 10 000 个字母，匹配长度最多 9999；答案通过
`bufio.Writer` 写出，不再拼成字符串：{1354_strings_optimized.go}。

优化的 Java 解法不构造长约 2·|S1| 的字符串 reverse(T) + `#` + T。它只对
reverse(S1) 求前缀函数，通过 S1 的倒序下标读取字母，然后以 T 为文本运行
Knuth–Morris–Pratt 的匹配阶段：读完最后一个字母时的匹配长度就是 L。表是
`char[]`，每项两个字节，因为单词最多 10 000 个字母，匹配长度最多 9999；答案通过
`BufferedWriter` 写出，不再拼成字符串：{1354_strings_optimized.java}。

### 实测改进

成对测量描述观察到的变化，没有普遍改善 30% 的要求。Python 时间降低 28.4%，内存降低 26.6%；下列其余变化均对应各自基础版。保留简单源代码。负的降低比例表示开销增加。

准入适用统一的[标准](../../RATING_CRITERIA.md)：只有严格小于 1024 KB 才不比较内存；恰好 1024 KB 须比较两项。排除快于 0.015 s 的对手，仅自己的时间取下限。优化 Python 时间 1/69 通过；Java 16/110 通过前 15% 门槛 17，二者教学基础版不通过。C++ 基础/优化时间 1/114 通过。Go 有三个相同编译器对手，第三参考给基础版限额 0.8625 s / 9531.20 KB；两版均通过，优化 Go 小于 1024 KB 只需时间。Rust 有一个相同编译器对手，自身 0.031 s / 336 KB 通过 0.062 s 时间限额。没有单独第一名或改善准入要求。

- `1354_strings_optimized.cpp`: 时间降低 +0.00%; 内存降低 +67.68%; 基础版本: `1354_strings.cpp`.

- `1354_strings_optimized.go`: 时间降低 +0.00%; 内存降低 +37.66%; 基础版本: `1354_strings.go`.

- `1354_strings_optimized.java`: 时间降低 +26.90%; 内存降低 +30.42%; 基础版本: `1354_strings.java`.



## 各语言说明

- 五种解答都对字节或字符使用同样的前缀函数。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1354_strings.cpp](1354_strings.cpp) | G++ 13.2 x64 | strings | O(len(S1)) | AC | 0.015 s | 396 KB | 11285248 |
| [1354_strings.go](1354_strings.go) | Go 1.14 x64 | strings | O(len(S1)) | AC | 0.031 s | 1540 KB | 11285253 |
| [1354_strings.java](1354_strings.java) | Java 1.8 | strings | O(len(S1)) | AC | 0.171 s | 960 KB | 11285261 |
| [1354_strings.py](1354_strings.py) | Python 3.12 x64 | strings | O(len(S1)) | AC | 0.109 s | 1216 KB | 11285257 |
| [1354_strings.rs](1354_strings.rs) | Rust 1.75 x64 | strings | O(len(S1)) | AC | 0.031 s | 336 KB | 11285267 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1354_strings_optimized.cpp](1354_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(len(S1)) | AC | 0.015 s | 128 KB | 11304449 |
| [1354_strings_optimized.go](1354_strings_optimized.go) | Go 1.14 x64 | strings | O(len(S1)) | AC | 0.031 s | 960 KB | 11304450 |
| [1354_strings_optimized.java](1354_strings_optimized.java) | Java 1.8 | strings | O(len(S1)) | AC | 0.125 s | 668 KB | 11304452 |
| [1354_strings_optimized.py](1354_strings_optimized.py) | Python 3.12 x64 | strings | O(len(S1)) | AC | 0.078 s | 892 KB | 11326670 |

\* 已接受；尚未达到排名目标，此版本仍可继续优化。
