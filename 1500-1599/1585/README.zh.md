# 1585. 出现最多的企鹅种类

[Timus 1585](https://acm.timus.ru/problem.aspx?space=1&num=1585) · 难度 38 · implementation

原题作者 Vladimir Yakovlev，出自 2007 年 10 月 27 日在叶卡捷琳堡举行的 ACM ICPC 2007–2008 NEERC 东部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

笔记本里记了 1 ≤ N ≤ 1000 只企鹅，每只记为“Emperor Penguin”“Little Penguin”或“Macaroni Penguin”。输出出现次数最多的种类；
它是唯一的。

时间限制：1 秒。内存限制：64 MB。

## 输入

N，然后每行一个种类。

## 输出

出现最多的种类。

## 评测方式

仓库仅去掉末尾空白后比较完整输出。精确输出Emperor Penguin、Little Penguin或Macaroni Penguin之一，保留大写及一个内部空格。前导空白、文本变化及多余词元有意义；最高次数保证唯一。

## 样例

### 样例 1

输入:

```
8
Emperor Penguin
Little Penguin
Emperor Penguin
Macaroni Penguin
Little Penguin
Emperor Penguin
Little Penguin
Little Penguin
```

输出:

```
Little Penguin
```

## 解法

按第一个单词统计记录，输出次数最多的种类，后面加上“Penguin”。`O(N)`。

注意事项：

- 每条记录中间有空格，所以要么按整行读，要么按两个单词读；
- 某个种类可能根本不出现（测试 03）。

仅三种名称，计数器/映射及种类名为O(1)辅助状态。教学C++/Go/Java增量读取有界词元；Python保留O(I)全文/词元，Rust保留O(I)文本，I为输入字节。优化C++流式读字符，Java加固定256字节缓冲，Python保留O(I)原始字节并以bytes.count扫描三次。三个定长名称使有效输入上O(I)=O(N)工作，并不使Python/Rust输入存储恒定。

## 优化解法

三种企鹅以不同的大写字母 E、L、M 开头，而单词“Penguin”和数字 `N` 都不含这些字
母，因此只需在整个输入中统计这几个字母，选出最大的计数。优化的 C++ 解法完全不读
取单词，用 `getchar` 统计字母，并用 `puts` 而不是 `iostream` 输出答案：88 KB，而
不是 388 KB，时间不变。优化的 Java 解法在读取 256 字节块时统计这些字母：
0.109 s，而不是 0.171 s；328 KB，而不是 4576 KB。

独立Python字节计数版Accepted #11303762为0.078 s / 348 KB，对比同一CPython 3.12简单#11287941的0.062 s / 512 KB，少164 KB但观察时间多一个显示刻度。保留有意义简单版、独立历史源码及其当前星号；省内存不证明计算更快。

## 各语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)：五个语言族均为前十或前 15%，内存低于 1024 KB 时仅比较时间。同一编译器有 1–10 个合格对手时，以第一/第二/第三参考及 15% 容差替代排名，时间至少允许一个显示刻度。对手低于 0.015 s 的运行在选择样本前排除；候选本身低于 0.015 s 则按 0.015 s 比较。并列共享名次。30% 改善或单独的语言第一名目标已不是准入路径。

C++、Go、Python、Rust已有达标简单精确源码，Java用独立字符计数版。首词、全名及原始大写均统计同三类。Python基础少于1024 KB，0.062 s时间已足够，尽管内存名次靠后；0.078 s字节版亦少于1024 KB但未达当前时间目标。表中每对指标仍绑定自身Accepted。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1585_implementation.cpp](1585_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 388 KB | 11287935 |
| [1585_implementation.go](1585_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1132 KB | 11287937 |
| [1585_implementation.java](1585_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.171 s | 4576 KB | 11287943 |
| [1585_implementation.py](1585_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 512 KB | 11287941 |
| [1585_implementation.rs](1585_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 440 KB | 11287944 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1585_implementation_optimized.cpp](1585_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 88 KB | 11303626 |
| [1585_implementation_optimized.java](1585_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.109 s | 328 KB | 11303761 |
| [1585_implementation_optimized.py](1585_implementation_optimized.py) \* | Python 3.12 x64 | implementation | O(N) | AC | 0.078 s | 348 KB | 11303762 |

\* 未进入当前评测机上该语言解法的前 10 名或前 15%，可能还能进一步优化。
