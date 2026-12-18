# 1545. 以指定字母开头的单词

[Timus 1545](https://acm.timus.ru/problem.aspx?space=1&num=1545) · 难度 50 · implementation

原题作者 Evgeny Krokhalev，出自 2007 年 4 月 21 日在叶卡捷琳堡举行的第十一届乌拉尔大学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

词典中有 N ≤ 1000 个汉字，每个写作两个小写字母。给定输入的一个字母，输出以它开头的汉字。

时间限制：1 秒。内存限制：64 MB。

## 输入

首行1 ≤ N ≤ 1000。接下来N行各含恰好两个小写拉丁字母，允许重复；末行含一个拉丁查询字母。

## 输出

符合的条目，每行一个，顺序任意；没有则不输出。

## 评测方式

仓库使用语义检查器，接受满足以下条件的任意输出。 仓库检查器要求每个答案行恰含一个条目，再排序比较并保留出现次数。没有匹配项时允许空输出。匹配条目顺序不限，重复项必须保留。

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

两字节条目的过滤时间O(N)。仓库程序先保存词典或词元引用再读取查询，故工作存储O(N)，包括可能的O(N)答案缓冲。优化C++预留最大容量Nmax = 1000的数组，并非关于可变词典大小的常数空间流式算法。整段读入的版本另保留O(I)输入字节（含空白）。抽象比较循环在已保存输入输出之外仅需O(1)额外状态。Python 过滤时还创建含 O(N) 个引用的临时列表切片，即使没有匹配项也如此；总空间仍为 O(N + I)。

## 优化解法

C++ 优化版将双字母词条保存为局部数组中的三字节 C 字符串，而非 std::string。使用 scanf("%2s") 读取，使用 puts 输出匹配项，保留输入顺序和重复匹配项。

Java 优化版把双字母词条存为字节数组，以 256 字节块读入并一次写出答案数组，不使用 Scanner 或字典字符串。Rust 优化版保存字节对，通过小型 BufWriter 输出。两者均保留原顺序和重复的匹配词条。

记录对比：C++：时间相同、内存更少; Java：时间相同、内存更少; Rust：时间和内存均更低. 这些来自评测的成对测量，不保证跨平台加速。

## 各语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)：五个语言族均为前十或前 15%，内存低于 1024 KB 时仅比较时间。同一编译器有 1–10 个合格对手时，以第一/第二/第三参考及 15% 容差替代排名，时间至少允许一个显示刻度。对手低于 0.015 s 的运行在选择样本前排除；候选本身低于 0.015 s 则按 0.015 s 比较。并列共享名次。

易读基础实现已为 Python 提供满足标准且源代码已验证的语言族覆盖，因此这些语言族不需要额外快速文件。表格保留每个剩余实现自己的Accepted及成对测量。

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
| [1545_implementation_optimized.java](1545_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 416 KB | 11339561 |
| [1545_implementation_optimized.rs](1545_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 196 KB | 11303760 |
