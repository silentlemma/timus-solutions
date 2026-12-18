# 1201. 用方括号标出一个日期的月历

[Timus 1201](https://acm.timus.ru/problem.aspx?space=1&num=1201) · 难度 365 · implementation

原题作者 Alexander Klepinin，出自 2002 年 3 月乌拉尔国立大学团体赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定 1600 年到 2400 年之间的一个日期，打印它所在月份的月历：七行，从星期一到
星期日，每周一列，给定日期用方括号括起来。闰年按格里高利历规则判断。

闰年当且仅当年份可被 4 整除，且不能被 100 整除或也能被 400 整除。

时间限制：1 秒。内存限制：64 MB。

## 输入

输入为一个有效日期的三个整数：日 d（1 ≤ d ≤ 31）、月 m（1 ≤ m ≤ 12）、年 y（1600 ≤ y ≤ 2400）。

## 输出

按样例格式输出恰好七行。每行以 `mon` … `sun` 开头；每周占五个字符，最后一周占
四个，但含有括号日期的格子仍占五个。日期数字在两个空格之后右对齐占两个字符。
给定日期前后的空格分别换成 `[` 和
`]`。

## 评测方式

仓库测试比较完整输出文本，仅忽略末尾空白。应保留有意义的空格、换行、大小写及标点。

## 样例

### 样例 1

输入：

```
9 2 2024
```

输出：

```
mon        5   12   19   26
tue        6   13   20   27
wed        7   14   21   28
thu   1    8   15   22   29
fri   2  [ 9]  16   23     
sat   3   10   17   24     
sun   4   11   18   25     
```

### 样例 2

输入：

```
28 2 2100
```

输出：

```
mon   1    8   15   22
tue   2    9   16   23
wed   3   10   17   24
thu   4   11   18   25
fri   5   12   19   26
sat   6   13   20   27
sun   7   14   21  [28]
```

## 解法

计算从公元 1 年 1 月 1 日（格里高利历中是星期一）到该月 1 日的天数：`365·(y−1)`
加上闰日 `⌊(y−1)/4⌋ − ⌊(y−1)/100⌋ + ⌊(y−1)/400⌋`，再加上当年此前各月的天数。
对 7 取余就是 1 日所在的行，该月需要 `⌈(first + days)/7⌉` 列。之后每个格子就是
`7·column + row − first + 1`，只要它落在本月之内。每格输出五个字符，最后一列
省去末尾空格，但保留所选日期的右方括号。`O(1)`。

注意事项：

- 1900 年不是闰年，2000 年是；
- 一个月可能需要四、五或六列；
- 即使格子为空宽度也固定，所以在最后一周之前结束的行末尾保留空格；这些测试的
  期望输出在 `rstrip()` 去除整个输出末尾的空白后逐字符比较，而非逐行去除；
- 最后一列中带括号的日期仍占五个字符，包括右方括号 `]`（测试 04 和 08）；
- 括号中的一位数日期保留对齐：`[ 1]`。

月历已在 605 个日期上与另一份独立解答比对，其中包括范围的两端和若干个二月。

## 优化解法

C++ 和 Go 用公历闰年公式计算当月首日的星期，并直接在固定大小的字节缓冲区中生成日历单元。每个单元保留要求的空格和所选日期的括号。C++ 逐行输出。Go 在一个缓冲区生成七行日历，并用固定字节缓冲区读取日期。它直接访问标准句柄并完成部分写入。

保存的源码绑定审计按统一[排名标准](../../RATING_CRITERIA.md)确认复用 Python、Rust 基础版。Java 基础 #11283552 的 0.125 s / 1752 KB 未过数值门槛；快速覆盖来自独立的 `1201_implementation_optimized.java`，0.109 s / 920 KB，并非复用 Scanner。优化 C++、Go、Rust 也通过；基础 Go 无精确版本对手，按同语言所有版本回退比较通过。基础 C++/Java 保留教学且不标星。低于 1024 KB 只计时间；基础 Go 需两项。小精确编译器样本采用参照比较并允许一个时间刻度；没有精确样本时采用同语言其他编译器版本。全部 Accepted 指标对及有意义的基础实现保留，不创建相同副本。

`1201_implementation_optimized.java` 保留日历计算及单元格输出。三个整数日期字段由固定 1024 字节 FastInput 缓冲读取，替代 Scanner 的通用初始化；未用的通用词元方法不属于日历算法。输出构造不变。日期有界、月份长度至多十二个、七行各至多六格，因此算法时间与空间 O(1)；读取另需按输入字节的线性工作。

与 `1201_implementation.java` 相比：时间 0.125 s → 0.109 s；内存 1752 KB → 920 KB。

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1201_implementation_optimized.rs`. 保留原有算法及整数类型，直接转换十进制词元，避免通用字符串解析。负数按负值累积，因此最小有符号整数也不会在取绝对值时溢出。输入存储和算法复杂度不变。

Accepted #11328519 (Rust 1.75 x64): **0.015 s / 244 KB**. 历史对照: `1201_implementation.rs` (Rust 1.75 x64) — 0.046 s / 252 KB (#11283556).

## 各语言说明

以下说明针对基础实现。

- 所有语言都按相同的宽度逐格拼出每一行。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1201_implementation.cpp](1201_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.031 s | 196 KB | 11283545 |
| [1201_implementation.go](1201_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1124 KB | 11283546 |
| [1201_implementation.java](1201_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.125 s | 1752 KB | 11283552 |
| [1201_implementation.py](1201_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 560 KB | 11283551 |
| [1201_implementation.rs](1201_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.046 s | 252 KB | 11283556 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1201_implementation_optimized.cpp](1201_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 104 KB | 11311038 |
| [1201_implementation_optimized.go](1201_implementation_optimized.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.015 s | 284 KB | 11311222 |
| [1201_implementation_optimized.java](1201_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 920 KB | 11324803 |
| [1201_implementation_optimized.rs](1201_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.015 s | 244 KB | 11328519 |
