# 1370. 读取环形数字窗口

[Timus 1370](https://acm.timus.ru/problem.aspx?space=1&num=1370) · 难度 89 · implementation

原题作者 Stanislav Vasiliev，出自 2005 年 4 月 19–24 日在叶卡捷琳堡举行的第九届乌拉尔大学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

轮子边缘写着 N 个数字（11 ≤ N ≤ 1000），窗口显示 10 个连续的数字，起初是第 1 到第 10 个。每响一声，轮子转过一个
数字，所以一声之后窗口显示第 2 到第 11 个数字。已知响了 M 声（1 ≤ M ≤ 32 767），输出窗口中的 10 个数字。

时间限制：1 秒。内存限制：64 MB。

## 输入

N 和 M，然后是 N 个数字，每行一个。

## 输出

窗口中的 10 个数字，包括前导零。

## 评测方式

exact 文本运行器统一 CRLF、CR 为 LF，去掉各完整输出末尾空白，再逐字比较余下内容。前导零、有意义空格和内部换行均重要。

## 样例

### 样例 1

输入：

```
11 9
0
1
2
3
4
5
6
7
8
9
0
```

输出：

```
9001234567
```

## 解法

响 M 声之后，窗口从第 M 个数字开始（从 0 计数），而轮子是一圈，所以答案就是 i = 0 … 9 时的第 (M + i) mod N 个
数字。读入之后 `O(1)`。

注意事项：

- M 可能比 N 大很多倍（测试 05）；
- 窗口可能跨过最后一个数字（样例）；
- 答案按数字输出，保留前导零（测试 03）。

基础流式 Python 变体令 start=M mod N，读取第 i 位时，仅在 offset=(i-start) mod N 小于10时保存到该输出偏移。N>=11 保证十个偏移不同，保留回绕与前导零，无轮盘列表。O(N)工作，十字节答案加有界65536字节解析块、拆分 token 和未完成 token。只解码答案，os._exit(0) 前刷新 stdout，不保证可移植整进程时间或内存收益。保留易读版。

## 优化解法

Java 替代版手工解析数值，以字节保存轮盘数字，一次数组写出所选十位，保留环形窗口索引。

C++ 替代版将数字字符读入固定数组，以 putchar 输出所选十位，无数值转换或输出 std::string。

Rust 优化版. 把转动化为 start=M mod N。读到第 i 位时，仅当 offset=(i-start) mod N 小于十才存入该输出位置。N>=11 保证十个位置互异且各填一次。保留环绕和前导零，不再存整个轮子。时间 O(N)，十个输出字节。 使用固定十字节数组和 O(1) 数值状态，以 ASCII 字节直接输出，不构造输出 String。 Rust 版本通过 C 运行库读写，不保留解码后的输入 String，也不构造格式化的输出 String。保留简单版本及其 Accepted。

## 各语言说明

采用[公共标准](../../RATING_CRITERIA.md)。两个 C++ 与两个 CPython 均达标；Java 由替代版覆盖，独立易读基础保留教学。Go 经精确编译器稀疏参考比较两项均过。Rust 明确使用同族合适旧版本，两个源码按数值排名达标。当前表行是精确源码成对观察，不是启动或内存收益的受控证据。

读取所有数字需 O(N)，含 I 输入字节为 O(I+N)；只有读完后的十次查询是 O(1)。简单 C++/Go/Java 保存 O(N) 轮盘数据及有界缓冲；Python/Rust 保留完整输入和数字引用，O(I+N)。优化 Java 保留 O(N) 字节及固定缓冲。优化 C++ 使用固定 1000 字节数组，O(MAX_N)，在本题上限下为常量。替代 Rust 保存十个答案字节与常数数值状态，空间 O(1)。流式 Python 保存十个答案字节、65536 字节解析块、拆分词元和未完成词元，空间 O(B+L)，B 为块大小、L 为部分词元长度，避免额外的轮盘数组。暂停的词元生成器仍可能保留包含整个常规输入的块及记号。

表格角色遵循[实现规则](../../IMPLEMENTATION_POLICY.md)。基础表保留易读实现与有用的不同算法；达标基础版已覆盖对应语言。单独优化行先按记录时间、同时间再按更小内存选择。历史调优文件名不改变当前表格角色。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|---|---|---|---|---|---|---|---|
| [1370_implementation.cpp](1370_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 196 KB | 11285595 |
| [1370_implementation.go](1370_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1108 KB | 11285596 |
| [1370_implementation.java](1370_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.125 s | 1892 KB | 11285599 |
| [1370_implementation.py](1370_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 404 KB | 11285597 |
| [1370_implementation.rs](1370_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 244 KB | 11285600 |
| [1370_implementation_parsing.py](1370_implementation_parsing.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 776 KB | 11340809 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|---|---|---|---|---|---|---|---|
| [1370_implementation_optimized.cpp](1370_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 120 KB | 11303744 |
| [1370_implementation_optimized.java](1370_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 340 KB | 11303603 |
| [1370_implementation_optimized.rs](1370_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 52 KB | 11324865 |
