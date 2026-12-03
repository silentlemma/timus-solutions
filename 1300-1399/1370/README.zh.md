# 1370. 读取环形数字窗口

[Timus 1370](https://acm.timus.ru/problem.aspx?space=1&num=1370) · 难度 89 · implementation

原题作者 Stanislav Vasiliev，出自 2005 年 4 月 19–24 日在叶卡捷琳堡举行的第九届乌拉尔大学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前注释修订的 Accepted。** `1370_implementation_optimized.py` — #11335769, 0.062 s / 732 KB. 可执行算法未改变。每组时间与内存来自对应精确源码的同一次提交；下方此前的比较仅作历史记录。

## 任务

轮子边缘写着 N 个数字（11 ≤ N ≤ 1000），窗口显示 10 个连续的数字，起初是第 1 到第 10 个。每响一声，轮子转过一个
数字，所以一声之后窗口显示第 2 到第 11 个数字。已知响了 M 声（1 ≤ M ≤ 32 767），输出窗口中的 10 个数字。

时间限制：1 秒。内存限制：64 MB。

## 输入

N 和 M，然后是 N 个数字，每行一个。

## 输出

窗口中的 10 个数字，包括前导零。

## 评测方式

仓库测试比较完整输出文本，仅忽略末尾空白。应保留有意义的空格、换行、大小写及标点。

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

## 优化解法

优化的 Java 解法用手工解析代替 `Scanner`，把数字存成字节，并把窗口里的十个
数字作为一个字节数组输出：0.093 s，而不是 0.125 s；340 KB，而不是 1892 KB。

优化的 C++ 解法把数字当作字符读入定长数组，并用 `putchar` 输出其中十个，不转换成
整数，也不使用 `std::string`：120 KB，而不是 196 KB，时间不变。

`1370_implementation_optimized.py`. 把转动化为 start=M mod N。读到第 i 位时，仅当 offset=(i-start) mod N 小于十才存入该输出位置。N>=11 保证十个位置互异且各填一次。保留环绕和前导零，不再存整个轮子。时间 O(N)，十个输出字节。 使用十位 bytearray 和 65536 字节分块解析。仍有解析块和记号存储，但不保留 N 元素数字列表，只解码十字节答案。 独立评测程序在 os._exit(0) 前显式刷新 stdout，跳过常规解释器清理。当前 CPython Accepted #11335769 使用 732 KB，简单 CPython 版 #11285597 使用 404 KB：当前版本多 328 KB，两者时间均为 0.062 s。不保存整个轮子并不保证整个进程的内存测量更低，解析器仍保留块和词元。下方此前 PyPy 的 244 KB 结果为历史观察。单独改变退出方式不改进渐近复杂度，运行环境收益也不保证跨平台成立。简单版本保持不变。

**仅修改注释并重新提交之前的历史测量。** 与 `1370_implementation.py` 相比：时间 0.062 s → 0.14 s；内存 404 KB → 244 KB。

`1370_implementation_optimized.rs`. 把转动化为 start=M mod N。读到第 i 位时，仅当 offset=(i-start) mod N 小于十才存入该输出位置。N>=11 保证十个位置互异且各填一次。保留环绕和前导零，不再存整个轮子。时间 O(N)，十个输出字节。 使用固定十字节数组和 O(1) 数值状态，以 ASCII 字节直接输出，不构造输出 String。 Rust 版本通过 C 运行库读写，不保留解码后的输入 String，也不构造格式化的输出 String。保留简单版本及其 Accepted。

**仅修改注释并重新提交之前的历史测量。** 与 `1370_implementation.rs` 相比：时间 0.015 s → 0.015 s；内存 244 KB → 52 KB。

## 各语言说明

适用统一[标准](../../RATING_CRITERIA.md)，没有单独第一名或改善 30% 准入。只有严格小于 1024 KB 才不比较内存；恰好 1024 KB 须比较两项。排除快于 0.015 s 的对手，仅自己的时间取下限。C++ 基础/优化时间 1/133 通过。Go 有两个相同编译器对手，第二参考给出 0.046 s / 1628.40 KB 限额，0.015 s / 1108 KB 须比较且通过两项。优化 Java 时间 14/165 通过前 15% 门槛 25；基础两项名次 92/165、42/165 均不通过。Python 基础时间 5/179 通过。此前 PyPy 的时间名次 170/179（门槛 27）是历史结果。当前分块读取 CPython 提交 #11335769 达到目标；其配对指标和当前标记列于表格。Rust 在同语言旧编译器回退中有两个合格对手，两版时间 1/3 均通过，不是空样本或改善准入。保留各运行时成对测量及有意义的简单版。

读取所有数字需 O(N)，含 I 输入字节为 O(I+N)；只有读完后的十次查询是 O(1)。简单 C++/Go/Java 保存 O(N) 轮盘数据及有界缓冲；Python/Rust 保留完整输入和数字引用，O(I+N)。优化 Java 保留 O(N) 字节及固定缓冲。优化 C++ 使用固定 1000 字节数组，O(MAX_N)，在本题上限下为常量。优化 Rust 保存十个答案字节与常数数值状态，空间 O(1)。优化 Python 保存十个答案字节、65536 字节解析块、拆分词元和未完成词元，空间 O(B+L)，B 为块大小、L 为部分词元长度，不保留轮盘。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1370_implementation.cpp](1370_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 196 KB | 11285595 |
| [1370_implementation.go](1370_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1108 KB | 11285596 |
| [1370_implementation.java](1370_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.125 s | 1892 KB | 11285599 |
| [1370_implementation.py](1370_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 404 KB | 11285597 |
| [1370_implementation.rs](1370_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 244 KB | 11285600 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1370_implementation_optimized.cpp](1370_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 120 KB | 11303744 |
| [1370_implementation_optimized.java](1370_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 340 KB | 11303603 |
| [1370_implementation_optimized.py](1370_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 732 KB | 11335769 |
| [1370_implementation_optimized.rs](1370_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 52 KB | 11324865 |