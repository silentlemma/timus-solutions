# 1545. 以指定字母开头的单词

[Timus 1545](https://acm.timus.ru/problem.aspx?space=1&num=1545) · 难度 50 · implementation

原题作者 Evgeny Krokhalev，出自 2007 年 4 月 21 日在叶卡捷琳堡举行的第十一届乌拉尔大学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

词典中有 N ≤ 1000 个汉字，每个写作两个小写字母。给定输入的一个字母，输出以它开头的汉字。

时间限制：1 秒。内存限制：64 MB。

## 输入

首行1 ≤ N ≤ 1000。接下来N行各含恰好两个小写拉丁字母，允许重复；末行含一个小写拉丁查询字母。

## 输出

符合的条目，每行一个，顺序任意；没有则不输出。

## 评测方式

仓库使用语义检查器，接受满足以下条件的任意输出。 仓库检查器将输出分为记号，排序后比较列表并保留出现次数。匹配条目顺序不限，重复项必须保留。

## 样例

### 样例 1

输入:

```
7
az
aa
ba
ac
aa
zz
za
a
```

输出:

```
az
aa
ac
aa
```

## 解法

把每个条目的首字母与输入的字母比较，按输入顺序输出匹配项。`O(N)`。

注意事项：

- 没有匹配时输出为空（测试 02、05）；
- 出现两次的条目要输出两次（测试 03）；
- 字母必须在首位：出现在第二位不算（测试 05）。

两字节条目的过滤时间O(N)。仓库程序先保存词典或词元引用再读取查询，故工作存储O(N)，包括可能的O(N)答案缓冲。优化C++预留最大容量Nmax = 1000的数组，并非关于可变词典大小的常数空间流式算法。整段读入的版本另保留O(I)输入字节（含空白）。扫描本身在已保存输入输出之外仅需O(1)额外状态。

## 优化解法

优化的 C++ 解法把两个字母的条目存放在局部的三字节 C 字符串数组中，而不是
`std::string`，用 `scanf("%2s")` 读入、用 `puts` 输出：120 KB，而不是 392 KB，时
间不变。

优化Java用字节数组保存双字母条目，按256字节块读入并写一个答案数组，无Scanner或词典字符串。其Accepted #11303759为0.109 s /392 KB，简单Java #11287558为0.093 s /1804 KB：内存更低、记录时间更高，而非相同时间。优化Rust保存字节对并使用小BufWriter：0.015 s /196 KB，对比0.046 s /236 KB。这些是独立观测运行，不保证每次加速。

`1545_implementation_optimized.py`. 保留词典筛选及原有顺序、重复项。分割原始字节，用 startswith 检查单字母前缀，以 bytes 连接匹配项。不保留解码词典或单独的匹配文本列表，但记号列表、切片引用和拼接答案仍需 O(N) 空间，因为每个条目长二。时间 O(N)。 独立评测程序在 os._exit(0) 前显式刷新 stdout，跳过常规解释器清理。其自身 Accepted 记录证明内存收益。单独改变退出方式不改进渐近复杂度，运行环境收益也不保证跨平台成立。简单版本保持不变。

与 `1545_implementation.py` 相比：时间 0.062 s → 0.14 s；内存 460 KB → 216 KB。

## 各语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)：五个语言族均为前十或前 15%，内存低于 1024 KB 时仅比较时间。同一编译器有 1–10 个合格对手时，以第一/第二/第三参考及 15% 容差替代排名，时间至少允许一个显示刻度。对手低于 0.015 s 的运行在选择样本前排除；候选本身低于 0.015 s 则按 0.015 s 比较。并列共享名次。30% 改善或单独的语言第一名目标已不是准入路径。

未改动的简单C++、Go和CPython已达标；Java和Rust由独立优化文件覆盖。独立优化Python的Accepted使用PyPy，虽内存更低，记录时间未达共同目标，故保留星号。内存低于1024 KB时只比较时间。保留两份有实质区别的Python，不把更快基础版指标转给PyPy源码。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1545_implementation.cpp](1545_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 392 KB | 11287555 |
| [1545_implementation.go](1545_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.031 s | 1104 KB | 11287556 |
| [1545_implementation.java](1545_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 1804 KB | 11287558 |
| [1545_implementation.py](1545_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 460 KB | 11287557 |
| [1545_implementation.rs](1545_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.046 s | 236 KB | 11287559 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1545_implementation_optimized.cpp](1545_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 120 KB | 11303617 |
| [1545_implementation_optimized.java](1545_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.109 s | 392 KB | 11303759 |
| [1545_implementation_optimized.rs](1545_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 196 KB | 11303760 |
| [1545_implementation_optimized.py](1545_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(N) | AC | 0.14 s | 216 KB | 11324837 |

\* Accepted；尚未达到排名目标，该版本仍有优化空间。
