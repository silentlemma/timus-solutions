# 1567. 按键输入费用

[Timus 1567](https://acm.timus.ru/problem.aspx?space=1&num=1567) · 难度 41 · implementation

原题作者 Denis Musin，出自 2007 年 10 月 6 日第十二届乌拉尔国立大学程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

在没有联想输入的手机上输入一条不超过 1000 个字符的信息，每按一次键花费一卢布。一个字符的费用等于
它在所在按键上的位置：

| 按键 | 字符 |
|-----|------------|
| 1 | a b c |
| 2 | d e f |
| 3 | g h i |
| 4 | j k l |
| 5 | m n o |
| 6 | p q r |
| 7 | s t u |
| 8 | v w x |
| 9 | y z |
| 0 | . , ! |
| # | 空格 |

广告语由小写单词、空格、逗号、句点和感叹号组成。输出它的价格。

时间限制：1 秒。内存限制：64 MB。

## 输入

一行广告语。

## 输出

按键次数。

## 评测方式

仓库测试仅去掉末尾空白后比较完整输出。输出一个整数费用，前导空白、内部文本变化及多余词元有意义。输入口号空格各需一次按键，不可裁剪，与输出空白处理无关。

## 样例

### 样例 1

输入:

```
az, !  cab
```

输出:

```
17
```

## 解法

用一张表把每个字符映射到它在按键上的位置（从 1 起算），答案就是整行之和。要整行读入，因为空格也要按一次
键。`O(n)`。

注意事项：

- 9 键上只有 y 和 z，所以 z 花费 2（测试 03）；
- 空格是 # 键上的单独字符，每个按一次，两个空格相连时也是如此（测试 05）；
- 按单词读入会丢掉空格。

L个口号字符的求和为O(L)，固定键组或256项映射占O(1)，累加器至多3000。 整行读入版保存O(L)输入。

保留实现的空间（包括输入与输出）：C++/Go/Java/Python (基础版): `O(L)`; Rust (基础版): `O(I)`; C++/Go (单独保留的替代版): `O(1)`; Python (单独保留的替代版): `O(L)`. 这里I为输入字节数，N为字符数，L为保存的行长，B为有界I/O缓冲。规范且有界的字段可使输入项为常量。数学算法及表格时间界保持不变。

## 优化解法

`Python 优化版`按键组构造256字节权重映射。简单源码已建立字典，每字符查一次求和，并未反复整行计数。独立版以bytes.translate和内置sum替代Python逐字符查询，保留O(L)临时结果。CR/LF权重为零，直接退出前刷新输出。映射与退出包装不改变O(L)数学工作；下方原有Accepted指标对不变。

C++ 优化版构造包含 256 项的按键次数表，通过 getchar 而非 getline 扫描口号。每个合法字节只需一次查表，不再搜索各组按键。空格和标点保留题目规定的代价。

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`Go 优化版`同样构造字节权重映射，以可补充256字节缓冲读取至LF或EOF；不解析数值输入，仅将有界非负答案转十进制。映射及缓冲均固定。

记录对比：C++：时间相同、内存更少; Python：时间更低但内存更多; Go：时间相同、内存更少. 这些来自评测的成对测量，不保证跨平台加速。

## 各语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)：五个语言族均为前十或前 15%，内存低于 1024 KB 时仅比较时间。同一编译器有 1–10 个合格对手时，以第一/第二/第三参考及 15% 容差替代排名，时间至少允许一个显示刻度。对手低于 0.015 s 的运行在选择样本前排除；候选本身低于 0.015 s 则按 0.015 s 比较。并列共享名次。

易读基础实现已为 Rust 提供满足标准且源代码已验证的语言族覆盖，因此这些语言族不需要额外快速文件。表格保留每个剩余实现自己的Accepted及成对测量。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1567_implementation.cpp](1567_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 376 KB | 11287740 |
| [1567_implementation.go](1567_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.015 s | 1048 KB | 11287743 |
| [1567_implementation.java](1567_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 424 KB | 11287747 |
| [1567_implementation.py](1567_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 380 KB | 11287745 |
| [1567_implementation.rs](1567_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.031 s | 224 KB | 11287750 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1567_implementation_optimized.cpp](1567_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 100 KB | 11303623 |
| [1567_implementation_optimized.py](1567_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.062 s | 584 KB | 11335507 |
| [1567_implementation_parsing_optimized.go](1567_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(n) | AC | 0.015 s | 804 KB | 11328868 |
